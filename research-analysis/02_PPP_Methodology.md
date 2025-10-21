# ACT Token - Purchasing Power Parity (PPP) Methodology

## Executive Summary

The **African Currency Token (ACT)** uses a revolutionary **Purchasing Power Parity (PPP)** methodology to determine its value **independently of the US Dollar**. Instead of pegging to foreign currencies, ACT's value is anchored to the **real purchasing power** of goods and services across African economies.

**Core Principle:** 1 ACT = The cost of a standard basket of goods and services in each African country.

---

## Why PPP Instead of USD Peg?

### The USD Problem

Traditional stablecoins peg to the USD, which creates problems for African users:

1. **Foreign Currency Dependency** - Value determined by external markets
2. **USD Volatility** - US dollar fluctuates against African currencies (5-20% annually)
3. **No African Context** - Doesn't reflect local economic realities
4. **Import Inflation** - USD strength makes imports expensive
5. **Loss of Sovereignty** - African economic growth doesn't benefit token holders

### The PPP Solution

**ACT uses PPP to create truly African value:**

✅ **Independent of USD** - Value based on what goods actually cost in Africa  
✅ **Stable Purchasing Power** - Same basket always costs 1 ACT  
✅ **Local Economic Reality** - Reflects African inflation, not US inflation  
✅ **Cross-Border Fairness** - Fair value across different African economies  
✅ **African-Centric** - Economic growth in Africa increases ACT value  

---

## How PPP Valuation Works

### The Standard Basket of Goods

We track **15 common products** across 8 African countries:

#### Food & Essentials (9 items)
1. 1kg Rice
2. 1L Cooking Oil
3. 1kg Maize Flour
4. 1L Milk
5. 1 Dozen Eggs
6. 1kg Sugar
7. 1kg Tomatoes
8. 1kg Onions
9. 1 Loaf Bread

#### Protein & Services (6 items)
10. 1kg Chicken
11. Mobile Data 1GB
12. Electricity 1kWh
13. Public Transport 10km
14. Restaurant Meal (basic)
15. Rent 1BR Apartment (monthly)

**Why these items?**
- Universally consumed across Africa
- Easily price-tracked in local markets
- Represent diverse economic sectors (food, energy, transport, housing)
- Include both essentials and quality-of-life indicators

---

## Current PPP Data (October 2025)

### Basket Costs by Country

| Country | Currency | Basket Cost (Local) | Basket Cost (USD) | PPP Index |
|---------|----------|-------------------|------------------|----------|
| **Kenya** | KES | 16,925 | $130.66 | 100.0 (base) |
| **Nigeria** | NGN | 168,500 | $102.12 | 100.4 |
| **South Africa** | ZAR | 6,486 | $345.93 | 261.0 |
| **Ghana** | GHS | 1,777 | $116.91 | 952.3 |
| **Tanzania** | TZS | 442,180 | $166.86 | 38.3 |
| **Uganda** | UGX | 667,300 | $177.95 | 25.4 |
| **Egypt** | EGP | 5,618 | $114.64 | 301.3 |
| **Cameroon** | XAF | 93,850 | $155.12 | 180.3 |

### Key Insights

1. **Ghana has Highest Purchasing Power** (Index: 952.3)
   - Same basket costs only 1,777 GHS vs 16,925 KES in Kenya
   - Ghanaian users get 9.5x more purchasing power than Kenyan base

2. **South Africa More Expensive** (Index: 261.0)
   - Higher cost of living reflected in basket price
   - But still 2.6x better than USD-based comparison

3. **East Africa Similar Costs**
   - Kenya, Tanzania, Uganda show comparable basket costs in USD terms
   - But vastly different local currency amounts

4. **USD Conversion Misleading**
   - Converting to USD obscures real purchasing power differences
   - PPP reveals true economic value

---

## ACT Valuation Mechanism

### How 1 ACT Value is Determined

**Formula:**
```
1 ACT = Average Cost of Standard Basket Across All Countries
```

**Current Calculation (Q4 2025):**

```
Basket Costs (USD):
- Kenya:      $130.66
- Nigeria:    $102.12
- South Africa: $345.93
- Ghana:      $116.91
- Tanzania:   $166.86
- Uganda:     $177.95
- Egypt:      $114.64
- Cameroon:   $155.12

Average: $163.77

∴ 1 ACT ≈ $164 (purchasing power equivalent)
```

