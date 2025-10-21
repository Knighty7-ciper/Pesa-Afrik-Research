import json
import csv
from datetime import datetime, timedelta
import random

# Set seed for reproducibility
random.seed(42)

# 1. ACT Basket Composition Data
basket_composition = {
    "last_updated": "2025-10-22T00:00:00Z",
    "basket_value_usd": 1.00,
    "components": [
        {
            "asset": "Gold (XAU)",
            "weight": 0.40,
            "value_usd": 0.40,
            "troy_ounces_per_act": 0.0001485,
            "current_gold_price_usd": 2693.50
        },
        {
            "asset": "US Dollar (USD)",
            "weight": 0.30,
            "value_usd": 0.30,
            "holdings_per_act": 0.30,
            "exchange_rate": 1.00
        },
        {
            "asset": "Euro (EUR)",
            "weight": 0.30,
            "value_usd": 0.30,
            "holdings_per_act": 0.275,
            "exchange_rate": 1.09
        }
    ],
    "rebalancing_frequency": "quarterly",
    "last_rebalance_date": "2025-10-01",
    "next_rebalance_date": "2026-01-01"
}

with open('AfriLink-Research-Update/data/basket_composition.json', 'w') as f:
    json.dump(basket_composition, f, indent=2)

# 2. Sample Transaction Data
transactions = []
tx_types = ['send', 'receive', 'exchange', 'deposit', 'withdrawal']
currencies = ['ACT', 'KES', 'NGN', 'ZAR', 'GHS', 'TZS', 'UGX']
start_date = datetime(2025, 1, 1)

for i in range(500):
    tx_date = start_date + timedelta(days=random.randint(0, 300))
    transactions.append({
        "transaction_id": f"TX{str(i+1).zfill(6)}",
        "timestamp": tx_date.isoformat(),
        "type": random.choice(tx_types),
        "from_wallet": f"WALLET{random.randint(1000, 9999)}",
        "to_wallet": f"WALLET{random.randint(1000, 9999)}",
        "amount": round(random.uniform(10, 5000), 2),
        "currency": random.choice(currencies),
        "fee_usd": round(random.uniform(0.01, 0.50), 4),
        "status": random.choice(['completed', 'completed', 'completed', 'pending']),
        "stellar_tx_hash": f"0x{''.join(random.choices('abcdef0123456789', k=64))}"
    })

with open('AfriLink-Research-Update/data/sample_transactions.json', 'w') as f:
    json.dump(transactions, f, indent=2)

# CSV version
with open('AfriLink-Research-Update/data/sample_transactions.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=transactions[0].keys())
    writer.writeheader()
    writer.writerows(transactions)

# 3. Economic Projections (5-year forecast)
projections = []
base_year = 2025
for year in range(5):
    projections.append({
        "year": base_year + year,
        "total_users": int(50000 * (1.8 ** year)),
        "active_monthly_users": int(35000 * (1.7 ** year)),
        "total_transactions": int(500000 * (1.9 ** year)),
        "transaction_volume_usd": int(10000000 * (1.85 ** year)),
        "act_tokens_in_circulation": int(5000000 * (1.6 ** year)),
        "average_transaction_value_usd": round(20 * (1.02 ** year), 2),
        "revenue_usd": int(50000 * (2.0 ** year)),
        "operating_costs_usd": int(30000 * (1.5 ** year)),
        "net_profit_usd": int(20000 * (2.5 ** year))
    })

with open('AfriLink-Research-Update/data/economic_projections.json', 'w') as f:
    json.dump(projections, f, indent=2)

with open('AfriLink-Research-Update/data/economic_projections.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=projections[0].keys())
    writer.writeheader()
    writer.writerows(projections)

# 4. Currency Exchange Rates
exchange_rates = {
    "last_updated": "2025-10-22T00:00:00Z",
    "base_currency": "ACT",
    "rates": {
        "USD": 1.00,
        "EUR": 0.92,
        "KES": 129.50,
        "NGN": 1650.00,
        "ZAR": 18.75,
        "GHS": 15.20,
        "TZS": 2650.00,
        "UGX": 3750.00,
        "XAF": 605.00,
        "EGP": 49.00
    },
    "volatility_24h": {
        "USD": 0.0001,
        "EUR": 0.0002,
        "KES": 0.0150,
        "NGN": 0.0200,
        "ZAR": 0.0180,
        "GHS": 0.0120,
        "TZS": 0.0140,
        "UGX": 0.0160,
        "XAF": 0.0050,
        "EGP": 0.0110
    }
}

with open('AfriLink-Research-Update/data/exchange_rates.json', 'w') as f:
    json.dump(exchange_rates, f, indent=2)

# 5. User Demographics Data
demographics = []
countries = ['Kenya', 'Nigeria', 'South Africa', 'Ghana', 'Tanzania', 'Uganda', 'Egypt', 'Cameroon']
age_groups = ['18-24', '25-34', '35-44', '45-54', '55+']

for country in countries:
    for age_group in age_groups:
        demographics.append({
            "country": country,
            "age_group": age_group,
            "users": random.randint(1000, 15000),
            "avg_transaction_value_usd": round(random.uniform(15, 150), 2),
            "avg_monthly_transactions": round(random.uniform(2, 20), 1)
        })

with open('AfriLink-Research-Update/data/user_demographics.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=demographics[0].keys())
    writer.writeheader()
    writer.writerows(demographics)

# 6. Monthly Growth Metrics
monthly_metrics = []
start_month = datetime(2025, 1, 1)
for month in range(12):
    current_month = start_month + timedelta(days=30*month)
    monthly_metrics.append({
        "month": current_month.strftime("%Y-%m"),
        "new_users": random.randint(3000, 8000),
        "total_users": 50000 + (month * 5000),
        "transactions": random.randint(40000, 80000),
        "volume_usd": random.randint(800000, 1500000),
        "revenue_usd": random.randint(4000, 8000),
        "user_retention_rate": round(random.uniform(0.75, 0.92), 3)
    })

with open('AfriLink-Research-Update/data/monthly_growth_metrics.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=monthly_metrics[0].keys())
    writer.writeheader()
    writer.writerows(monthly_metrics)

print("✓ All data files generated successfully!")
print(f"  - basket_composition.json")
print(f"  - sample_transactions.json & .csv (500 records)")
print(f"  - economic_projections.json & .csv")
print(f"  - exchange_rates.json")
print(f"  - user_demographics.csv")
print(f"  - monthly_growth_metrics.csv")
