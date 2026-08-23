#!/usr/bin/env bash
set -euo pipefail

echo "BUILDING: ${JOB_NAME:-local}, BUILD #${BUILD_NUMBER:-manual}"
echo "Workspace: ${WORKSPACE:-$(pwd)}"
echo
echo "Repository files:"
ls -la
echo
echo "README:"
sed -n '1,80p' README.md
echo
echo "Hello from Jenkins!"