**But in each country, ACT converts to:**
- Kenya: 16,925 KES per ACT
- Nigeria: 168,500 NGN per ACT
- Ghana: 1,777 GHS per ACT
- etc.

**Result:** Each ACT buys the same basket regardless of country!

---

## Independence from USD

### How ACT Stays Independent

1. **No USD Reserves Required**
   - Unlike USDT/USDC, no need to hold dollars
   - Value comes from goods, not foreign currency

2. **Local Price Tracking**
   - Quarterly surveys of actual market prices
   - Real-time data from mobile money platforms
   - Crowdsourced price updates from users

3. **Basket Rebalancing**
   - Every quarter, recalculate basket costs
   - Adjust ACT exchange rates to maintain purchasing power
   - Transparent, algorithmic process

4. **African Economic Growth Benefits**
   - If African economies grow, basket becomes cheaper (deflation)
   - ACT gains purchasing power naturally
   - Holders benefit from regional economic success

### Example: USD vs ACT

**Scenario:** Inflation in Kenya (10% annually)

**With USD-pegged stablecoin:**
- 1 USDT = $1 USD = 129.50 KES (fixed)
- After 1 year: 1 USDT still = $1, but buys 10% less goods in Kenya
- **User loses purchasing power**

**With PPP-based ACT:**
- 1 ACT = Cost of basket (16,925 KES initially)
- After 1 year with 10% inflation: Basket costs 18,618 KES
- ACT exchange rate adjusts: 1 ACT = 18,618 KES
- **User maintains purchasing power**

---

## Comparison: Basket-Backed vs PPP Models

### Hybrid Approach (AfriLink Implementation)

AfriLink uses **BOTH** methodologies:

#### 1. Basket-Backed Reserve (Stability Layer)
- **Purpose:** Provide liquidity and external value
- **Composition:** 40% Gold, 30% USD, 30% EUR
- **Function:** Backing assets for minting/burning
- **Benefit:** Tradeable on global exchanges

#### 2. PPP Valuation (Internal Exchange Rates)
- **Purpose:** Maintain purchasing power within Africa
- **Mechanism:** Dynamic exchange rates based on local basket costs
- **Function:** Fair conversion between African currencies
- **Benefit:** Independent of USD fluctuations for African users

### How They Work Together

```
┌─────────────────────────────────────────────────┐
│         EXTERNAL VALUE (Global)                 │
│                                                 │
│   1 ACT = $1 USD (basket-backed)               │
│   Tradeable on exchanges                        │
│   Backed by gold + USD + EUR                    │
└─────────────────────────────────────────────────┘
                       ↕
┌─────────────────────────────────────────────────┐
│         INTERNAL VALUE (Africa)                 │
│                                                 │
│   1 ACT = Cost of basket in each country       │
│   Dynamic local currency rates                  │
│   PPP-adjusted conversions                      │
└─────────────────────────────────────────────────┘
```

**Example Transaction (Nigeria → Kenya):**

1. User in Nigeria has 168,500 NGN
2. Converts to ACT: 168,500 NGN = 1 ACT (PPP rate)
3. ACT backed by $1 basket reserve (external stability)
4. Sends ACT to Kenya (3-5 seconds)
5. Recipient converts: 1 ACT = 16,925 KES (PPP rate)
6. **Both sides get fair purchasing power**

**If it was pure USD peg:**
- 168,500 NGN = $102 USD = 13,189 KES
- Recipient loses 22% value due to USD conversion!

---

## Data Sources & Methodology

### Price Data Collection

**Primary Sources:**
1. **Mobile Money Platforms** - Real transaction data from M-Pesa, etc.
2. **National Statistics Offices** - Official CPI data
3. **Retail Partnerships** - Direct pricing from major chains
4. **Crowdsourced Data** - User-submitted prices (verified)
5. **Market Surveys** - Quarterly on-ground price collection

**Data Validation:**
- Multiple sources cross-referenced
- Outliers flagged and investigated
- Statistical smoothing over 30-day periods
- Geographic weighting (urban vs rural)

### Calculation Process

**Quarterly Cycle:**

**Week 1-2: Data Collection**
- Gather prices from all sources
- Validate and clean data
- Calculate median prices per item per country

