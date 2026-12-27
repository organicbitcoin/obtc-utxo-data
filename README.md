# Bitcoin UTXO Research Data

[**What is OBTC?**](https://www.organicbitcoin.org/) · [Project status](https://www.organicbitcoin.org/mainnet-candidate.html) · [**Get involved**](https://www.organicbitcoin.org/get-involved.html)

This repository contains public aggregate data and reproducible analyses
of Bitcoin’s unspent transaction outputs (UTXOs). Read the
[implementation report](https://www.organicbitcoin.org/dormant-utxo-security-budget.html)
for the assumptions behind the historical simulation. The snapshot height
identifies the dataset and does not set a launch date.

## Current dataset

[Bitcoin mainnet snapshot 953,697 — OBTC REAP preview](data/mainnet-reap-preview-953697/README.md)

The dataset evaluates `165,782,759` live spendable UTXOs from Bitcoin mainnet at block `953,697` under a candidate age-triggered UTXO-processing policy. It contains `391,984` per-block aggregate rows plus derived tables, figures, and a standard-library verification script.

The public package lets readers independently check the published aggregate totals, distributions, backlog behavior, tax thresholds, and chart inputs. It deliberately does **not** contain addresses, transaction IDs, output indexes, or the raw UTXO snapshot.

The [methods and verification guide](data/mainnet-reap-preview-953697/paper_support/README.md)
explains the model. For the report metrics, see the
[machine-readable summary](data/mainnet-reap-preview-953697/paper_support/paper-support-summary-953697.json).

## Verify it

```bash
cd data/mainnet-reap-preview-953697/paper_support
python3 verify-paper-support.py
```

Expected output includes `"status": "ok"`.

## Data policy

Only aggregate research data belongs in this repository. Do not add wallet-identifying data, raw outpoints, credentials, server paths, or operational logs.

## License

Data and documentation are available under [CC BY 4.0](LICENSE.md). Verification code is available under the MIT License. Attribution may use: “Organic Bitcoin contributors, Bitcoin UTXO Research Data.”
