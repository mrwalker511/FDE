#!/usr/bin/env bash
# Copy this toolkit into a project as a starting point for its TypeScript code.
#   scripts/new-ts-project.sh ~/code/provider-lookup/ts
# Then: cd into the new folder, npm ci, npm run check. Delete what the project doesn't need.
set -euo pipefail
DEST="${1:?usage: scripts/new-ts-project.sh DEST}"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
if [ -e "$DEST" ] && [ -n "$(ls -A "$DEST" 2>/dev/null)" ]; then
  echo "error: $DEST exists and is not empty" >&2
  exit 1
fi
mkdir -p "$DEST"
# Everything except installed packages, build output, run traces and the course exercises.
tar -C "$HERE" --exclude=node_modules --exclude=dist --exclude=traces --exclude=coverage --exclude=eval-report.md \
  --exclude=exercises --exclude=vitest.exercises.config.ts --exclude=.env -cf - . | tar -C "$DEST" -xf -
# The copy has no exercises, so drop the script that runs them and the tsconfig entry.
node -e '
  const fs = require("node:fs");
  const p = process.argv[1] + "/package.json";
  const pkg = JSON.parse(fs.readFileSync(p, "utf8"));
  delete pkg.scripts["test:exercises"];
  pkg.name = require("node:path").basename(require("node:path").resolve(process.argv[1], pkg.name === "fdekit-ts" ? "." : ""));
  fs.writeFileSync(p, JSON.stringify(pkg, null, 2) + "\n");
  const t = process.argv[1] + "/tsconfig.json";
  fs.writeFileSync(t, fs.readFileSync(t, "utf8").replace(", \"exercises\"", ""));
' "$DEST"
echo "Copied toolkit-ts to $DEST. Next: cd $DEST && npm ci && npm run check"
