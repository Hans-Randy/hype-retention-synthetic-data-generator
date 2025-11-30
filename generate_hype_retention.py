import pandas as pd
import numpy as np
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Synthetic generator parameters
num_records = 3000

countries = [
    "USA",
    "Canada",
    "UK",
    "Germany",
    "France",
    "Italy",
    "Spain",
    "Mexico",
    "Brazil",
    "India",
    "Japan",
    "Australia",
    "South Korea",
    "Netherlands",
    "Sweden",
    "Norway",
    "Denmark",
    "Finland",
    "Russia",
    "China",
    "South Africa",
    "New Zealand",
    "Ireland",
    "Switzerland",
    "Belgium",
    "Austria",
    "Poland",
    "Portugal",
    "Greece",
    "Turkey",
    "Argentina",
    "Chile",
    "Colombia",
    "Peru",
    "Venezuela",
    "Czech Republic",
    "Hungary",
    "Romania",
    "Slovakia",
    "Bulgaria",
    "Croatia",
    "Slovenia",
    "Ukraine",
    "Belarus",
    "Lithuania",    
    "Latvia",
    "Estonia",
]

def generate_record(i):
    age = np.random.randint(18, 60)
    country = random.choice(countries)
    engagement = np.round(np.random.normal(65, 20), 1)
    engagement = float(np.clip(engagement, 0, 100))
    avg_session = np.round(np.random.normal(30, 10), 1)
    avg_session = float(np.clip(avg_session, 3, 90))
    purchases = int(np.random.poisson(3))
    sentiment = np.round(np.random.normal(0.3, 0.4), 2)
    sentiment = float(np.clip(sentiment, -1, 1))
    sub_length = np.random.randint(3, 24)
    
    # Simulate churn probability inversely related to engagement
    churn_prob = (1 - (engagement / 100)) * 0.8 + (0.3 - sentiment * 0.2)
    churn = np.random.rand() < np.clip(churn_prob, 0.05, 0.95)
    
    return {
        "user_id": f"U{i:04d}",
        "age": age,
        "country": country,
        "engagement_score": engagement,
        "avg_session_time_min": avg_session,
        "purchases_last_6mo": purchases,
        "feedback_sentiment": sentiment,
        "subscription_length_months": sub_length,
        "churned": churn,
    }

# Generate dataset
data = [generate_record(i) for i in range(1, num_records + 1)]
df = pd.DataFrame(data)

# Save as CSV
df.to_csv(F"HYPE_Retention_{num_records}.csv", index=False)
print(F"HYPE_Retention_{num_records}.csv generated with", len(df), "rows")
print(df.head())