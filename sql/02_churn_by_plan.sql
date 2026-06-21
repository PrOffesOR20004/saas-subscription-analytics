SELECT plan, COUNT(*) AS total_customers,
       SUM(CASE WHEN status='churned' THEN 1 ELSE 0 END) AS churned,
       ROUND(100.0 * SUM(CASE WHEN status='churned' THEN 1 ELSE 0 END) / COUNT(*), 2) AS churn_rate_pct
FROM subscriptions
GROUP BY plan
ORDER BY churn_rate_pct DESC;