# F24 — IOHK's disclosed 2017 ADA holding moved eight times in 2017; 2019 claims said nothing had moved

**Date:** 2026-12-10 · **Source:** Koios mainnet (`tx_info`, `address_txs`) via the BEACN mirror; IOHK statement of 2017-10-17; audio of Charles Hoskinson's AMAs (faster-whisper medium.en).

## Claim
IOHK disclosed its ADA holding on 2017-10-17 by giving the transaction ID `fa2d2a70c0b5fd45cb6c3989f02813061f9d27f15f30ecddd38780c59f413c62` ([statement](https://www.iog.io/news/statement-on-iohks-ada-holdings)).
- Its output #0 put **2,463,071,701 ADA** at `DdzFFzCqrhsytyf2oUxqFNXDX9MfAFBWk9pTBXViZbSwxEi7PYcq9LSjBDcW6BVcA7KxgeixYWospQKn68P9PaviM2FvhTFvsEezT8qg`.
- Following the larger output at each split, the bulk was spent **eight times, all in 2017**. The first spend was on 2017-09-27, three weeks *before* the statement.
- After the 8th spend (2017-12-08), **2,414,658,107.730384 ADA** sat in one output, `1e2290638406c1713b7bf211d7211407651b2279433a3d85c005624b411429e9#0` at `DdzFFzCqrht2WKNEFqHvMSumSQpcnMxcYLNNBXPYXyHpRk9M7PqVjZ5ysYzutnruNubzXak2NxT8UWTFQNzc77uzjQ1GtehBRBdAv7xb`. Its next spend was on **2020-02-20 23:30:31 UTC**, in [`42555801df43afc300b210370967ea40de6826a2f0b1a3dd817f2448c8f7afc5`](https://cardanoscan.io/transaction/42555801df43afc300b210370967ea40de6826a2f0b1a3dd817f2448c8f7afc5).
- In 2019 Hoskinson said, on video and in posts, that nothing or zero ADA had moved from the published address, and that IOHK still had all or 100 percent of its ADA.

## Grade

**VERIFIED · FACT** for the eight spending transactions, their hashes, UTC times, amounts and remaining balances, and for the verbatim wording of the quoted statements. **UNKNOWN / NOT CLAIMED**: whether any of the moved ADA was sold, and who received it. IOHK's 2017 statement disclosed payroll commitments in ADA, and the 2017 outflows fit that description.

## The eight bulk spends (independently re-traced from `fa2d2a70…#0`)
| # | Tx (full hash) | UTC | CT | Input to bulk | Sent out of bulk | Fee | Remaining in bulk output |
|---|---|---|---|---:|---:|---:|---:|
| 1 | [`0d94ce298776bd6bf220084d7af093b2d403668a45f55a9c813b2efd0ffd1e10`](https://cardanoscan.io/transaction/0d94ce298776bd6bf220084d7af093b2d403668a45f55a9c813b2efd0ffd1e10) | 2017-09-27 16:29:51 | 2017-09-27 11:29:51 CDT | 2,463,071,701.000000 | 1,000.000000 | 0.171070 | 2,463,070,700.828930 |
| 2 | [`6577774b38fec7d3d6e98a7a04ced53cb5c79f64ae7b35a3dda045c812c69d19`](https://cardanoscan.io/transaction/6577774b38fec7d3d6e98a7a04ced53cb5c79f64ae7b35a3dda045c812c69d19) | 2017-10-18 13:35:51 | 2017-10-18 08:35:51 CDT | 2,463,070,700.828930 | 10,000,000.000000 | 0.171246 | 2,453,070,700.657684 |
| 3 | [`67e31d02721d2fb645ebd69f2b6a501b8a233e08d4650d25a6674b2e80e9c936`](https://cardanoscan.io/transaction/67e31d02721d2fb645ebd69f2b6a501b8a233e08d4650d25a6674b2e80e9c936) | 2017-10-18 13:43:31 | 2017-10-18 08:43:31 CDT | 2,453,070,700.657684 | 10,000,000.000000 | 0.171246 | 2,443,070,700.486438 |
| 4 | [`9cc04ce112b0297dfc2f2023f007613f613989ee449d29cdc83f48539e5fcd58`](https://cardanoscan.io/transaction/9cc04ce112b0297dfc2f2023f007613f613989ee449d29cdc83f48539e5fcd58) | 2017-10-19 13:59:51 | 2017-10-19 08:59:51 CDT | 2,443,070,700.486438 | 4,230,769.230000 | 0.171246 | 2,438,839,931.085192 |
| 5 | [`6fc415ff094ba2b6befdec4ed3f8126f18912d51bae67fd5fe09be73be5013de`](https://cardanoscan.io/transaction/6fc415ff094ba2b6befdec4ed3f8126f18912d51bae67fd5fe09be73be5013de) | 2017-11-10 14:09:11 | 2017-11-10 08:09:11 CST | 2,438,839,931.085192 | 1,000,000.000000 | 0.171246 | 2,437,839,930.913946 |
| 6 | [`e1e5d9f75ff4892635d460d5bf1c27cb5f92406cda9d664ce18d23600f33b40e`](https://cardanoscan.io/transaction/e1e5d9f75ff4892635d460d5bf1c27cb5f92406cda9d664ce18d23600f33b40e) | 2017-11-30 16:47:11 | 2017-11-30 10:47:11 CST | 2,437,839,930.913946 | 100.000000 | 0.171070 | 2,437,839,830.742876 |
| 7 | [`a7bc5df50f26fae858d9d8b6fcb5d831c88cae3cc7f10fd78ce31a8505ffaa29`](https://cardanoscan.io/transaction/a7bc5df50f26fae858d9d8b6fcb5d831c88cae3cc7f10fd78ce31a8505ffaa29) | 2017-12-01 09:31:11 | 2017-12-01 03:31:11 CST | 2,437,839,830.742876 | 847,358.000000 | 0.171246 | 2,436,992,472.571630 |
| 8 | [`1e2290638406c1713b7bf211d7211407651b2279433a3d85c005624b411429e9`](https://cardanoscan.io/transaction/1e2290638406c1713b7bf211d7211407651b2279433a3d85c005624b411429e9) | 2017-12-08 17:11:51 | 2017-12-08 11:11:51 CST | 2,436,992,472.571630 | 22,334,364.670000 | 0.171246 | 2,414,658,107.730384 |

**Reconciliation:** 48,413,591.900000 ADA was sent out of the bulk, plus 1.369616 ADA in fees, which equals 48,413,593.269616 ADA. That is exactly 2,463,071,701 − 2,414,658,107.730384.

## Dated claims compared with the chain (all first person)
| Date | Where | Verbatim | Check | What the chain showed on that date |
|---|---|---|---|---|
| 2017-12-28 | [X](https://x.com/IOHK_Charles/status/946210517823057920) | "Iohk never sold ada. The sale was done by another entity." | text | 48.4M had moved (spends 1–8). A sale is not shown. |
| 2018-02-08 | [X](https://x.com/IOHK_Charles/status/961643268445421570) | "We sold our bitcoin holdings not Ada. IOHK hasn't sold any Ada." | text | Same; a sale is not shown. |
| 2018-03-17 | [X](https://x.com/IOHK_Charles/status/975051244896247808) | "I haven't sold nor has iohk a single ada." | text | Same. |
| 2019-01-29 | [X](https://x.com/IOHK_Charles/status/1090238682274152453) | "Iohk hasn't sold a single ada into market. **We still have our entire allocation.**" | text | **Not the entire allocation.** 48,413,593 ADA (1.97%) had left the bulk in 2017. |
| 2019-02-14 | [X](https://x.com/IOHK_Charles/status/1095869365340246018) | "Been transparent about this since day 1 [statement link] … iohk hasn't sold a single ada." | text | 48.4M moved; a sale is not shown. |
| 2019-04-21 | [AMA, 17:58](https://www.youtube.com/watch?v=pBXZVrBQ6U8&t=1078s) | "And as we've publicly announced, and **you can see the address and nothing's moved from it**, so the people who say we're just divesting our ADA and living high on the hog, it's a complete lie. It's a provably complete lie." | audio (earlier session) | **Contradicted.** The published output was spent 2017-09-27, and the bulk was spent 8 times by 2017-12-08. |
| 2019-04-21 | [AMA, 25:33](https://www.youtube.com/watch?v=pBXZVrBQ6U8&t=1533s) | "Furthermore, IOHK has never sold any of its ADA. You never bought any ADA from me." | audio (Whisper) | A sale is not shown. |
| 2019-04-25 | [AMA, 1:42:29](https://www.youtube.com/watch?v=hO8eOlMJggM&t=6149s) | "Sold no ADA, verifiable, provably so. We published, if you Google IOHK ADA holdings, you'll see a blog post. We publicly announced our address. **You can go to a blockchain explorer and see zero ADA has moved.** Never sold any ADA." | audio (Whisper) | **Contradicted.** 48,413,593 ADA had moved. |
| 2019-05-25 | [X](https://x.com/IOHK_Charles/status/1132397498033745922) | "Haven't sold a single ada. Not one [statement link] it's publicly verifiable." | text | The ledger *does* publicly show 48.4M moved. A sale is not shown. |
| 2019-06-24 | [X](https://x.com/IOHK_Charles/status/1143233188006940672) | "Iohk never sold ada. **We still have 100 percent of all of our ada.**" | text | **98.03%**, not 100%. |
| 2019-07-17 | [video, 5:43](https://www.youtube.com/watch?v=OlnZZ0Uq4JA&t=343s) | "I will also remind everybody that IOHK has not sold any ADA. **We still have all the ADA that we got as compensation for our contract.** Anyone who says this is a liar. It's verifiably false. You can easily check the IOHK address. We made a public statement about it on our blog." | audio (Whisper) | **Contradicted on "all".** 48.4M had moved. |
| 2019-10-06 | [video, 51:32](https://www.youtube.com/watch?v=qEySNR8NQvg&t=3092s) | "I mean, initially a large distribution, but IOHK never sold its ADA. So all the ADA trading had to come from Japan. So the stuff that went into Bittrex and Binance is trading there." | audio (Whisper) | A sale is not shown. |
| 2026-06-12 | [video, 1:28:13](https://www.youtube.com/watch?v=BUyOnk21e3k&t=5293s) | "My ADA holdings were public record. 2017, we did a public disclosure of the ADA holdings of input-output, and we did a three-year voluntary vest. It's there. Different people work for the organization throughout the years, and **it's been distributed to various people throughout the years**." | audio (Whisper) | **Consistent with the chain.** This later account admits the distribution that the 2019 claims denied. |

## Evidence

- `reports/hosk-crossref/2026-12-10/receipts/iohk_bulk_spends_2017.csv`: the eight spends with full hashes, UTC and CT times, amounts, fees and remaining balances.
- `reports/hosk-crossref/2026-12-10/quotes_audio_verified.md`: every first-person statement, with date, link, verbatim text and check method.
- `reports/hosk-crossref/2026-12-10/receipts/transcripts/`: the Whisper segment transcripts.
- `reports/hosk-crossref/2026-12-10/branch_spend_count.md` and `reports/hosk-crossref/2026-12-10/receipts/descendant_spends_to_2019-04-21.csv`: the downstream transaction count.

## What this does and does not show
- **Shows:** the 2019 statements that nothing or zero had moved, or that IOHK still had all or 100% of its ADA, are false as statements of fact about the published holding. The ledger showed the movement at the time, and it still does.
- **Does not show:** that any ADA was sold. IOHK's own statement disclosed payroll commitments in ADA that vest in thirds (immediately, 2018-06-01, 2019-06-01). The 2017 outflows fit that, and in 2026 Hoskinson describes them as distributed.

## Broader count of downstream transactions before the 2019-04-21 claim

A separate trace found at least 161 downstream transactions descending from the disclosed output before 2019-04-21. The trace was capped at 1,000, and 987 were recorded before 2019-04-21 00:00 UTC. See [`reports/hosk-crossref/2026-12-10/branch_spend_count.md`](../reports/hosk-crossref/2026-12-10/branch_spend_count.md). This count includes transactions by downstream recipients whose operators are unknown. It measures movement in the traced branches, not transactions that IOHK signed. The direct fact is the eight bulk spends above.

## Reproduce
```
curl -s -A curl/8.5.0 -X POST https://koios.beacn.workers.dev/api/v1/tx_info -H 'content-type: application/json' \
 -d '{"_tx_hashes":["0d94ce298776bd6bf220084d7af093b2d403668a45f55a9c813b2efd0ffd1e10","1e2290638406c1713b7bf211d7211407651b2279433a3d85c005624b411429e9","42555801df43afc300b210370967ea40de6826a2f0b1a3dd817f2448c8f7afc5"],"_inputs":true}'
```
The receipts CSV is `reports/hosk-crossref/2026-12-10/receipts/iohk_bulk_spends_2017.csv`.
