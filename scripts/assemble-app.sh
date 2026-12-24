#!/usr/bin/env bash
# Builds app/www: the tab shell plus the reference book and vocab apps in subfolders.
set -euo pipefail
cd "$(dirname "$0")/.."
node scripts/build-reference.mjs
rm -rf app/www && mkdir -p app/www
cp -r app/shell/. app/www/
cp -r reference/www app/www/reference
cp -r vocab/www app/www/vocab
cp -r app/runners app/www/runners
