# AfriLink Platform Data Files

## Overview
This directory contains comprehensive data files for the AfriLink platform, including sample transactions, economic projections, basket composition details, and user demographics.

## Data Files

### 1. Basket Composition (`basket_composition.json`)
**Purpose:** Defines the ACT token's backing asset composition.

**Structure:**
```json
{
  "last_updated": "ISO 8601 timestamp",
  "basket_value_usd": 1.00,
  "components": [
    {
      "asset": "Asset name",
      "weight": "Percentage as decimal",
      "value_usd": "Dollar value per ACT",
      "holdings_per_act": "Units held per token"
    }
  ]
}
```

**Key Metrics:**
- 40% Gold (XAU) - Physical gold or ETF holdings
- 30% US Dollar (USD) - Fiat reserves
- 30% Euro (EUR) - Fiat reserves
- Quarterly rebalancing schedule
- Real-time asset pricing from oracle feeds

---

### 2. Sample Transactions (`sample_transactions.json`, `sample_transactions.csv`)
**Purpose:** 500 sample transaction records demonstrating platform usage patterns.

**Fields:**
- `transaction_id`: Unique identifier (TX000001 - TX000500)
- `timestamp`: ISO 8601 datetime
- `type`: Transaction type (send, receive, exchange, deposit, withdrawal)
- `from_wallet`: Sender wallet ID
- `to_wallet`: Recipient wallet ID
- `amount`: Transaction amount
- `currency`: Currency code (ACT, KES, NGN, ZAR, GHS, TZS, UGX)
- `fee_usd`: Transaction fee in USD
- `status`: Transaction status (completed, pending)
- `stellar_tx_hash`: Stellar blockchain transaction hash

**Use Cases:**
- Transaction pattern analysis
- Fee optimization modeling
- Volume forecasting
- User behavior studies

---

### 3. Economic Projections (`economic_projections.json`, `economic_projections.csv`)
**Purpose:** 5-year growth projections (2025-2029) for key platform metrics.

**Metrics:**
- `total_users`: Total registered users
- `active_monthly_users`: Monthly active users (MAU)
- `total_transactions`: Cumulative transaction count
- `transaction_volume_usd`: Total volume in USD
- `act_tokens_in_circulation`: Circulating token supply
- `average_transaction_value_usd`: Mean transaction size
- `revenue_usd`: Platform revenue (transaction fees)
- `operating_costs_usd`: Operational expenses
- `net_profit_usd`: Net profitability

**Growth Assumptions:**
- User growth: 80% year-over-year
- Transaction volume: 85% YoY
- Market penetration: Progressive across 8 African countries

---

### 4. Exchange Rates (`exchange_rates.json`)
**Purpose:** Current exchange rates for ACT token against supported currencies.

**Currencies Supported:**
- USD, EUR (Global reserve currencies)
- KES (Kenya Shilling)
- NGN (Nigerian Naira)
- ZAR (South African Rand)
- GHS (Ghanaian Cedi)
- TZS (Tanzanian Shilling)
- UGX (Ugandan Shilling)
- XAF (Central African CFA Franc)
- EGP (Egyptian Pound)

**Additional Data:**
- 24-hour volatility metrics
- Last updated timestamp
- Base currency (ACT)

---

### 5. User Demographics (`user_demographics.csv`)
**Purpose:** User distribution across countries and age groups.

**Dimensions:**
- 8 countries (Kenya, Nigeria, South Africa, Ghana, Tanzania, Uganda, Egypt, Cameroon)
- 5 age groups (18-24, 25-34, 35-44, 45-54, 55+)
- 40 total demographic segments

**Metrics per Segment:**
- Total users
- Average transaction value (USD)
- Average monthly transaction count

**Insights:**
- Market penetration by geography
- Age-based usage patterns
- Transaction behavior by demographics

---

### 6. Monthly Growth Metrics (`monthly_growth_metrics.csv`)
**Purpose:** Month-by-month growth tracking for 2025.

**Monthly Metrics:**
- New user acquisition
- Total cumulative users
- Transaction count
- Transaction volume (USD)
- Revenue generated
- User retention rate

**Analysis Use:**
- Growth trend identification
- Seasonal pattern detection
- Retention cohort analysis
- Revenue forecasting

---

## Data Usage Guidelines

