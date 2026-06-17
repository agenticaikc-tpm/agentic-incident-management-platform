-- CloudShop Payments Diagnostic Queries

-- Check failed payments in last hour
SELECT COUNT(*) as failed_payments, gateway_response
FROM payments
WHERE status = 'failed' AND created_at > NOW() - INTERVAL '1 hour'
GROUP BY gateway_response;

-- Payment success rate
SELECT
  ROUND(SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END)::numeric / COUNT(*) * 100, 2) as success_rate
FROM payments
WHERE created_at > NOW() - INTERVAL '1 hour';

-- Payment processing time distribution
SELECT
  PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY processing_time_ms) as p50,
  PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY processing_time_ms) as p95,
  PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY processing_time_ms) as p99
FROM payments
WHERE created_at > NOW() - INTERVAL '1 hour';
