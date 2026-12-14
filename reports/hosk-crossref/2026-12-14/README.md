# Where the ADA went

**December 14, 2026 · Cardano mainnet, epoch 673 · AUDIT_SUMMARY**

[Read the 24-page PDF](REPORT.pdf) · [Open finding F28](../../../findings/F28_wallet_a_coinbase_timeline.md) · [Check the receipts](data/) · [Run the five queries](sql/)

**100 million ADA moved 380 seconds after a Coinbase welcome. What happened next?** Of the 21 payments downstream, 15 went to a single address that ABCDE previously called Wallet A. At least **72,999,996.283386 ADA** of the 100 million reached it. The first transactions spending those receipts sent at least **10,053,063.837249 ADA** of the original money to a second address identified in [F26](../../../findings/F26_exchange_operator_chain_binance.md). Those stages overlap. An exchange credit, seller or execution price would require additional records.

For the interactive files, open [ledger.html](ledger.html), [REPORT.html](REPORT.html) or [brief.html](brief.html) in a browser from your local clone. GitHub shows the HTML source. The ledger contains **4,401 distinct transactions** across 30 overlapping selections. Choose **Wallet A receipts** and **Wallet A first spends** separately. Expand a row for the exact output index, source post, next spend and broadcast links. Export any selection as CSV.

## Ask your AI

Use a client with the clone as its working directory. Ask for `starter_questions(example="coinbase")`, then have the client run the returned query through `run_sql`. Substitute any name in the first column below. Each file reads the dated CSVs directly. They are separate from the tables in the compact DuckDB snapshot.

