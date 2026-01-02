import pandas as pd
import os

print("📊 Analyzing aggregated data...")

os.makedirs("data/processed", exist_ok=True)

df = pd.read_parquet("data/processed/aggregated_data.parquet")

# Convert to pivot form: product_id vs event_type
pivot = df.pivot(index="product_id", columns="event_type", values="event_count").fillna(0)

# Add conversion rate metric
pivot["conversion_rate"] = pivot["purchase"] / pivot["view"].replace(0, 1)

# Add ranking columns
pivot["rank_by_purchase"] = pivot["purchase"].rank(ascending=False)
pivot.reset_index(inplace=True)

# Save to CSV for dashboard
pivot.to_csv("data/processed/metrics.csv", index=False)
print("✅ Metrics file generated: data/processed/metrics.csv")
