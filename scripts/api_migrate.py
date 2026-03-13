import pandas as pd
import json
from sqlalchemy import create_engine
import os

# Paths
base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
customers_json = os.path.join(base_path, 'data', 'api_customers.json')
subscriptions_json = os.path.join(base_path, 'data', 'api_subscriptions.json')

# Load JSON
with open(customers_json) as f:
    customers_data = json.load(f)

with open(subscriptions_json) as f:
    subscriptions_data = json.load(f)

# Convert to DataFrame
customers = pd.DataFrame(customers_data).drop_duplicates()
subscriptions = pd.DataFrame(subscriptions_data).drop_duplicates()

# Validation
subscriptions = subscriptions[subscriptions['CustomerID'].isin(customers['CustomerID'])]

# Save to SQLite
engine = create_engine(f'sqlite:///{os.path.join(base_path, "data", "api_customer_db.sqlite")}')
customers.to_sql('customers', con=engine, if_exists='replace', index=False)
subscriptions.to_sql('subscriptions', con=engine, if_exists='replace', index=False)

print("API data imported, validated, and saved to SQLite successfully!")