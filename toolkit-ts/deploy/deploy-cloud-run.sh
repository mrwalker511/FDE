#!/usr/bin/env bash
# Build the TypeScript image and deploy it to Google Cloud Run. Same script as
# toolkit/deploy, with a different default service name. One managed container service is
# enough for a customer pilot; swap the last command for your customer's platform.
#
# Needs: docker, gcloud, and an Artifact Registry repo named $REPO (default fdekit).
# Usage:  PROJECT_ID=my-project REGION=us-central1 deploy/deploy-cloud-run.sh [--dry-run]
#
# Secrets: create them once in Secret Manager, for example
#   printf %s "$KEY" | gcloud secrets create anthropic-api-key --data-file=-
# and this script mounts them as environment variables. Nothing secret lives in the repo.
set -euo pipefail

SERVICE="${SERVICE:-fdekit-ts-mcp}"
: "${PROJECT_ID:?set PROJECT_ID}"
: "${REGION:?set REGION}"
REPO="${REPO:-fdekit}"
TAG="${TAG:-$(git rev-parse --short HEAD 2>/dev/null || date +%Y%m%d%H%M%S)}"
IMAGE="${REGION}-docker.pkg.dev/${PROJECT_ID}/${REPO}/${SERVICE}:${TAG}"
SECRETS="${SECRETS:-}"  # e.g. ANTHROPIC_API_KEY=anthropic-api-key:1 (pin a version, not latest)

run() {
  if [[ "${DRY_RUN:-0}" == "1" ]]; then
    printf '+'; printf ' %q' "$@"; printf '\n'
  else
    "$@"
  fi
}

[[ "${1:-}" == "--dry-run" ]] && DRY_RUN=1

cd "$(dirname "$0")/.."
run gcloud auth configure-docker "${REGION}-docker.pkg.dev" --quiet
run docker build -f deploy/Dockerfile -t "$IMAGE" .
run docker push "$IMAGE"

deploy_args=(run deploy "$SERVICE" --project "$PROJECT_ID" --region "$REGION"
  --image "$IMAGE" --port 8000 --no-allow-unauthenticated)
[[ -n "$SECRETS" ]] && deploy_args+=(--set-secrets "$SECRETS")
run gcloud "${deploy_args[@]}"

[[ "${DRY_RUN:-0}" == "1" ]] && { echo "Dry run: nothing was built or deployed."; exit 0; }
echo "Deployed $IMAGE as $SERVICE. Tear it down when the demo is over:"
echo "  gcloud run services delete $SERVICE --project $PROJECT_ID --region $REGION"
