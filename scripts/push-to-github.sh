#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Create the GitHub repository (if needed) and push everything.
# Usage: scripts/push-to-github.sh [owner/repo]   (default: rp/sona-education)
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="${1:-rp/sona-education}"

gh auth status >/dev/null || { echo "Run 'gh auth login' first."; exit 1; }

[ -d .git ] || git init -b main
git add -A
git commit -m "${COMMIT_MESSAGE:-Update Sona Education}" || true

if ! git remote get-url origin >/dev/null 2>&1; then
  gh repo create "$REPO" --public --source=. --remote=origin \
     --description "Sona Education: accessible learning apps for blind and sighted learners (GTK3, GPL-3.0)"
fi
git push -u origin HEAD
