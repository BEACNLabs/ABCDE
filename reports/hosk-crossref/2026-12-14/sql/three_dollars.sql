-- Group by minute before joining the candles so each minute contributes volume once.
WITH quote AS (
  SELECT utc::TIMESTAMP AS posted
  FROM read_csv('reports/hosk-crossref/2026-12-14/data/reference-sources.csv', all_varchar=true)
  WHERE post = '1433305153478795269' AND reference = '1425590318158725121'
), minutes AS (
  SELECT date_trunc('minute', utc::TIMESTAMP) AS bucket, count(*) AS payments,
         min(utc::TIMESTAMP) AS first_utc, sum(ada::DECIMAL(24,6)) AS paid
  FROM read_csv('reports/hosk-crossref/2026-12-14/data/dollar-payments.csv', all_varchar=true), quote
  WHERE utc::TIMESTAMP > posted AND utc::DATE = posted::DATE AND august_23_min = ada
  GROUP BY bucket
)
SELECT (low::DECIMAL(12,6) > 3) AS entire_minute_above_3,
       min(first_utc) AS first_payment_utc,
       date_diff('second', (SELECT posted FROM quote), min(first_utc)) AS delay_seconds,
       sum(payments) AS outputs, count(*) AS distinct_minutes, sum(paid) AS paid_ada,
       min(low::DECIMAL(12,6)) AS lowest_usd, sum(volume_ada::DECIMAL(24,6)) AS pair_volume_ada
FROM minutes LEFT JOIN read_csv('reports/hosk-crossref/2026-12-14/data/dollar-minutes.csv', all_varchar=true)
  ON bucket = utc::TIMESTAMP
GROUP BY 1 ORDER BY 1 DESC;
