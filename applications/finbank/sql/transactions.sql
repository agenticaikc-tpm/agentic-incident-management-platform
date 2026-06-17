-- FinBank Transactions Diagnostic Queries

-- Check failed transactions in last hour
SELECT COUNT(*) as failed, error_type
FROM transactions
WHERE status = 'failed' AND created_at > NOW() - INTERVAL 1 HOUR
GROUP BY error_type;

-- Lock wait analysis
SELECT * FROM information_schema.INNODB_LOCK_WAITS;

-- Replication lag check
SHOW SLAVE STATUS;

-- Active transactions holding locks
SELECT trx_id, trx_state, trx_started, trx_tables_locked, trx_rows_locked
FROM information_schema.INNODB_TRX
ORDER BY trx_started;

-- Deadlock log
SHOW ENGINE INNODB STATUS;
