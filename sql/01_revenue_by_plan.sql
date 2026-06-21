SELECT plan, COUNT(*) AS total_customers, SUM(mrr) AS total_mrr,
       ROUND(AVG(mrr), 2) AS avg_mrr_per_customer
FROM subscriptions
GROUP BY plan
ORDER BY total_mrr DESC;