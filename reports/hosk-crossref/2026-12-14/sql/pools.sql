-- The saved outside-funding cut is in lovelace. Replay the graph to rederive it.
WITH eligible AS (
  SELECT tx, "index", utc, ada::DECIMAL(24,6) AS ada
  FROM read_csv('reports/hosk-crossref/2026-12-14/data/pool-outs.csv', all_varchar=true)
  WHERE in_exclusive_total = 'True'
), pool AS (
  SELECT count(*) AS payment_outputs, count(DISTINCT tx) AS transactions,
         count(DISTINCT utc::DATE) AS utc_days, sum(ada) AS gross_ada
  FROM eligible
), other AS (
  SELECT sum(capacity_lovelace::BIGINT) * 0.000001 AS max_other_ada
  FROM read_csv('reports/hosk-crossref/2026-12-14/data/funding-cuts.csv', all_varchar=true)
  WHERE "case" = 'Pool payments' AND network = 'outside'
)
SELECT pool.*, max_other_ada, gross_ada - max_other_ada AS minimum_from_allocation_ada
FROM pool CROSS JOIN other;
