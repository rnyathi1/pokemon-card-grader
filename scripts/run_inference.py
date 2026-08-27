#!/usr/bin/env python
"""Grade one or more card images from the command line.

    python scripts/run_inference.py card.jpg
    python scripts/run_inference.py data/raw/*.jpg --json out.json
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from card_grader.inference.predict import CardGrader
from card_grader.utils.config import load_config


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", nargs="+", type=Path, help="card image path(s)")
    parser.add_argument("--config", default="default", help="config name under configs/")
    parser.add_argument("--model-dir", default="models")
    parser.add_argument("--device", default="cpu", choices=["cpu", "cuda", "mps"])
    parser.add_argument("--json", type=Path, help="write reports to this JSON file")
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    grader = CardGrader(load_config(args.config), args.model_dir, args.device)
    grader.load()
    reports = grader.predict_batch(args.images)

    for path, report in zip(args.images, reports, strict=True):
        print(f"{path}: grade {report.grade}  {report.sub_scores}")

    if args.json:
        payload = [
            {"image": str(p), **asdict(r)} for p, r in zip(args.images, reports, strict=True)
        ]
        args.json.write_text(json.dumps(payload, indent=2))
        print(f"wrote {args.json}")


if __name__ == "__main__":
    main()