**Week 3: Calculation**
- Sum basket costs for each country
- Calculate PPP exchange rates
- Model impact of rate changes

**Week 4: Implementation**
- Publish new rates (transparent process)
- 7-day transition period for rate adoption
- Monitor for arbitrage opportunities

**Continuous:**
- Real-time price monitoring
- Emergency adjustments for extreme events (>20% price shock)

---

## Benefits of PPP-Based ACT

### For Users

✅ **Stable Purchasing Power**
- Your ACT buys the same goods over time
- Protected from local inflation
- No foreign exchange risk

✅ **Fair Cross-Border Value**
- Send money between countries at fair rates
- No hidden forex markups
- Real economic parity

✅ **African Economic Alignment**
- Benefit from regional growth
- Value reflects African economic reality
- Independence from Western financial systems

### For Merchants

✅ **Predictable Costs**
- Know what goods will cost in ACT
- Price stability for inventory planning
- Reduced forex hedging needs

✅ **Regional Expansion**
- Accept ACT in multiple countries
- Single currency for pan-African business
- Simplified accounting

### For The Ecosystem

✅ **True Stability**
- Not just "stable" against USD
- Stable against what people actually buy
- Relevant stability metric

✅ **Data Infrastructure**
- Comprehensive price tracking across Africa
- Economic insights for policymakers
- Transparent inflation measurement

✅ **Financial Sovereignty**
- African-controlled value system
- Reduces dependency on dollar
- Strengthens regional integration

---

## Risk Management

### Potential Challenges

**1. Data Quality**
- **Risk:** Inaccurate or manipulated price data
- **Mitigation:** Multiple sources, statistical validation, on-ground verification

**2. Basket Relevance**
- **Risk:** Basket doesn't reflect actual consumption
- **Mitigation:** Annual review and adjustment of basket items

**3. Geographic Variation**
- **Risk:** Prices vary significantly within countries
- **Mitigation:** Urban/rural weighting, regional sub-baskets

**4. Manipulation Attempts**
- **Risk:** Actors trying to influence basket prices
- **Mitigation:** Median calculations, outlier detection, diverse data sources

**5. Emergency Situations**
- **Risk:** Wars, natural disasters affecting prices
- **Mitigation:** Emergency rate freeze mechanisms, humanitarian exceptions

### Safeguards

1. **Governance**
   - Independent price verification committee
   - Multi-stakeholder governance (users, merchants, governments)
   - Transparent methodology and calculations

2. **Technical**
   - Automated outlier detection
   - Machine learning for anomaly flagging
   - Blockchain-based price oracle for immutability

3. **Economic**
   - Basket-backed reserves as stability floor
   - Maximum 10% quarterly rate adjustment cap
   - Liquidity pools for rate transitions

---

## Implementation Roadmap

### Phase 1: Hybrid Launch (Q1-Q2 2025)
- Launch with basket-backed model (40% Gold, 30% USD, 30% EUR)
- External peg: 1 ACT = $1 USD
- Collect price data for PPP model
- **Status:** ✅ Complete

### Phase 2: PPP Data Collection (Q3-Q4 2025)
- Build comprehensive price database
- Partner with mobile money platforms for data
- Quarterly basket cost calculations
- **Status:** 🔄 In Progress

### Phase 3: PPP Exchange Rates (Q1 2026)
- Implement PPP-based local currency conversions
- Maintain $1 USD backing for global liquidity
- Dynamic rates based on quarterly surveys
- **Status:** 📅 Planned

### Phase 4: Full PPP Model (Q3 2026)
- Transition to pure PPP valuation (optional)
- External value determined by African basket cost average
- Independent from USD peg
- **Status:** 📅 Under Consideration

---

## Case Studies

### Case Study 1: Cross-Border Remittance (Nigeria → Kenya)

**Traditional USD-Based:**
- Send: 168,500 NGN
- Convert to USD: 168,500 ÷ 1,650 = $102.12
- Convert to KES: $102.12 × 129.50 = 13,224 KES
- **Recipient gets:** 13,224 KES (basket worth 0.78 ACT)
- **Loss:** 22% purchasing power

**ACT PPP-Based:**
- Send: 168,500 NGN
- Convert to ACT: 168,500 NGN = 1 ACT (PPP)
- Send ACT (instant)
- Convert to KES: 1 ACT = 16,925 KES (PPP)
- **Recipient gets:** 16,925 KES (full basket worth)
- **Loss:** 0% (+ small transaction fee)

