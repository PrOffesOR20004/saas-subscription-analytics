SELECT s.plan, COUNT(u.customer_id) AS total_sessions,
       ROUND(AVG(u.session_minutes), 2) AS avg_session_minutes,
       COUNT(DISTINCT u.customer_id) AS active_users
FROM usage_logs u
JOIN subscriptions s ON u.customer_id = s.customer_id
GROUP BY s.plan
ORDER BY avg_session_minutes DESC;