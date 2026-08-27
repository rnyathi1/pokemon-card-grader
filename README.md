# pokemon-card-grader

Computer-vision pipeline that estimates a condition grade for a Pokémon trading card
from a photo or scan.

The grade is built from sub-scores rather than predicted end-to-end:

| Sub-score  | Module                             | What it measures                          |
|------------|------------------------------------|-------------------------------------------|
| Detection  | `card_grader.models.detector`      | Locate / segment the card in the frame     |
| Centering  | `card_grader.models.centering`     | Border-ratio geometry (L/R, T/B)           |
| Surface    | `card_grader.models.surface`       | Scratches, print lines, whitening, dents   |
| Grade      | `card_grader.models.grader`        | Combines sub-scores into a final grade     |

## Layout

```
configs/     Hydra/YAML configs (default.yaml + model/ and data/ overrides)
data/        raw -> interim -> processed (all gitignored)
notebooks/   EDA and prototyping
src/         the card_grader package (src layout)
tests/       pytest suite + fixtures
models/      trained weights (gitignored)
scripts/     entrypoints (train.sh, run_inference.py)
app/         optional Streamlit/Gradio demo
```

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
```

## Usage

```bash
# train
bash scripts/train.sh

# single-image inference
python scripts/run_inference.py path/to/card.jpg

# demo UI
streamlit run app/ui.py
```

## Status

Skeleton only — module bodies are stubs pending implementation.

## Disclaimer

Grades produced here are estimates for personal/triage use and are not affiliated
with or endorsed by PSA, BGS, CGC, or any professional grading service.
