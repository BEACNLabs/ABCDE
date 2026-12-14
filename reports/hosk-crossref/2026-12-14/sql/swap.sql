-- The fill spends the same output that the order created.
WITH ledger AS (
  SELECT *, CASE WHEN side = 'inputs' THEN -1 ELSE 1 END AS sign
  FROM read_csv('reports/hosk-crossref/2026-12-14/data/swap-ledger.csv', all_varchar=true)
), orders AS (
  SELECT o.tx AS order_tx, f.tx AS fill_tx, o.ref AS spent_output,
         date_diff('second', o.utc::TIMESTAMP, f.utc::TIMESTAMP) AS delay_seconds
  FROM ledger o JOIN ledger f ON o.ref = f.ref
  WHERE o.role = 'order script' AND o.side = 'outputs'
    AND f.role = 'order script' AND f.side = 'inputs'
)
SELECT role, sum(sign * ada::DECIMAL(24,6)) AS net_ada,
       sum(sign * usdm::DECIMAL(24,6)) AS net_usdm,
       delay_seconds, spent_output, fill_tx
FROM ledger JOIN orders ON tx IN (order_tx, fill_tx)
WHERE role IN ('identified payment address', 'pool')
GROUP BY role, delay_seconds, spent_output, fill_tx ORDER BY role;
