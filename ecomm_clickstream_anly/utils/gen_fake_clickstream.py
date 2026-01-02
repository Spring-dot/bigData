import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_clickstream_data(num_records=10000):
    users = [f"user_{i}" for i in range(1, 501)]
    products = [f"product_{i}" for i in range(1, 51)]
    events = ["view", "add_to_cart", "purchase"]
    
    data = []
    base_time = datetime.now() - timedelta(days=7)
    
    for _ in range(num_records):
        user = random.choice(users)
        product = random.choice(products)
        event = random.choices(events, weights=[0.7, 0.2, 0.1])[0]
        timestamp = base_time + timedelta(seconds=random.randint(0, 604800))  # 7 days
        
        data.append((user, product, event, timestamp))
    
    df = pd.DataFrame(data, columns=["user_id", "product_id", "event_type", "timestamp"])
    df.to_csv("data/clickstream_raw.csv", index=False)
    print("✅ Clickstream data generated!")

if __name__ == "__main__":
    generate_clickstream_data()
