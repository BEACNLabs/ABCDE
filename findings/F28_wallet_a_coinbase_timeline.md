# F28 — Where the 100 million ADA went after the Coinbase welcome

**December 14, 2026 · AUDIT_SUMMARY · Cardano mainnet · UTC**

## Claim

On March 16, 2021, a reward credential in an IOGP pool registration paid **100,000,000 ADA** six minutes and twenty seconds after Charles Hoskinson’s Coinbase welcome on X. At least **72,999,996.283386 ADA** reached the address called Wallet A in [F27](F27_wallet_a_deposit_address_wave_pool_owners.md). Of that 100 million, at least **10,053,063.837249 ADA** reached the address called hot wallet 2 in [F26](F26_exchange_operator_chain_binance.md) in the first transactions spending those Wallet A receipts. No trade or seller is established by those payments.

## Grade

- **FACT** · Exact addresses, transaction order, amounts, time differences and minimum contributions under the published funding test. A block time dates inclusion. It cannot date the decision to transfer.
- **STRONG_INFERENCE** · F27 interprets Wallet A as an exchange deposit address. F26 proposes Binance as the operator. Both assessments use evidence beyond the address match. This calculation works without either attribution.
- **UNKNOWN** · Beneficial ownership, credited account, instructions, orders, proceeds and coordination with an announcement. The word “Coinbase” identifies the news event. No part of this test identifies Coinbase as the recipient.

## Follow one payment

