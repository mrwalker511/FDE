#!/usr/bin/env bash
# Copy the toolkit into a new folder for a customer engagement.
#
# Usage:  scripts/new-engagement.sh ../acme-referrals "Acme Health"
#
# You get a working copy with the eval harness, the MCP server skeleton, the deploy pieces
# and the engagement templates (renamed into docs/), ready for `make install && make check`.
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "usage: $0 <target-dir> [customer name]" >&2
  exit 2
fi
target="$1"
customer="${2:-Customer}"
src="$(cd "$(dirname "$0")/.." && pwd)"

if [[ -e "$target" ]]; then
  echo "error: $target already exists" >&2
  exit 1
fi

mkdir -p "$target"
tar -C "$src" \
  --exclude=.venv --exclude=runs --exclude=.pytest_cache --exclude=.mypy_cache \
  --exclude=.ruff_cache --exclude=__pycache__ --exclude=.coverage --exclude=eval-report.md \
  --exclude=.env --exclude=./exercises \
  -cf - . | tar -C "$target" -xf -

mkdir -p "$target/docs"
today="$(date +%Y-%m-%d)"
for name in scoping success-metrics readout; do
  sed -e "s/<customer>/${customer//\//\\/}/g" -e "s/<date>/$today/g" \
    "$target/templates/engagement/$name.md" >"$target/docs/$name.md"
done

echo "Created $target for $customer."
echo "Next: cd $target && make install && make check, then fill in docs/scoping.md."
