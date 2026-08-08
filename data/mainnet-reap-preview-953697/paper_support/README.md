# Paper-support dataset

This directory contains paper-ready tables and SVG figures derived from the aggregate REAP preview at Bitcoin snapshot height `953697`.

## Method

The source is `../reap-preview-per-block-953697-*.csv.gz`, generated from the live spendable Bitcoin mainnet UTXO set. The preview assumes no wallet renewal and no voluntary consolidation. It applies a `30%` modeled tax, `720 sat` dust threshold, limits of `256` normal and `1,024` dust inputs, and a `400,000` weight budget.

## Contents

- `paper-support-summary-953697.json` — machine-readable metrics and provenance.
- `paper-results-section-en-953697.md` — draft English results section.
- `paper-table-snippets-953697.md` and `paper-latex-tables-953697.tex` — copy-ready tables.
- `paper-support-*.csv` — key metrics, quantiles, thresholds, buckets, and ranked blocks.
- `figures/` and `figure-captions-953697.md` — derived SVG figures and captions.
- `verify-paper-support.py` — standard-library verifier.
- `SHA256SUMS` — checksums for files in this directory.

## Verify

```bash
python3 verify-paper-support.py
```

Expected output includes `"status": "ok"`.

## Limitations

The snapshot height is a research anchor, not an announced activation height. The no-renewal model is deliberately conservative. Aggregate data supports the included tables and figures but does not preserve txid/vout-level traceability.
