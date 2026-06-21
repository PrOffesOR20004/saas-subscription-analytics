SELECT c.country, COUNT(DISTINCT c.customer_id) AS total_customers, SUM(s.mrr) AS total_mrr
FROM customers c
JOIN subscriptions s ON c.customer_id = s.customer_id
WHERE s.status = 'active'
GROUP BY c.country
ORDER BY total_mrr DESC
LIMIT 5;