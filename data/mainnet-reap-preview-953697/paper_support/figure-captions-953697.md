# Figure Captions

Suggested captions for the SVG figures in `figures/`.

## Figure 1

**Backlog decay under the no-renewal stress model.** The first REAP block at height `955713` starts with `33,096,025` already-expired historical UTXOs. Under the current `256 + 1024 dust` parameters, the first zero-backlog point occurs after `173,871` blocks, or about `3.31` years at ten-minute spacing.

File: `figures/fig1_backlog_over_time.svg`

## Figure 2

**Weekly REAP tax is volatile rather than smooth.** The chart aggregates REAP tax into 1008-block buckets. The largest weekly bucket is approximately `651,011.37867616 OBTC`, showing that REAP miner revenue is driven by historical UTXO distribution and strict ordering, not by a fixed issuance schedule.

File: `figures/fig2_weekly_tax.svg`

## Figure 3

**Dust dominates cleanup load but not tax revenue.** Dust inputs account for `44.40%` of all selected inputs, but dust tax accounts for only `0.005855%` of total REAP tax. This separates REAP's state-reduction role from its security-budget role.

File: `figures/fig3_dust_vs_normal.svg`

## Figure 4

**Block counts above REAP tax thresholds.** The preview contains `261,061` blocks with at least `1 OBTC` of REAP tax, `60,828` blocks with at least `10 OBTC`, `7,013` blocks with at least `100 OBTC`, and `646` blocks with at least `1,000 OBTC`.

File: `figures/fig4_tax_threshold_blocks.svg`

## Figure 5

**Estimated REAP transaction weight remains below the consensus budget.** The maximum estimated REAP transaction weight in the preview is `253,948`, below `ReapMaxWeight=400,000`. This supports the weight-budget safety of the current parameter set on the rehearsal snapshot.

File: `figures/fig5_est_weight_quantiles.svg`

## Figure 6

**Top single-block REAP tax spikes.** The largest single-block REAP tax is `39,007.27469110 OBTC` at height `1268690`. These spikes show why REAP should be described as distribution-driven cleanup revenue rather than smooth miner subsidy.

File: `figures/fig6_top_tax_blocks_table.svg`
