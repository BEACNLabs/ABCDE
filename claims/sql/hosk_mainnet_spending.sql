-- Run from the repository root. Amounts below are raw integer ledger units.
WITH payments AS (
    SELECT * FROM read_csv_auto('reports/hosk-crossref/2026-12-10/receipts/engineering_payments.csv')
), vouchers AS (
    SELECT * FROM read_csv_auto('reports/hosk-crossref/2026-12-10/receipts/voucher_payment_outputs.csv')
), night AS (
    SELECT * FROM read_csv_auto('reports/hosk-crossref/2026-12-10/receipts/night_first_distribution.csv')
), requests AS (
    SELECT * FROM read_csv_auto('reports/hosk-crossref/2026-12-10/receipts/archived_treasury_requests.csv')
), credits AS (
    SELECT * FROM read_csv_auto('reports/hosk-crossref/2026-12-10/receipts/treasury_reward_credits.csv')
), metrics AS (
    SELECT 'engineering_paid' AS metric, 'lovelace' AS unit, sum(amount_lovelace) AS value FROM payments
    UNION ALL SELECT 'engineering_receipts', 'outpoints', count(*) FROM payments
    UNION ALL SELECT 'engineering_recipients', 'addresses', count(DISTINCT recipient_address) FROM payments
    UNION ALL SELECT 'engineering_next_spends', 'transactions', count(DISTINCT spending_tx) FROM payments
    UNION ALL SELECT 'receipts_by_march_30', 'lovelace', sum(amount_lovelace) FROM payments
        WHERE block_time_utc < TIMESTAMPTZ '2026-03-31 00:00:00+00'
    UNION ALL SELECT 'receipts_before_april_filing', 'lovelace', sum(amount_lovelace) FROM payments
        WHERE block_time_utc < TIMESTAMPTZ '2026-04-22 13:11:01+00'
    UNION ALL SELECT 'june_4_receipts', 'lovelace', sum(amount_lovelace) FROM payments
        WHERE block_time_utc >= TIMESTAMPTZ '2026-06-04 00:00:00+00' AND block_time_utc < TIMESTAMPTZ '2026-06-05 00:00:00+00'
    UNION ALL SELECT 'voucher_cdh_inbound', 'lovelace', sum(amount_lovelace) FROM vouchers WHERE documented_role = 'CDH ingress'
    UNION ALL SELECT 'voucher_ioi_receipts', 'lovelace', sum(amount_lovelace) FROM vouchers WHERE documented_role = 'IOI continuity'
    UNION ALL SELECT 'night_all_allocations', 'STAR', sum(night_smallest_units) FROM night
    UNION ALL SELECT 'night_corporate_aggregate', 'STAR', sum(night_smallest_units) FROM night WHERE output_index BETWEEN 2 AND 18
    UNION ALL SELECT 'enacted_treasury_requests', 'lovelace', sum(requested_lovelace) FROM requests WHERE archive_status='enacted'
    UNION ALL SELECT 'matched_treasury_credits', 'lovelace', sum(credited_lovelace) FROM credits
    UNION ALL SELECT 'expired_treasury_requests', 'lovelace', sum(requested_lovelace) FROM requests WHERE archive_status='expired'
    UNION ALL SELECT 'catalyst_treasury_refunds', 'lovelace', sum(treasury_donation_lovelace)
        FROM read_csv_auto('reports/hosk-crossref/2026-12-10/receipts/catalyst_refunds.csv')
    UNION ALL SELECT 'blockfrost_2025_grant_paid', 'lovelace', sum(amount_lovelace)
        FROM read_csv_auto('reports/hosk-crossref/2026-12-10/receipts/blockfrost_payments.csv')
), allocated AS (
    SELECT reward_account, enacted_epoch AS spendable_epoch, requested_lovelace AS credited_lovelace
    FROM requests WHERE archive_status='enacted'
), missing_or_extra AS (
    (SELECT * FROM allocated EXCEPT ALL SELECT * FROM credits)
    UNION ALL
    (SELECT * FROM credits EXCEPT ALL SELECT * FROM allocated)
)
SELECT * FROM metrics
UNION ALL
SELECT 'unmatched_treasury_reward_lines', 'rows', count(*) FROM missing_or_extra
ORDER BY metric;
