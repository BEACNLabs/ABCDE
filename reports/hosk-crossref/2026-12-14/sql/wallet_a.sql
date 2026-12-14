-- Each row asks a distinct funding question. Never add the rows together.
WITH wallet AS (
  SELECT address, ada::DECIMAL(24,6) AS prior_rounded
  FROM read_csv('reports/hosk-crossref/2026-12-10/receipts/f27/exact_totals.csv', all_varchar=true)
  WHERE entity = 'Wallet A' AND direction = 'received' AND counterparty LIKE 'hub %'
), hub AS (
  SELECT h.*
  FROM read_csv('reports/hosk-crossref/2026-12-14/data/hub-spends.csv', all_varchar=true) h
  JOIN wallet w ON h.address = w.address
), welcome AS (
  SELECT h.* FROM hub h
  JOIN read_csv('reports/hosk-crossref/2026-12-14/data/welcome-payments.csv', all_varchar=true) b
    ON h.tx = b.tx AND h."index" = b."index"
), next_outputs AS (
  SELECT DISTINCT n.tx, n."index", n.ada, n.utc, n.address
  FROM read_csv('reports/hosk-crossref/2026-12-14/data/hub-next-outputs.csv', all_varchar=true) n
  JOIN hub ON n.tx = hub.spent_tx
  JOIN read_csv('reports/hosk-crossref/2026-12-14/data/f26-addresses.csv', all_varchar=true) f
    ON n.address = f.address
), selected AS (
  SELECT 'Genesis to hub D1' AS test, tx, ada, utc, address FROM hub
  UNION ALL
  SELECT 'Hub D1 to F26 first spends', tx, ada, utc, address FROM next_outputs
  UNION ALL
  SELECT 'Welcome 100M to D1', tx, ada, utc, address FROM welcome
  UNION ALL
  SELECT 'Welcome 100M to first-spend F26 outputs', tx, ada, utc, address
  FROM next_outputs WHERE tx IN (SELECT spent_tx FROM welcome)
), other AS (
  SELECT "case" AS test, sum(capacity_lovelace::BIGINT) * 0.000001 AS max_other_ada
  FROM read_csv('reports/hosk-crossref/2026-12-14/data/funding-cuts.csv', all_varchar=true)
  WHERE network = 'outside' GROUP BY "case"
)
SELECT test, count(*) AS outputs, count(DISTINCT tx) AS transactions,
       count(DISTINCT address) AS recipients, max(utc) AS last_utc,
       sum(ada::DECIMAL(24,6)) AS gross_ada,
       sum(ada::DECIMAL(24,6)) - max_other_ada AS minimum_from_named_source_ada,
       CASE WHEN test = 'Genesis to hub D1' THEN (SELECT prior_rounded FROM wallet) END AS f27_ada
FROM selected JOIN other USING (test)
GROUP BY test, max_other_ada ORDER BY test;
