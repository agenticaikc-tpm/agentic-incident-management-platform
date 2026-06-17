-- FinBank Accounts Diagnostic Queries

-- Check account balance consistency between primary and replica
SELECT a.account_id, a.balance as primary_balance
FROM accounts a
ORDER BY a.last_updated DESC LIMIT 10;

-- Account lock contention
SELECT COUNT(*) as locked_accounts
FROM information_schema.INNODB_LOCKS
WHERE lock_table LIKE '%accounts%';

-- Recent account modifications
SELECT account_id, balance, last_updated
FROM accounts
WHERE last_updated > NOW() - INTERVAL 1 HOUR
ORDER BY last_updated DESC;
