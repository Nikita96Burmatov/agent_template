#!/usr/bin/env bash
set -euo pipefail
export COMPOSE_FILE=compose/compose.yaml
export APP_PORT=0
export COMPOSE_PROJECT_NAME="gitlab-${CI_PROJECT_ID:?}-${CI_JOB_ID:?}"
export APP_IMAGE="devops-demo:ci-${CI_COMMIT_SHA:0:12}-${CI_JOB_ID}"
trap 'docker compose down --timeout 10' EXIT
mkdir -p ci-evidence
docker build --pull --file docker/Dockerfile --tag "$APP_IMAGE" .
docker image inspect --format '{{.Id}}' "$APP_IMAGE" > ci-evidence/image-id.txt
git rev-parse HEAD > ci-evidence/revision.txt
docker compose up -d --no-build --wait --wait-timeout 90 app nginx
address=$(docker compose port nginx 8080)
python3 tests/smoke.py --port "${address##*:}"
