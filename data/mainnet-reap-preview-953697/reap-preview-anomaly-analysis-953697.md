# REAP Preview Anomaly Analysis

Snapshot: `953697`

Snapshot hash: `000000000000000000007d757abafccff42ee3f40ff19cfbd00e778b47be7a5a`

REAP start height: `955713`
Input set: `165,782,759` live spendable UTXOs

## Bottom Line

No consensus-safety failure was found in this preview. The simulated REAP stream
does not exceed the `400,000` weight budget, does not get stuck, and eventually
selects all `165,782,759` UTXOs.

The unexpected part is economic and operational: with `ReapMaxInputs=256`,
assuming no wallets renew or consolidate, the cleanup takes a very long time and
produces large reward spikes.

## Safety Checks

| Check | Result |
| --- | ---: |
| Preview REAP blocks | `391,984` |
| Height span | `955713` to `1347789` |
| Selected inputs | `165,782,759` |
| Expired inputs | `165,782,759` |
| Blocks with `selected_inputs=0` | `0` |
| Blocks with backlog but `selected_inputs < 256` | `0` |
| Blocks where neither dust nor normal tier filled while backlog remained | `0` |
| Max estimated REAP weight | `253,948` |
| Blocks over `ReapMaxWeight=400,000` | `0` |

The largest estimated block used `1023` dust inputs and `256` normal inputs:
height `1060455`, estimated weight `253,948`. This is well below the consensus
budget.

## Unexpected Findings

### 1. Initial Activation Backlog Is Very Large

The first REAP block at height `955713` sees `33,096,025` already-expired UTXOs.
After selecting `256`, the remaining backlog is still `33,095,769`.

At 10-minute spacing, the first time backlog reaches zero is height `1129583`,
after `173,871` blocks, about `1,207.44` days or `3.31` years.

This means the first several years of REAP behavior are dominated by historical
backlog, not by newly expiring UTXOs.

### 2. Full Cleanup Span Is About 7.46 Years

The final preview REAP block is height `1347789`. The full height span from
REAP start is `392,077` blocks, about `2,722.76` days or `7.46` years.

The last newly expiring UTXOs appear at height `1316577`, but backlog is not
fully cleared until height `1347789`, another `31,212` blocks later, about
`216.75` days.

### 3. Dust Is a Large State-Cleanup Load but Tiny Revenue

Dust inputs are a major portion of the work:

| Metric | Value |
| --- | ---: |
| Dust inputs | `73,613,792` |
| Normal inputs | `92,168,967` |
| Dust share of selected inputs | `44.40%` |
| Dust tax | `35,205,836,872 sats` |
| Dust tax in OBTC units | `352.05836872` |
| Dust share of total tax | `0.005855%` |

So dust mainly creates state-cleaning load. It is not meaningful miner revenue
compared with normal REAP tax.

### 4. Some Blocks Have Almost No Reward

There are `2` zero-tax REAP blocks, selecting `512` total inputs. There are
`10,623` blocks with tax at or below `100,000 sats`, selecting `2,977,876`
inputs in total.

Examples:

| Height | Selected | Dust | Normal | Tax sats | Backlog |
| ---: | ---: | ---: | ---: | ---: | ---: |
| `962870` | `256` | `0` | `256` | `0` | `31,070,151` |
| `962923` | `256` | `0` | `256` | `0` | `31,054,140` |

This is not a stuck condition, but it is an important miner-incentive edge case:
some REAP blocks clean zero-value or near-zero-value UTXOs with little or no
direct reward.

### 5. Reward Spikes Are Large

Total preview tax is `601,292,470,684,287 sats`, or `6,012,924.70684287 OBTC`
units.

The largest single preview REAP blocks are:

| Height | Tax OBTC | Selected | Dust | Normal | Remaining backlog |
| ---: | ---: | ---: | ---: | ---: | ---: |
| `1268690` | `39,007.27469110` | `522` | `266` | `256` | `3,057,721` |
| `1340982` | `29,226.23443076` | `323` | `67` | `256` | `1,962,489` |
| `1330557` | `27,796.95428971` | `909` | `653` | `256` | `5,586,002` |
| `955905` | `24,121.20600000` | `256` | `0` | `256` | `33,077,042` |
| `1207172` | `23,499.43738674` | `1270` | `1024` | `246` | `8,732,729` |

Counts above large tax thresholds:

| Threshold | Blocks |
| --- | ---: |
| `>= 1 OBTC` | `261,061` |
| `>= 10 OBTC` | `60,828` |
| `>= 100 OBTC` | `7,013` |
| `>= 1,000 OBTC` | `646` |

The top week by tax is the first activation week: `651,011.37867616 OBTC` units.
The top full day bucket is height range `955728` to `955871`:
`493,032.14146908 OBTC` units.

### 6. Newly Expired Amount Does Not Equal Same-Block Tax

Strict REAP ordering means older backlog is selected before newer expiries.
Therefore a block can have huge newly expired value but low same-block tax.

Example: height `1262472` has `13,002,428,931,917 sats`
(`130,024.28931917 OBTC` units) newly expiring, but its same-block REAP tax is
only `51,601,040 sats` because the selected inputs are still determined by the
strict backlog order.

When publishing a preview, the public explanation should distinguish:

- newly expired input count/value at a height
- selected REAP inputs at that height
- backlog remaining after that height
- tax actually paid in that height's REAP transaction

## Interpretation

The current `256 + 1024 dust` tier and `400,000` weight budget appear safe from
a block-weight and liveness perspective in this snapshot. The main risk is not
that REAP gets stuck; it is that full cleanup is slow under the no-renewal
assumption.

If launch messaging assumes fast cleanup, this data does not support that. A
more accurate message is that REAP continuously reduces historical state over a
multi-year horizon, while wallet renewals and voluntary consolidation can reduce
the actual backlog materially before or after fork activation.
