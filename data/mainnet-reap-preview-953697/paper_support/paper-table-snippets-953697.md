# Paper Table Snippets for OBTC REAP Preview

These tables are derived from the verified `953697` aggregate preview. They are intended for direct use in draft papers or appendices.

## Table 1. Dataset and Method Parameters

| Item | Value |
| --- | ---: |
| Snapshot height | `953697` |
| Snapshot hash | `000000000000000000007d757abafccff42ee3f40ff19cfbd00e778b47be7a5a` |
| Live spendable UTXOs | `165,782,759` |
| Snapshot amount | `2,004,226,187,498,542 sats (20042261.87498542 OBTC)` |
| REAP start height | `955713` |
| REAP tax | `30%` |
| Dust threshold | `720 sats` |
| ReapMaxInputs | `256` |
| ReapDustMaxInputs | `1024` |
| ReapMaxWeight | `400,000` |

## Table 2. Liveness and Safety Checks

| Check | Result |
| --- | ---: |
| Preview REAP blocks | `391,984` |
| Selected inputs total | `165,782,759` |
| Expired inputs total | `165,782,759` |
| Zero-selection blocks | `0` |
| Backlog blocks with selected_inputs < 256 | `0` |
| Blocks with neither tier full while backlog remains | `0` |
| Max estimated REAP weight | `253,948` |
| Blocks above 400,000 estimated weight | `0` |

## Table 3. Backlog Milestones

| Remaining backlog <= | First height | Blocks since REAP start | Days at 10m spacing |
| ---: | ---: | ---: | ---: |
| `33,000,000` | `956333` | `621` | `4.31` |
| `30,000,000` | `969214` | `13,502` | `93.76` |
| `25,000,000` | `998294` | `42,582` | `295.71` |
| `20,000,000` | `1028783` | `73,071` | `507.44` |
| `15,000,000` | `1057255` | `101,543` | `705.16` |
| `10,000,000` | `1068654` | `112,942` | `784.32` |
| `5,000,000` | `1094913` | `139,201` | `966.67` |
| `1,000,000` | `1121393` | `165,681` | `1,150.56` |
| `100,000` | `1128904` | `173,192` | `1,202.72` |
| `10,000` | `1129529` | `173,817` | `1,207.06` |
| `1,000` | `1129574` | `173,862` | `1,207.38` |
| `0` | `1129583` | `173,871` | `1,207.44` |

## Table 4. Tax and Refund Totals

| Item | Value |
| --- | ---: |
| Total REAP tax | `601,292,470,684,287 sats (6012924.70684287 OBTC)` |
| Total refund | `1,402,933,716,814,255 sats (14029337.16814255 OBTC)` |
| Dust tax | `35,205,836,872 sats (352.05836872 OBTC)` |
| Dust tax share | `0.005855%` |

## Table 5. Dust Versus Normal Load

| Item | Value |
| --- | ---: |
| Dust inputs | `73,613,792` |
| Normal inputs | `92,168,967` |
| Dust input share | `44.40%` |
| Dust tax share | `0.005855%` |

## Table 6. Blocks Above REAP Tax Thresholds

| Tax threshold | Blocks | Selected inputs in blocks | Tax total in blocks |
| ---: | ---: | ---: | ---: |
| `1 OBTC` | `261,061` | `116,080,518` | `598,052,933,793,491 sats` |
| `10 OBTC` | `60,828` | `26,495,260` | `519,547,265,946,080 sats` |
| `100 OBTC` | `7,013` | `3,009,634` | `381,730,783,280,468 sats` |
| `1,000 OBTC` | `646` | `267,075` | `218,142,275,198,071 sats` |

## Table 7. Low-Tax REAP Blocks

| Tax <= | Blocks | Selected inputs | Tax total |
| ---: | ---: | ---: | ---: |
| `0 sats` | `2` | `512` | `0 sats` |
| `1,000 sats` | `12` | `522` | `4,807 sats` |
| `10,000 sats` | `374` | `347,971` | `456,787 sats` |
| `100,000 sats` | `10,623` | `2,977,876` | `780,072,432 sats` |
| `1,000,000 sats` | `33,977` | `15,638,721` | `12,354,816,124 sats` |
| `10,000,000 sats` | `66,154` | `25,077,560` | `155,516,893,249 sats` |

## Table 8. Estimated Weight Quantiles

| Quantile | Estimated weight |
| --- | ---: |
| `p50` | `89,128` |
| `p90` | `180,528` |
| `p95` | `213,792` |
| `p99` | `245,256` |
| `p99.9` | `253,104` |
| `max` | `253,948` |

## Table 9. Top 10 Single-Block REAP Tax Spikes

| Height | Tax OBTC | Selected | Dust | Normal | Remaining backlog |
| ---: | ---: | ---: | ---: | ---: | ---: |
| `1268690` | `39,007.27469110` | `522` | `266` | `256` | `3,057,721` |
| `1340982` | `29,226.23443076` | `323` | `67` | `256` | `1,962,489` |
| `1330557` | `27,796.95428971` | `909` | `653` | `256` | `5,586,002` |
| `955905` | `24,121.20600000` | `256` | `0` | `256` | `33,077,042` |
| `1207172` | `23,499.43738674` | `1,270` | `1,024` | `246` | `8,732,729` |
| `1078109` | `20,812.93711037` | `268` | `12` | `256` | `7,777,248` |
| `1127848` | `20,475.77773966` | `256` | `0` | `256` | `217,709` |
| `970775` | `16,165.90716285` | `259` | `3` | `256` | `29,760,153` |
| `1038465` | `15,316.91304200` | `274` | `18` | `256` | `18,971,272` |
| `1107759` | `15,005.08357001` | `274` | `18` | `256` | `3,282,295` |

## Table 10. Figure Map

| Figure | File | Main claim |
| --- | --- | --- |
| Fig. 1 | `figures/fig1_backlog_over_time.svg` | REAP backlog decay is multi-year under no-renewal stress. |
| Fig. 2 | `figures/fig2_weekly_tax.svg` | REAP tax is volatile, not smooth. |
| Fig. 3 | `figures/fig3_dust_vs_normal.svg` | Dust dominates cleanup load but not revenue. |
| Fig. 4 | `figures/fig4_tax_threshold_blocks.svg` | Large tax spikes occur in a subset of blocks. |
| Fig. 5 | `figures/fig5_est_weight_quantiles.svg` | Estimated REAP weight stays below the 400,000 budget. |
| Fig. 6 | `figures/fig6_top_tax_blocks_table.svg` | Top tax spikes are distribution-driven cleanup rewards. |
