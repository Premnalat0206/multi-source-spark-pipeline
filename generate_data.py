import pandas as pd
import random
from faker import Faker
import json

fake = Faker()

# -----------------------------
# Generate JSON Users Data
# -----------------------------

users = []

for user_id in range(1, 101):

    users.append({
        "user_id": user_id,
        "customer_name": fake.name(),
        "country": random.choice([
            "India",
            "USA",
            "UK",
            "Canada"
        ]),
        "email": fake.email()
    })

with open("data/raw/users.json", "w") as f:

    json.dump(users, f, indent=4)

print("users.json generated")


# -----------------------------
# Generate CSV Customer Data
# -----------------------------

subscriptions = []

for customer_id in range(1, 101):

    subscriptions.append({
        "customerId": customer_id,
        "subscription_type": random.choice([
            "Basic",
            "Premium",
            "Enterprise"
        ]),
        "monthly_spend": random.randint(100, 5000),
        "status": random.choice([
            "Active",
            "Inactive"
        ])
    })

subscriptions_df = pd.DataFrame(subscriptions)

subscriptions_df.to_csv(
    "data/raw/customers.csv",
    index=False
)

print("customers.csv generated")


# -----------------------------
# Generate API Response Data
# -----------------------------

activities = []

for post_id in range(1, 501):

    activities.append({
        "userId": random.randint(1, 100),
        "postId": post_id,
        "activity_type": random.choice([
            "Login",
            "Purchase",
            "View",
            "Logout"
        ]),
        "timestamp": fake.date_time_this_year().isoformat()
    })

with open("data/raw/api_response.json", "w") as f:

    json.dump(activities, f, indent=4)

print("api_response.json generated")

print("All datasets generated successfully")