| Example | What to ask | What a reproducible answer includes |
| --- | --- | --- |
| [`pools`](sql/pools.sql) | How much left the 76 historical pool credentials, and how much required the founding allocation? | 311 outputs in 115 transactions on 51 dates. Gross payments of 2,194,789,685.009696 ADA required at least 1,946,531,513.536262 ADA from the allocation. |
| [`coinbase`](sql/coinbase.sql) | What moved before and after the welcome? | Four payments totaling 90M before it and one of 100M after it. From March 16–19, 2021 the same source paid 486,564,896 ADA. Coinbase [opened deposits before trading](https://www.coinbase.com/blog/cardano-ada-is-launching-on-coinbase-pro). |
| [`wallet_a`](sql/wallet_a.sql) | Do the 357 receipts match the address and total published in F27? Follow the 100M branch separately. | 745,424,378.643078 ADA to the [same address](../2026-12-10/receipts/f27/exact_totals.csv). At least 583,552,435.918907 ADA required IOHK’s founding allocation. [See the 322 first spends](data/wallet-a-spends.csv). |
| [`three_dollars`](sql/three_dollars.sql) | Could the nine payments have sold on Coinbase ADA/USD during their own payment minutes? | The nine totaled 9,698,928.518745 ADA. The pair traded only 803,746.72 ADA during those minutes. A tenth later payment of 499,886.232079 ADA fell below $3. Other times, venues and inventory remain open. |
| [`swap`](sql/swap.sql) | What evidence distinguishes an executed trade from a transfer? | The [order](https://cardanoscan.io/transaction/3d8d6c5fea69f52801d36f30ae6334a33071998d67d2a1e7907fdfdebad737a5) and [fill](https://cardanoscan.io/transaction/766f75bff57d9f88a051a11a0ce9df984863591a60985db6fae429fddd67517d) share an output. The pool gained 14,177.677089 ADA. The address spent a net 14,178.562962 ADA and received 12,000 USDM. [Prior documentation](https://www.adaredemptiontransparency.com/investigative-report.pdf#page=98) cannot identify the October 2025 signer. |

From the repository root with [the standard dependencies](../../../requirements/base.txt), run any query directly.

```sh
python scripts/query_duckdb.py reports/hosk-crossref/2026-12-14/sql/coinbase.sql
python scripts/query_duckdb.py reports/hosk-crossref/2026-12-14/sql/wallet_a.sql
```

## How strong is the evidence?

- **FACT** · These are recorded transaction values, timestamps, address matches, token exchanges and calculations on the included data. The funding tests use integer lovelace and a defined set of sources and targets. Some money returns to earlier addresses. Never sum overlapping stages as new payments or proceeds.
- **STRONG_INFERENCE** · [F27](../../../findings/F27_wallet_a_deposit_address_wave_pool_owners.md) interprets Wallet A as an exchange deposit address. F26 proposes an operator. These inferences are separable from the exact matches. The [68-label screen](data/route-stats.csv) found no matches in the two case studies. Checking the separate [F26 addresses](data/f26-addresses.csv) finds 15 matching outputs in the first round of March spending and 18 in the next. Neither round can be added to the first receipts. The September comparison finds none in three rounds.
- **WORKING_HYPOTHESIS** · Periodic settlement could explain the [two-hour spending pattern](data/hub-clock-summary.csv). The schedule predates the welcome. For bird posts and broadcasts see pages 19 and 23, the [matched dates](data/timing-tests.csv) and the [36 timing comparisons](data/show-selection.csv). The comparisons are exploratory.
- **UNKNOWN** · Company-wide holdings, continuous signing authority, the customers behind pooled funds, off-chain orders, coordination and intent. The 5,348,194.501810 ADA balance covers only the [76 historical credentials](data/credentials.csv). The ledger does not identify every account of Input Output or EMURGO.

The original allocation comes from [IOHK’s disclosure](https://www.iog.io/news/statement-on-iohks-ada-holdings). The scope includes registered owners and reward credentials of 54 historical pools with Input Output metadata domains. A historical role can predate or outlast a payment. The report [register](data/pools.csv) and [payments](data/pool-outs.csv) identify the selection. Only rows with `in_exclusive_total=True` count. We excluded internal change and outputs of transactions with inputs outside the group.

## Follow an amount back to the evidence

1. Look up the transaction hash **and output number** in [transfers](data/transfers.csv). The [cross-reference](data/cross-reference.csv) lists preceding and following posts, signed time differences, and nearby broadcasts. Proximity alone does not make the topic relevant.
2. Find the hash in the [transaction index](data/transaction-index.csv). The evidence field names gzip-compressed JSON members of [evidence.zip](data/evidence.zip), [responses.zip](data/baseline/evidence/koios/responses.zip) or [coinbase-week.zip](data/baseline/evidence/coinbase-week.zip). Check [the recorded queries](data/queries.csv) and the [earlier manifest](data/baseline/evidence/koios/requests.jsonl). Request records also accompany the archives.
3. For follow-up spending records use the [85 rechecks](data/route-check.csv), [105 supplemental transactions](data/route-supplement.csv) and [observed steps](data/route-steps.csv). Two supplemental transactions overlap the main set. A boundary marks the last lookup performed. Unobserved later activity is possible.
4. In [funding.csv](data/funding.csv) pick a case and compare the [boundary outputs](data/funding-boundaries.csv) with [funding cuts](data/funding-cuts.csv). The minimum is the target total less the maximum all other inputs, rewards and refunds could supply. A maximum applies only to the recorded graph. The quick SQL checks the arithmetic using saved capacities. [Replay](code/replay.py) recomputes those capacities from transaction inputs.
5. Use [citations](data/citations.csv) for page-level sources, [statement notes](data/statements.csv) for the 62 selected posts, and [quote and repost sources](data/reference-sources.csv) for original speakers. Block time is inclusion time. Broadcast start time can precede a particular remark by many minutes.

## Snapshot and limits

- **Chain.** The BEACN and public Koios checks opened at block 14,328,356 and closed at 14,328,595 on December 14, 2026. Queries ran at different times. The latest of 34,873 main transactions is block 14,328,334. Rechecking selected older paths yielded 103 additional distinct transactions. The historical ABCDE depth-14 extract stops on July 3, 2026. This publication does not refresh the old warehouse, DuckDB, or Pages site.
- **X.** The [ID and relationship index](data/reference-tags.csv.gz) covers 31,612 posts through December 14 UTC, including all 1,588 IDs in [the earlier public sample](../../../data/hosk-x-posts/). Their timestamps, quote IDs and repost IDs agree. The newer snapshot supplies 26 previously absent reply parents and omits four previously present ones. The [post calendar](data/post-times.csv.gz) excludes reposts. The study uses the newer relationships throughout. Deleted or unavailable material may be missing. Post IDs should be imported as text.
- **Broadcasts.** The research index covered 782 media records and 22,747 text segments. Of 158 Space links, 63 matched transcripts. [Broadcast metadata](data/broadcasts.csv) includes 651 entries for 650 distinct shows. Most end times use duration. This package contains selected public references and derived tags. Neither the complete social archive nor source databases are required for replay.
- **Markets.** The [Coinbase minute series](data/dollar-minutes.csv) covers the launch and both $3 dates. Payment and first-spend minutes overlap. Count a given minute once within a test. [Binance samples](data/market-files.csv) use separate ADA/USDT and BTC/USDT pairs. Pair volume cannot identify participants.
- **Chronology.** Wallet A’s last hub receipt was September 7, 2022. The hub’s [final payment elsewhere](https://cardanoscan.io/transaction/f48c56aabba277a46bd4ef06ec7a77b455864a6a00f34384516062394dc81fb4) was 217.328910 ADA on December 15, 2022. The corrected date leaves aggregate totals unchanged.

## Offline verification

From the root of a full clone, run the following. The replay needs the earlier F26 and F27 records in this repository. It checks 34,976 distinct transactions, 119 funding tests and 90 regenerated tables. The snapshot inputs include the selected ABCDE graph, labels, price samples and post tags. Replaying them cannot independently authenticate an external label or reconstruct a deleted post.

```sh
cd reports/hosk-crossref/2026-12-14
python3 -I code/validate.py
python3 -I code/replay.py
CHECK_ONLY=1 python3 code/book.py
CHECK_ONLY=1 python3 code/explorer.py
CHECK_ONLY=1 python3 code/brief.py
node code/check-ledger.cjs
```

The offline checks use Python 3.12 with assertions enabled and Node 22. Optional PDF checks use PyMuPDF with `python3 -I code/validate.py --pdf`. To typeset a separate copy, run `python3 code/book.py --pdf` with WeasyPrint 70.0, Lato and Bitstream Charter. From the clone root, `python scripts/verify_public_artifacts.py` checks the [published hashes](../../../data/manifests/public-artifacts-manifest.json).