**Winner:** Recipient gains 28% more value!

### Case Study 2: Savings Protection (6 months in Ghana)

**Scenario:** User saves 10,000 GHS over 6 months, inflation 15%

**Traditional Savings Account:**
- Start: 10,000 GHS
- Interest: 8% = 400 GHS
- End balance: 10,400 GHS
- Inflation: 15% = basket now costs 11,500 GHS
- **Purchasing power loss:** 9.6%

**USD Stablecoin:**
- Convert: 10,000 GHS ÷ 15.20 = 658 USDT
- After 6 months: Still 658 USDT
- Convert back: 658 × 15.20 = 10,001 GHS
- Inflation: Basket costs 11,500 GHS
- **Purchasing power loss:** 13%

**ACT PPP:**
- Convert: 10,000 GHS = 5.63 ACT (PPP)
- After 6 months: Still 5.63 ACT
- PPP adjustment: ACT rate now 2,044 GHS (inflation-adjusted)
- Convert back: 5.63 × 2,044 = 11,508 GHS
- **Purchasing power maintained:** 0% loss

**Winner:** ACT preserves full purchasing power!

---

## Technical Specifications

### PPP Exchange Rate Oracle

**Smart Contract Architecture:**
```
PPPOracle
├── PriceDataFeeds (8 countries × 15 items)
├── BasketCalculator
│   ├── MedianPrice()
│   ├── BasketTotal()
│   └── PPPRate()
├── RateGovernor
│   ├── QuarterlyUpdate()
│   ├── EmergencyAdjust()
│   └── RatePublish()
└── ExchangeRateProvider
    ├── GetRate(currency)
    ├── GetHistory()
    └── ValidateRate()
```

**Update Frequency:**
- Quarterly: Full basket recalculation
- Weekly: Price data monitoring
- Daily: Emergency threshold checks
- Real-time: Rate provision to exchanges

**Data Storage:**
- On-chain: Quarterly PPP rates (immutable)
- IPFS: Detailed price data and methodology
- Database: Real-time price feeds for calculations

---

## Conclusion

The **PPP-based ACT methodology** represents a fundamental shift in how we think about stablecoins:

**Traditional Approach:**
- Stability = pegged to foreign currency (USD)
- Value = what foreigners say it's worth
- Users = subject to external economics

**PPP Approach:**
- Stability = consistent purchasing power
- Value = what goods actually cost in Africa
- Users = benefit from regional economic reality

**The Result:**
A truly African financial instrument that:
- ✅ Maintains purchasing power across borders
- ✅ Operates independently of USD fluctuations
- ✅ Reflects real economic conditions in Africa
- ✅ Creates fair value for cross-border transactions
- ✅ Builds financial sovereignty for the continent

**This is more than a stablecoin. It's economic self-determination.**

---

## Data Files Reference

### Available Data Files

1. **`ppp_comparison.json`**
   - PPP rates for 8 countries
   - Basket costs in local and USD
   - Purchasing power indices
   - ACT valuation methodology

2. **`product_prices_africa.json`**
   - Detailed prices for all 15 basket items
   - All 8 countries
   - Local currency and USD equivalent

3. **`product_prices_africa.csv`**
   - Same data in CSV format
   - 120 rows (8 countries × 15 products)
   - Ready for Excel/Python analysis

### Usage Examples

**Load PPP Data (Python):**
```python
import json
with open('ppp_comparison.json') as f:
    ppp_data = json.load(f)

# Get PPP rate for Nigeria
nigeria = next(c for c in ppp_data['countries'] if c['country'] == 'Nigeria')
print(f"1 ACT = {nigeria['act_ppp_value_local']} NGN")
```

**Analyze Product Prices (Python):**
```python
import pandas as pd
prices = pd.read_csv('product_prices_africa.csv')

# Compare rice prices across countries
rice_prices = prices[prices['product'] == '1kg Rice']
print(rice_prices[['country', 'price_local', 'price_usd']])
```

---

**Document Version:** 1.0  
**Last Updated:** 2025-10-22  
**Data Current As Of:** Q4 2025  
**Next PPP Review:** 2026-01-01  

---

**Built by MiniMax Agent** | AfriLink Platform Documentation