### For Developers
```javascript
// Load transaction data
const transactions = require('./sample_transactions.json');

// Filter by type
const exchanges = transactions.filter(tx => tx.type === 'exchange');

// Calculate total volume
const totalVolume = transactions.reduce((sum, tx) => sum + tx.amount, 0);
```

### For Analysts
```python
import pandas as pd
import json

# Load projections
projections = pd.read_csv('economic_projections.csv')

# Calculate growth rates
projections['user_growth'] = projections['total_users'].pct_change()

# Load basket composition
with open('basket_composition.json') as f:
    basket = json.load(f)
```

### For Presentations
- Use `economic_projections.csv` for growth charts
- Reference `basket_composition.json` for token mechanics
- Cite `user_demographics.csv` for market insights
- Display `exchange_rates.json` for currency support scope

---

## Data Freshness

- **basket_composition.json**: Updated quarterly (last: 2025-10-22)
- **exchange_rates.json**: Updated real-time (snapshot: 2025-10-22)
- **sample_transactions**: Synthetic data (2025-01-01 to 2025-10-27)
- **economic_projections**: Annual review cycle
- **user_demographics**: Updated monthly
- **monthly_growth_metrics**: Updated monthly

---

## Data Integrity

All data files have been:
- ✓ Validated for schema compliance
- ✓ Checked for logical consistency
- ✓ Seeded with reproducible randomization (seed: 42)
- ✓ Cross-referenced with platform constraints

---

## Support

For questions about data structure, usage, or updates:
- Review the main AfriLink documentation
- Check the API reference for live data endpoints
- Consult the technical methodology document

---

## NEW: Purchasing Power Parity (PPP) Data

### 7. PPP Comparison Data (`ppp_comparison.json`)
**Purpose:** Purchasing Power Parity analysis comparing ACT value across 8 African countries.

**Structure:**
```json
{
  "last_updated": "ISO timestamp",
  "methodology": "PPP based on common goods basket",
  "base_country": "Kenya",
  "countries": [
    {
      "country": "Country name",
      "currency": "Currency code",
      "basket_total_local": "Total basket cost in local currency",
      "basket_total_usd": "Basket cost in USD",
      "ppp_rate_vs_kenya": "PPP exchange rate",
      "purchasing_power_index": "Relative purchasing power"
    }
  ]
}
```

**Key Metrics:**
- 8 African countries (Kenya, Nigeria, South Africa, Ghana, Tanzania, Uganda, Egypt, Cameroon)
- 15-item standardbasket of goods
- PPP rates independent of USD
- Purchasing power indices showing real economic value

**Use Cases:**
- Understanding ACT value independence from USD
- Fair cross-border exchange rates
- Economic comparison across African markets
- Inflation-adjusted valuations

---

### 8. Product Prices Across Africa (`product_prices_africa.json`)
**Purpose:** Detailed pricing data for 15 common products across 8 countries.

**Products Tracked:**
- **Food:** Rice, cooking oil, maize flour, milk, eggs, sugar, tomatoes, onions, bread, chicken
- **Services:** Mobile data (1GB), electricity (1kWh), public transport (10km), restaurant meal
- **Housing:** 1-bedroom apartment rent (monthly)

**Countries:** Kenya, Nigeria, South Africa, Ghana, Tanzania, Uganda, Egypt, Cameroon

**Use Cases:**
- PPP calculations
- Cost of living comparisons
- Market basket analysis
- Inflation tracking
- Fair value determination for ACT token

---

### 9. Product Prices CSV (`product_prices_africa.csv`)
**Format:** CSV  
**Records:** 120 (8 countries × 15 products)  

**Fields:**
- `country`: Country name
- `currency`: Local currency code
- `product`: Product description
- `price_local`: Price in local currency
- `price_usd`: Equivalent price in USD

**Use Cases:**
- Spreadsheet analysis
- Data visualization
- Economic research
- Price comparison charts

---

## PPP Methodology

The Purchasing Power Parity (PPP) methodology allows ACT to maintain value **independent of the US Dollar** by basing value on actual purchasing power across African economies.

**Core Principle:**
```
1 ACT = Cost of standard basket of goods in each country
```

**Example:**
- In Kenya: 1 ACT = 16,925 KES (buys the full basket)
- In Nigeria: 1 ACT = 168,500 NGN (buys the same basket)
- In Ghana: 1 ACT = 1,777 GHS (buys the same basket)

**Result:** Same purchasing power across all countries, independent of USD fluctuations!

**For detailed methodology, see:** `../research-analysis/02_PPP_Methodology.md`

