-- Signed offsets use the welcome post, not the beginning of the video.
WITH wallet AS (
  SELECT utc::TIMESTAMP AS at_utc, ada::DECIMAL(24,6) AS ada, explorer AS url
  FROM read_csv('reports/hosk-crossref/2026-12-14/data/source-spends.csv', all_varchar=true)
  WHERE utc::DATE BETWEEN DATE '2021-03-16' AND DATE '2021-03-19'
), events AS (
  SELECT utc::TIMESTAMP AS at_utc, event, url
  FROM read_csv('reports/hosk-crossref/2026-12-14/data/listing-events.csv', all_varchar=true)
  WHERE event IN ('Welcome post', 'Coinbase Pro deposit notice')
), timeline AS (
  SELECT at_utc, 'IOGP-linked payment' AS event, ada, url FROM wallet
  UNION ALL
  SELECT at_utc, event, NULL, url FROM events
)
SELECT at_utc, event, ada,
       date_diff('second', (SELECT at_utc FROM events WHERE event = 'Welcome post'), at_utc) AS seconds_from_welcome,
       sum(ada) OVER (PARTITION BY at_utc::DATE) AS day_ada,
       sum(ada) OVER () AS four_day_ada, url
FROM timeline ORDER BY at_utc;
