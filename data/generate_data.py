import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import random

fake = Faker()
random.seed(42)
np.random.seed(42)

NUM_CUSTOMERS = 800
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2026, 6, 1)

PLANS = {"Starter": 999, "Growth": 2999, "Enterprise": 9999}
FEATURES = ["case_search", "document_drafting", "billing", "analytics_dashboard", "client_portal"]

def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

customers, subscriptions, usage_logs = [], [], []

for cid in range(1, NUM_CUSTOMERS + 1):
    signup_date = random_date(START_DATE, END_DATE - timedelta(days=30))
    plan = random.choices(list(PLANS.keys()), weights=[0.5, 0.35, 0.15])[0]
    company_size = random.choice(["1-10", "11-50", "51-200", "201-500", "500+"])
    country = random.choice(["India", "USA", "UK", "Germany", "UAE", "Singapore"])

    customers.append({
        "customer_id": cid, "company_name": fake.company(),
        "signup_date": signup_date.date(), "plan": plan,
        "company_size": company_size, "country": country
    })

    churn_prob = {"Starter": 0.45, "Growth": 0.25, "Enterprise": 0.10}[plan]
    is_churned = random.random() < churn_prob
    sub_end = None
    if is_churned:
        sub_end = signup_date + timedelta(days=random.randint(30, 540))
        if sub_end > END_DATE:
            sub_end = None

    subscriptions.append({
        "customer_id": cid, "plan": plan, "mrr": PLANS[plan],
        "start_date": signup_date.date(),
        "end_date": sub_end.date() if sub_end else None,
        "status": "churned" if sub_end else "active"
    })

    active_end = sub_end if sub_end else END_DATE
    current = signup_date
    while current < active_end:
        if random.random() < 0.7:
            usage_logs.append({
                "customer_id": cid, "log_date": current.date(),
                "feature_used": random.choice(FEATURES),
                "session_minutes": round(np.random.exponential(15), 1)
            })
        current += timedelta(days=random.randint(1, 5))

pd.DataFrame(customers).to_csv("data/customers.csv", index=False)
pd.DataFrame(subscriptions).to_csv("data/subscriptions.csv", index=False)
pd.DataFrame(usage_logs).to_csv("data/usage_logs.csv", index=False)

print(f"Generated {len(customers)} customers, {len(subscriptions)} subscriptions, {len(usage_logs)} usage logs")