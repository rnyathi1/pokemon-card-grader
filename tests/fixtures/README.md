# Test fixtures

Small, committable assets for the test suite.

Keep anything here tiny (a few KB) and synthetic — real scans belong in
`data/raw/`, which is gitignored. Good candidates:

- `synthetic_card.png` — a solid card rectangle with a known inner frame, used
  to verify detection and centering end to end.
- `offcenter_60_40.png` — the same card shifted to a known 60/40 border ratio.
- `labels_sample.csv` — a handful of label rows for ingest tests.
