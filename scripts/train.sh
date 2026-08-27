#!/usr/bin/env bash
# Train a card-grading model.
#
#   bash scripts/train.sh                 # uses configs/default.yaml
#   CONFIG=surface_only bash scripts/train.sh
set -euo pipefail

CONFIG="${CONFIG:-default}"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

if [[ -f .env ]]; then
  set -a; source .env; set +a
fi

echo "==> config: ${CONFIG}"
echo "==> device: ${DEVICE:-cuda}"

python -m card_grader.training.train --config "${CONFIG}"

echo "==> done. checkpoints in ./models"
