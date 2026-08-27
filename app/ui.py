"""Streamlit demo: upload a card photo, get an estimated grade.

    streamlit run app/ui.py
"""

from __future__ import annotations

import streamlit as st

from card_grader.inference.predict import CardGrader
from card_grader.utils.config import load_config

SUB_SCORES = ("centering", "surface", "corners", "edges")


@st.cache_resource
def get_grader(device: str = "cpu") -> CardGrader:
    """Load the model once per session."""
    grader = CardGrader(load_config("default"), model_dir="models", device=device)
    grader.load()
    return grader


def render_report(report) -> None:
    """Show the final grade and its sub-scores."""
    st.metric("Estimated grade", report.grade)

    cols = st.columns(len(SUB_SCORES))
    for col, key in zip(cols, SUB_SCORES, strict=True):
        col.metric(key.title(), report.sub_scores.get(key, "—"))

    if report.limiting_factor:
        st.info(f"Limiting factor: **{report.limiting_factor}**")
    for note in report.notes:
        st.caption(note)


def main() -> None:
    st.set_page_config(page_title="Pokemon Card Grader", page_icon="🃏")
    st.title("🃏 Pokemon Card Grader")
    st.caption(
        "Estimates only — not affiliated with PSA, BGS, CGC, or any professional "
        "grading service."
    )

    upload = st.file_uploader("Upload a card photo", type=["jpg", "jpeg", "png"])
    if upload is None:
        st.stop()

    st.image(upload, caption="Input", use_container_width=True)

    with st.spinner("Grading…"):
        report = get_grader().predict(upload)

    render_report(report)


if __name__ == "__main__":
    main()
