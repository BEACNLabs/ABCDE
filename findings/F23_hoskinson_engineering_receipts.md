# F23 — IO engineering receipts and the April 2026 disclosure

## Claim

Forty-two distinct transactions paid **83,574,212 ADA** from six engineering contracts to one payment address. The April 22, 2026 filing reported **47,159,487 ADA**, exactly the cumulative payments through March 30. A March 31 payment increased that total to **50,562,221 ADA** before the filing. The later transactions spent all 42 payment outputs. [Filed figure](https://app.cgov.io/governance/73e171a4c0730b4b59ecae271ab89f12a9d56360b02920e1f95107dbdc1d6762%3A1) · [March 31 payment](https://adastat.net/transactions/b284d6775c038dd5d6841a75f217fc2c33f0af9bea5868275f271b01143b4938)

## Grade

**VERIFIED · FACT** for the outpoints, amounts, dates and the figure printed in the filing. **EXTERNAL_CORROBORATION** for the address’s earlier appearance on Input Output Infrastructure invoices. **UNKNOWN** for the filing’s intended reporting cutoff, ultimate subcontractor payments and personal ownership. A March 30 cutoff reconciles the two figures. [Invoice evidence](https://www.adaredemptiontransparency.com/investigative-report.pdf#page=116)

## Evidence

- `reports/hosk-crossref/2026-12-10/receipts/engineering_payments.csv` — 42 indexed payments with funding and spending transaction links.
- `reports/hosk-crossref/2026-12-10/receipts/engineering_next_spends.csv` — 18 later transactions consuming those outputs.
- `reports/hosk-crossref/2026-12-10/findings.md` — filed records, transaction links and program scope.
- `claims/sql/hosk_mainnet_spending.sql` and `claims/outputs/hosk_mainnet_spending.tsv` — offline reconciliation.

## Reproduce

From the repository root, run the following in DuckDB. The two cutoffs use UTC.

```sql
SELECT count(*) AS payments,
       count(DISTINCT recipient_address) AS recipients,
       count(DISTINCT spending_tx) AS subsequent_transactions,
       sum(amount_lovelace) AS total_lovelace,
       sum(amount_lovelace) FILTER (WHERE block_time_utc < TIMESTAMPTZ '2026-03-31 00:00:00+00') AS through_march_30,
       sum(amount_lovelace) FILTER (WHERE block_time_utc < TIMESTAMPTZ '2026-04-22 13:11:01+00') AS before_filing
FROM read_csv_auto('reports/hosk-crossref/2026-12-10/receipts/engineering_payments.csv');
```
