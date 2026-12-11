# How many transactions descend from IOHK's disclosed output by the Apr 21, 2019 statement?

**Question.** Is the claim of "at least 161 distinct spending transactions by Apr 21, 2019" correct? Independent check, 2026-12-10, Koios mainnet.

**Method.** `receipts/descendant_bfs.py` runs a breadth-first trace. It starts at `fa2d2a70c0b5fd45cb6c3989f02813061f9d27f15f30ecddd38780c59f413c62#0`. For every output it finds the transaction that spent it, then queues that transaction's outputs. The cutoff is 2019-04-22 00:00 UTC. The run was capped at 1,000 distinct spending transactions.

## Result
- **More than 1,000 descendant transactions by the cutoff.** The cap was hit with 278 outputs still in the queue, so the true number is higher.
  - **987** of them happened before 2019-04-21 00:00 UTC, the day of the statement. By year: 55 in 2017, 410 in 2018, and the rest in 2019.
  - The 161st happened on 2018-06-14 05:16:51 UTC.
- **At least 161 downstream transactions** is confirmed as a lower bound under this definition, by a wide margin.
- The full list is in `receipts/descendant_spends_to_2019-04-21.csv` (hash, UTC, depth, inputs, ADA out).

## What the number does and does not mean
- **It counts every later transaction** whose inputs trace back to the disclosed output. That includes transactions by **whoever received** the 48.4M ADA, such as recipients and exchanges. It does **not** count only transactions IOHK signed.
- **The direct, IOHK-signed fact** is the 8 spends of the bulk output (F24). That is the cleanest number to quote.
- **Recommendation:** in public copy, write "at least 161 downstream transactions" or drop the count. Do not write "IOHK made 161 spending transactions".
- **It is a lower bound, not a census.**
  - 28 addresses on the path have 1,000 or more transactions. Koios returns only the newest 1,000 rows for an address, so earlier spends from those addresses can be missed.
  - 600 traced outputs were not found spent by the cutoff. That includes real unspent outputs and outputs missed for this reason.
