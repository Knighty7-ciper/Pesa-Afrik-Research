# AfriLink Platform - Developer Quick Start Guide
**Version**: 2.0  
**Audience**: Developers, Technical Partners  
**Date**: October 2025  
**Author**: MiniMax Agent

---

## Table of Contents
1. [Prerequisites](#1-prerequisites)
2. [Local Development Setup](#2-local-development-setup)
3. [Running the Platform](#3-running-the-platform)
4. [Making Your First API Call](#4-making-your-first-api-call)
5. [Testing Transactions](#5-testing-transactions)
6. [Troubleshooting](#6-troubleshooting)

---

## 1. Prerequisites

### Required Software

```bash
# Check if installed:
node --version    # Required: v18+ or v20+
npm --version     # Required: v9+
mysql --version   # Required: v8.0+
git --version     # Required: v2.30+

# Optional but recommended:
docker --version  # For containerized development
redis-cli --version  # For caching
```

### Installation Instructions

**Node.js** (if not installed):
```bash
# Using nvm (recommended)
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
nvm install 20
nvm use 20

# Or download from: https://nodejs.org/
```

**MySQL**:
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install mysql-server
sudo systemctl start mysql

# macOS (Homebrew)
brew install mysql
brew services start mysql

# Windows
# Download from: https://dev.mysql.com/downloads/installer/
```

**Redis** (Optional):
```bash
# Ubuntu/Debian
sudo apt install redis-server
sudo systemctl start redis

# macOS
brew install redis
brew services start redis
```

### Stellar Account Setup

You'll need a Stellar testnet account:

1. **Create Account** (Option A - Automatic):
```bash
node backend/scripts/create-stellar-account.js
# Outputs: Public key, Secret key
```

2. **Create Account** (Option B - Manual):
- Visit: https://laboratory.stellar.org/#account-creator?network=test
- Click "Generate keypair"
- Fund account using Friendbot (button on page)
- Save keys securely

---

## 2. Local Development Setup

### Step 1: Clone Repository

```bash
# Clone the repo
git clone https://github.com/afrilink/afrilink-platform.git
cd afrilink-platform

# Check structure
ls -la
# Should see: backend/, frontend/, database/, config/
```

### Step 2: Backend Setup

```bash
cd backend

# Install dependencies
npm install

# Copy environment template
cp .env.example .env

# Edit .env with your configuration
nano .env
```

**Environment Variables** (`.env`):
```env
# Server Configuration
NODE_ENV=development
PORT=3000
HOST=localhost

# Database
DB_HOST=localhost
DB_PORT=3306
DB_USERNAME=root
DB_PASSWORD=your_password
DB_DATABASE=afrilink_dev

# JWT Authentication
JWT_SECRET=your_random_secret_key_here_min_32_chars
JWT_EXPIRATION=24h

# Stellar Network
STELLAR_NETWORK=testnet  # or 'public' for production
STELLAR_HORIZON_URL=https://horizon-testnet.stellar.org
STELLAR_SECRET=YOUR_STELLAR_SECRET_KEY_FROM_STEP_ABOVE

# Encryption (for wallet private keys)
MASTER_ENCRYPTION_KEY=another_random_key_min_32_chars

# External APIs (Optional)
GOLD_PRICE_API_KEY=optional_for_testing
ECB_API_URL=https://api.exchangerate.host/latest

# Redis (if installed)
REDIS_HOST=localhost
REDIS_PORT=6379
```

### Step 3: Database Setup

```bash
# Create database
mysql -u root -p <<EOF
CREATE DATABASE afrilink_dev CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EOF

# Run migrations
cd backend
npm run migration:run

# Seed initial data (currencies, countries)
npm run seed:run

# Verify
mysql -u root -p -e "USE afrilink_dev; SHOW TABLES;"
# Should show: users, wallets, transactions, currencies, etc.
```

### Step 4: Frontend Setup

```bash
# Open new terminal
cd frontend

# Install dependencies
npm install

# Configure API endpoint
cp .env.example .env

# Edit .env
echo "REACT_APP_API_URL=http://localhost:3000/api" > .env
```

---

## 3. Running the Platform

### Development Mode

**Option A: Separate Terminals** (Recommended for debugging)

```bash
# Terminal 1: Backend
cd backend
npm run start:dev
# Server starts on http://localhost:3000

# Terminal 2: Frontend
cd frontend
npm start
# Opens browser at http://localhost:3001
```

**Option B: Docker Compose** (Easier setup)

```bash
# From project root
docker-compose -f docker-compose.dev.yml up

# Access:
# - Frontend: http://localhost:3001
# - Backend: http://localhost:3000
# - API Docs: http://localhost:3000/api/docs
```

### Verify Installation

```bash
# Test backend health
curl http://localhost:3000/health
# Expected: {"status":"OK","database":"connected","stellar":"connected"}

# Test frontend
curl http://localhost:3001
# Expected: HTML content

# Check API documentation
open http://localhost:3000/api/docs
# Opens Swagger UI with all endpoints
```

---

## 4. Making Your First API Call

### Register a User

```bash
# Using curl
curl -X POST http://localhost:3000/api/users/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "developer@test.com",
    "password": "SecurePass123!",
    "firstName": "Test",
    "lastName": "Developer",
    "phone": "+1234567890"
  }'

# Expected Response:
{
  "userId": 1,
  "email": "developer@test.com",
  "wallet": {
    "walletId": 1,
    "address": "GABC123...",  # Stellar address
    "balance": 0
  },
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Save the token** - you'll need it for authenticated requests!

### Login (Alternative)

```bash
curl -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "developer@test.com",
    "password": "SecurePass123!"
  }'

# Response:
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": { ... }
}
```

### Get User Profile (Authenticated)

```bash
# Replace YOUR_TOKEN with token from above
export TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."

curl -X GET http://localhost:3000/api/users/profile \
  -H "Authorization: Bearer $TOKEN"

# Response:
{
  "userId": 1,
  "email": "developer@test.com",
  "firstName": "Test",
  "wallets": [
    {
      "walletId": 1,
      "currency": "ACT",
      "balance": 0,
      "address": "GABC123..."
    }
  ]
}
```

### Get Exchange Rates

```bash
curl -X GET http://localhost:3000/api/currencies/rates

# Response:
{
  "ACT": {
    "code": "ACT",
    "name": "African Currency Token",
    "rateToUSD": 8.21,
    "basketComposition": {
      "gold": 0.40,
      "usd": 0.30,
      "eur": 0.30
    },
    "updatedAt": "2025-10-22T00:00:00Z"
  },
  "NGN": {
    "code": "NGN",
    "name": "Nigerian Naira",
    "rateToUSD": 0.000606,
    "updatedAt": "2025-10-22T00:00:00Z"
  }
  # ... other currencies
}
```

---

## 5. Testing Transactions

### Step 1: Fund Your Wallet (Testnet)

**Option A: Admin Endpoint** (Development only):
```bash
# Issue yourself 1000 ACT for testing
curl -X POST http://localhost:3000/admin/act/issue \
  -H "Authorization: Bearer $ADMIN_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "recipientAddress": "YOUR_STELLAR_ADDRESS",
    "amount": "1000"
  }'
```

**Option B: Stellar Testnet Friendbot** (Get XLM for fees):
```bash
# Get 10,000 XLM on testnet
curl "https://friendbot.stellar.org?addr=YOUR_STELLAR_ADDRESS"
```

### Step 2: Create Second Test User

```bash
# Register recipient
curl -X POST http://localhost:3000/api/users/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "recipient@test.com",
    "password": "SecurePass123!",
    "firstName": "Recipient",
    "lastName": "User"
  }'

# Save the recipient's wallet address from response
```

### Step 3: Send ACT Transaction

```bash
curl -X POST http://localhost:3000/api/transactions/send \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "recipient": "GXYZ789...",  # Recipient Stellar address
    "amount": 50,
    "currency": "ACT"
  }'

# Response:
{
  "transactionId": 1,
  "status": "completed",
  "stellarTxHash": "abc123def456...",
  "from": "GABC123...",
  "to": "GXYZ789...",
  "amount": 50,
  "createdAt": "2025-10-22T00:15:00Z"
}
```

### Step 4: Verify Transaction

```bash
# Get transaction details
curl -X GET http://localhost:3000/api/transactions/1 \
  -H "Authorization: Bearer $TOKEN"

# Check on Stellar Explorer
open "https://stellar.expert/explorer/testnet/tx/abc123def456..."

# Get updated balance
curl -X GET http://localhost:3000/api/wallets/1/balance \
  -H "Authorization: Bearer $TOKEN"
# Response: { "balance": 950 }  # 1000 - 50 sent
```

### Step 5: Transaction History

```bash
curl -X GET http://localhost:3000/api/transactions/history \
  -H "Authorization: Bearer $TOKEN"

# Response:
{
  "transactions": [
    {
      "id": 1,
      "type": "sent",
      "amount": 50,
      "recipient": "GXYZ789...",
      "status": "completed",
      "stellarHash": "abc123...",
      "createdAt": "2025-10-22T00:15:00Z"
    }
  ],
  "total": 1,
  "page": 1
}
```

---

## 6. Troubleshooting

### Common Issues

#### Issue 1: "Database connection failed"

```bash
# Check MySQL is running
sudo systemctl status mysql
# or
mysql.server status

# Test connection
mysql -u root -p -e "SELECT 1;"

# Verify credentials in .env
cat backend/.env | grep DB_
```

**Fix**: Ensure MySQL is running and credentials match.

---

#### Issue 2: "Stellar network unreachable"

```bash
# Test Horizon endpoint
curl https://horizon-testnet.stellar.org/

# Check if your account exists
curl "https://horizon-testnet.stellar.org/accounts/YOUR_ADDRESS"
```

**Fix**: 
- Ensure `STELLAR_HORIZON_URL` is correct in `.env`
- Verify account is funded (use Friendbot)
- Check internet connection

---

#### Issue 3: "JWT token invalid"

```bash
# Decode token to check expiration
node -e "console.log(JSON.parse(Buffer.from('$TOKEN'.split('.')[1], 'base64')))"

# Get new token
curl -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"developer@test.com","password":"SecurePass123!"}'
```

**Fix**: Token expired - login again to get fresh token.

---

#### Issue 4: "Transaction failed: Insufficient balance"

```bash
# Check wallet balance
curl -X GET http://localhost:3000/api/wallets/1/balance \
  -H "Authorization: Bearer $TOKEN"

# If zero, issue ACT (development)
curl -X POST http://localhost:3000/admin/act/issue \
  -H "Authorization: Bearer $ADMIN_TOKEN" \
  -d '{"recipientAddress":"YOUR_ADDRESS","amount":"1000"}'
```

---

#### Issue 5: Frontend can't connect to backend

```bash
# Check CORS settings in backend
# backend/src/main.ts should have:
app.enableCors({
  origin: 'http://localhost:3001',
  credentials: true
});

# Verify frontend env
cat frontend/.env
# Should be: REACT_APP_API_URL=http://localhost:3000/api

# Test backend directly
curl http://localhost:3000/health
```

---

### Debug Logs

**Backend Logs**:
```bash
# Increase log verbosity
export LOG_LEVEL=debug
npm run start:dev

# Watch logs
tail -f backend/logs/error.log
tail -f backend/logs/combined.log
```

**Database Queries**:
```bash
# Enable query logging in TypeORM
# backend/src/config/typeorm.config.ts
logging: true,  // Shows all SQL queries
```

---

### Getting Help

**Documentation**:
- API Docs: http://localhost:3000/api/docs
- Architecture: `docs/architecture/`
- GitHub Issues: https://github.com/afrilink/afrilink-platform/issues

**Community**:
- Developer Discord: https://discord.gg/afrilink-dev
- Weekly Office Hours: Thursdays 3pm UTC
- Email Support: developers@afrilink.io

---

## Next Steps

Now that you have a working local setup:

1. **Explore API**: Browse Swagger docs at `/api/docs`
2. **Build Integration**: Check `/integration-guides/02_API_Reference.md`
3. **Deploy**: See `/integration-guides/03_Deployment_Guide.md`
4. **Contribute**: Read `/docs/developer/contributing.md`

---

**Happy Coding!** 🚀  
**Maintained by**: AfriLink Developer Relations  
**Last Updated**: October 2025