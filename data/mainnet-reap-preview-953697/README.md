# Bitcoin mainnet UTXO snapshot 953,697: aggregate REAP preview

This package evaluates the live spendable Bitcoin UTXO set at block `953,697` using OBTC's candidate REAP parameters. It is a historical, no-renewal stress model—not a prediction of wallet behavior or an announced activation height.

## Snapshot and model

| Item | Value |
| --- | ---: |
| Bitcoin block height | `953,697` |
| Block hash | `000000000000000000007d757abafccff42ee3f40ff19cfbd00e778b47be7a5a` |
| Live spendable UTXOs | `165,782,759` |
| Total value | `2,004,226,187,498,542 sats` |
| First simulated REAP height | `955,713` |
| Per-block aggregate rows | `391,984` |
| Tax fraction | `30%` |
| Dust threshold | `720 sats` |
| Normal-input cap | `256` |
| Dust-input cap | `1,024` |
| Weight budget | `400,000` |

The simulation assumes no wallet renewals and no voluntary consolidation. Selection follows strict `(expiry_height, amount_sat, txid, vout)` ordering, but this public export contains only the resulting per-block aggregates.

## Files

- `reap-preview-per-block-*.csv.gz` — the primary 391,984-row aggregate dataset.
- `reap-preview-aggregate-summary-*.json` — source counts, model parameters, and aggregate totals.
- `utxo-expiry-snapshot-*.manifest.json` — sanitized snapshot metadata and source-artifact hashes.
- `reap-preview-anomaly-analysis-953697.md` — interpretation of safety, backlog, dust, and reward behavior.
- `paper_support/` — derived tables, figures, captions, and the verifier.
- `SHA256SUMS` — checksums for the primary public files.

## Per-block columns

| Column | Meaning |
| --- | --- |
| `reap_height` | Simulated block height. |
| `expired_inputs` | UTXOs newly reaching their modeled expiry height. |
| `expired_amount_sat` | Value of those newly expired UTXOs, in satoshis. |
| `selected_inputs` | UTXOs selected from the ordered backlog in this block. |
| `tax_total_sat` | Total modeled tax from selected inputs. |
| `refund_total_sat` | Total modeled refund from selected inputs. |
| `dust_tax_sat` | Tax attributed to the dust tier. |
| `normal_tax_sat` | Tax attributed to the normal tier. |
| `dust_inputs` | Selected dust-tier input count. |
| `normal_inputs` | Selected normal-tier input count. |
| `remaining_backlog` | Eligible but unselected UTXOs after this block. |

A block's newly expired amount is not necessarily the amount selected in that block: older eligible outputs are processed first.

## Verification boundary

The included verifier recomputes aggregate totals from the compressed CSV and checks the derived tables, tax thresholds, figure metadata, and SHA-256 hashes.

The raw UTXO snapshot and its txid/vout rows are not published. Consequently, this package can validate the aggregate preview and all included derivatives, but it cannot independently reconstruct the original ordered UTXO selection from Bitcoin Core or btcd alone. Source-artifact hashes are retained as provenance identifiers.

## Verify

```bash
cd paper_support
python3 verify-paper-support.py
```
