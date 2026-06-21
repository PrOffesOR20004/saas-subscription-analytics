SELECT c.customer_id, c.company_name, s.plan, s.status,
       MAX(u.log_date) AS last_active_date,
       julianday('2026-06-01') - julianday(MAX(u.log_date)) AS days_since_last_active
FROM customers c
JOIN subscriptions s ON c.customer_id = s.customer_id
LEFT JOIN usage_logs u ON c.customer_id = u.customer_id
WHERE s.status = 'active'
GROUP BY c.customer_id
HAVING days_since_last_active > 30 OR last_active_date IS NULL
ORDER BY days_since_last_active DESC
LIMIT 20;