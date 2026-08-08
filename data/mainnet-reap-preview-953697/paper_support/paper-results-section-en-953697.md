# Draft Paper Results Section: Historical UTXO Stress Test for REAP

The following text can be used as a draft results section. The numbers are derived from the Bitcoin mainnet UTXO snapshot at height `953697` and the aggregate REAP preview.

## Method

We use the Bitcoin mainnet chain at height `953697` as a mainnet-fork rehearsal snapshot. The snapshot contains `165,782,759` live spendable UTXOs with a total value of `2,004,226,187,498,542 sats`. We then run an offline aggregate REAP preview using the current OBTC mainnet-candidate parameters: `30%` REAP tax, `720 sats` dust threshold, `ReapMaxInputs=256`, `ReapDustMaxInputs=1024`, and `ReapMaxWeight=400,000`. The simulation assumes no wallet renewal and no voluntary consolidation, making it a conservative no-renewal historical stress model.

## Liveness and Weight Bound

The preview emits `391,984` REAP blocks from height `955713` through `1347789`. All `165,782,759` expired inputs are eventually selected. There are no zero-selection blocks, no blocks with remaining backlog and fewer than `256` selected inputs, and no estimated REAP transaction above the `400,000` weight budget. The maximum estimated REAP transaction weight is `253,948`. This supports liveness of the `256 + 1024 dust` parameter set under the observed historical snapshot.

## Historical Backlog and Cleanup Horizon

The first REAP block sees `33,096,025` already-expired historical UTXOs. After selecting `256` inputs, the remaining backlog is still `33,095,769`. The first zero-backlog point occurs at height `1129583`, or `173,871` blocks after REAP activation. At ten-minute block spacing this is approximately `3.31` years. The full preview spans `392,077` heights, approximately `7.46` years. REAP should therefore be understood as a deterministic multi-year state-reduction mechanism under a no-renewal stress model, not as a short cleanup event.

## Security-Budget Contribution and Reward Volatility

The total simulated REAP tax is `601,292,470,684,287 sats`, or `6,012,924.70684287 OBTC` units. This suggests that REAP can add material miner revenue while cleaning historical UTXOs. However, this revenue is not smooth. The largest single-block tax occurs at height `1268690` with `3,900,727,469,110 sats`, or about `39,007.27469110 OBTC`. The highest 1008-block bucket contains about `651,011.37867616 OBTC` of REAP tax. REAP reward is therefore a distribution-driven cleanup revenue stream, not a fixed subsidy.

## Dust Load

Dust inputs account for a large share of cleanup work but almost none of the tax revenue. The preview selects `73,613,792` dust inputs, `44.40%` of all selected inputs. Dust tax is only `35,205,836,872 sats`, or `352.05836872 OBTC`, equal to `0.005855%` of total REAP tax. This separates REAP's state-reduction function from its security-budget function: dust mainly creates state-cleanup load rather than miner income.

## Interpretation Boundaries

These results are not a prediction of the exact final mainnet fork state, because the final fork height may differ and real users may renew or consolidate UTXOs. The preview is best interpreted as an upper-bound stress model. It shows that the current parameters remain live under a conservative no-renewal assumption, but it also shows that full cleanup is a multi-year process and REAP tax is volatile. Public explanations should distinguish newly expired amount, selected REAP inputs, remaining backlog, and same-block tax; strict ordering means that newly expired value does not equal same-block REAP tax.