| March 16 UTC | Evidence |
| --- | --- |
| 16:34:05 | A [20M payment](https://cardanoscan.io/transaction/159655304e7a067bc9f827f99a7d85142e38d4a7a6db07a8fe33f808cef46267) preceded the deposit notice. |
| 17:01:02 | [Coinbase Pro announced deposits](https://x.com/CoinbasePro/status/1371869126600368128). Trading could begin [March 18 at the earliest](https://www.coinbase.com/blog/cardano-ada-is-launching-on-coinbase-pro). Three more payments totaling 70M preceded the welcome. |
| 17:35:15 | [Hoskinson posted the welcome](https://x.com/IOHK_Charles/status/1371877737040814080). The linked broadcast started eleven seconds later. |
| 17:41:35 | [100M, output 0](https://cardanoscan.io/transaction/66ef37085849bd83c0f23e0517ac671c7c644de97faa43c4adaa9e8d190a8100) left the IOGP-linked credential. This was the last of five payments totaling 190M that day. |
| 17:51:50 | An intermediary spent that output alone and sent [99,999,999.834455 ADA](https://cardanoscan.io/transaction/b1e4b5096c9ff7574cbe9ff39b4d6ed9ae2d30070d2c69cc3a64a6e847ebd640) to the distribution address. |
| 19:03:20 | The distribution address sent [5M to Wallet A, output 0](https://cardanoscan.io/transaction/7ebf2831a049232cde4b4340f41216dfac63cb0d8f905295031ea3a8cd138f11). |
| 20:00:25 | [Six inputs funded two outputs](https://cardanoscan.io/transaction/e0530c32857cc071e17238def32a25c5df97637791098bc7c6d307a042f3bbf1). Output 0 paid 799,998.749579 ADA to F26’s hot wallet 2. The other five inputs could supply at most 20,472.259039 ADA. At least **779,526.490540 ADA** of that output required the 100M. |

## Follow the rest

The 100M branch led to [21 payments to four addresses](../reports/hosk-crossref/2026-12-14/data/welcome-payments.csv). The final transaction mixed four funding branches. That explains how the 21 payments can exceed 100M by 38.342787 ADA. The minimum from the original transfer is 99,999,996.283386 ADA.

| Stage | Outputs | Gross ADA | Minimum from the 100M |
| --- | ---: | ---: | ---: |
| All four addresses | 21 | 100,000,038.342787 | 99,999,996.283386 |
| Wallet A alone | 15 | 73,000,038.342787 | 72,999,996.283386 |
| Outputs to F26 hot wallet 2 when those 15 receipts were spent | 15 | 11,839,979.327045 | 10,053,063.837249 |

These rows overlap. The last of the 15 first spends was at **00:00:59 on March 18**, before the first [recorded Coinbase ADA/USD minute](../reports/hosk-crossref/2026-12-14/data/dollar-minutes.csv) at 16:05 UTC. Other outputs, other venues, internal settlement and broker inventory remain possible.

## Does this pattern predate Coinbase?

Yes. Over the entire 2021–22 hub history, **357 payments** to Wallet A total **745,424,378.643078 ADA**. That reproduces the hub row in [F27’s receipt](../reports/hosk-crossref/2026-12-10/receipts/f27/exact_totals.csv) to the two decimal places shown there. At least 583,552,435.918907 ADA of the 357 payments required IOHK’s original allocation. This is a source-of-funds estimate, with no assumption about who still owned the funds.

The 357 outputs were spent in **322 transactions**. Every one paid exactly one of the [full F26 payment addresses](../reports/hosk-crossref/2026-12-14/data/f26-addresses.csv). Hot wallet 2 appeared 311 times, hot wallet 3 eight times and hot wallet 4 three times. Of those transactions, 249 also used inputs outside the 357 receipts. Their 322 matching outputs totaled 252,357,570.473679 ADA. At least **233,817,470.485493 ADA** had to come from the 357 receipts. F27’s wider wallet totals include other deposits and time periods.

Before March 16, 119 of 175 spending transactions already fell in the first two minutes of an even UTC hour. The [timing distribution](../reports/hosk-crossref/2026-12-14/data/hub-clock-summary.csv) is consistent with scheduled processing. We chose that window after seeing the timestamps.

The original screen used 68 labels. It missed these matches. F26 supplies ten additional payment addresses for a separate exact-address test. Its [six direct pool matches](../reports/hosk-crossref/2026-12-14/data/f26-direct.csv) total 4,000,003 ADA, including three 1 ADA payments. Their required contribution from the founding allocation is **zero**. That counterexample shows why even an exact address match cannot establish the origin of every ADA.

## Evidence

- `reports/hosk-crossref/2026-12-14/data/listing-events.csv` and `reports/hosk-crossref/2026-12-14/data/source-spends.csv` give the clocks and transaction IDs.
- `reports/hosk-crossref/2026-12-14/data/welcome-payments.csv` and `reports/hosk-crossref/2026-12-14/data/wallet-a-spends.csv` pair receipts with their first spends. Filter the latter on `from_welcome_branch`.
- `reports/hosk-crossref/2026-12-14/data/funding.csv` gives the bounds. `reports/hosk-crossref/2026-12-14/data/funding-boundaries.csv` identifies each source and target. `reports/hosk-crossref/2026-12-14/data/funding-cuts.csv` gives the capacities in lovelace.
- `reports/hosk-crossref/2026-12-14/code/wallet_a.py` rebuilds the joins from the spending inputs. `reports/hosk-crossref/2026-12-14/sql/wallet_a.sql` repeats the comparison from the published tables.

## Reproduce

Run from the clone root with the standard ABCDE dependencies. The first command reconstructs the timeline. The second joins the two dated snapshots. The third independently recomputes the funding bounds from saved transaction data.

```sh
python scripts/query_duckdb.py reports/hosk-crossref/2026-12-14/sql/coinbase.sql
python scripts/query_duckdb.py reports/hosk-crossref/2026-12-14/sql/wallet_a.sql
python -I reports/hosk-crossref/2026-12-14/code/replay.py
```

This smaller check recovers the distribution total and the number of distinct spending transactions.

```sql
SELECT count(*) AS payments, count(DISTINCT spent_tx) AS first_spends,
       sum(ada::DECIMAL(24,6)) AS total_ada
FROM read_csv('reports/hosk-crossref/2026-12-14/data/hub-spends.csv', all_varchar=true)
WHERE address IN (
  SELECT address FROM read_csv('reports/hosk-crossref/2026-12-10/receipts/f27/exact_totals.csv', all_varchar=true)
  WHERE entity = 'Wallet A' AND direction = 'received' AND counterparty LIKE 'hub %'
);
```

See the [24-page report](../reports/hosk-crossref/2026-12-14/REPORT.pdf) and [scope, dates and verification instructions](../reports/hosk-crossref/2026-12-14/). The records needed to test a sale are account-level deposit confirmations, order IDs, execution times and settlement records tied to these outputs.
