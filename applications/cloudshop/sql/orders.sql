-- CloudShop Orders Diagnostic Queries

-- Check pending order count
SELECT COUNT(*) as pending_orders FROM orders WHERE status = 'pending';

-- Identify slow order queries
SELECT query, calls, mean_exec_time, total_exec_time
FROM pg_stat_statements
WHERE query LIKE '%orders%'
ORDER BY mean_exec_time DESC
LIMIT 10;

-- Check order processing backlog
SELECT status, COUNT(*) as count, AVG(EXTRACT(EPOCH FROM (NOW() - created_at))) as avg_age_seconds
FROM orders
WHERE created_at > NOW() - INTERVAL '1 hour'
GROUP BY status;

-- Connection pool status
SELECT state, COUNT(*) FROM pg_stat_activity GROUP BY state;
