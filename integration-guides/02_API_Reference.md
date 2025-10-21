# AfriLink API Reference
**Version**: 2.0  
**Base URL**: `https://api.afrilink.io/v1` (Production)  
**Testnet**: `https://testnet.afrilink.io/v1`  
**Date**: October 2025  
**Author**: MiniMax Agent

---

## Table of Contents
1. [Authentication](#authentication)
2. [User Endpoints](#user-endpoints)
3. [Wallet Endpoints](#wallet-endpoints)
4. [Transaction Endpoints](#transaction-endpoints)
5. [Currency Endpoints](#currency-endpoints)
6. [Admin Endpoints](#admin-endpoints)
7. [Error Handling](#error-handling)
8. [Rate Limits](#rate-limits)
9. [Webhooks](#webhooks)

---

## Authentication

### JWT Token-Based Auth

All protected endpoints require a JWT token in the `Authorization` header:

```http
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### Get Token

**Endpoint**: `POST /auth/login`

**Request**:
```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!"
}
```

**Response** (200 OK):
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySWQiOjEsInJvbGUiOiJ1c2VyIiwiaWF0IjoxNjk4MDAwMDAwLCJleHAiOjE2OTgwODY0MDB9.signature",
  "expiresIn": "24h",
  "user": {
    "userId": 1,
    "email": "user@example.com",
    "firstName": "John",
    "lastName": "Doe",
    "role": "user"
  }
}
```

**Error Responses**:
```json
// 401 Unauthorized
{
  "statusCode": 401,
  "message": "Invalid email or password",
  "error": "Unauthorized"
}
```

---

## User Endpoints

### 1. Register User

**Endpoint**: `POST /users/register`  
**Auth**: Not required

**Request**:
```json
{
  "email": "newuser@example.com",
  "password": "SecurePass123!",
  "firstName": "Jane",
  "lastName": "Smith",
  "phone": "+234 801 234 5678",
  "country": "Nigeria"
}
```

**Response** (201 Created):
```json
{
  "userId": 42,
  "email": "newuser@example.com",
  "firstName": "Jane",
  "lastName": "Smith",
  "wallet": {
    "walletId": 42,
    "currency": "ACT",
    "address": "GABC123DEF456GHI789JKL012MNO345PQR678STU901VWX234YZ567",
    "balance": 0
  },
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "kycStatus": "pending"
}
```

**Validation Rules**:
- `email`: Valid email format, unique
- `password`: Min 8 chars, 1 uppercase, 1 number, 1 special char
- `phone`: Valid international format
- `country`: ISO 3166-1 alpha-2 code (e.g., 'NG', 'KE')

---

### 2. Get User Profile

**Endpoint**: `GET /users/profile`  
**Auth**: Required

**Response** (200 OK):
```json
{
  "userId": 42,
  "email": "newuser@example.com",
  "firstName": "Jane",
  "lastName": "Smith",
  "phone": "+234 801 234 5678",
  "country": "Nigeria",
  "kycStatus": "approved",
  "kycTier": 2,
  "dailyLimit": 5000,
  "wallets": [
    {
      "walletId": 42,
      "currency": "ACT",
      "balance": 1250.50,
      "address": "GABC123..."
    },
    {
      "walletId": 43,
      "currency": "NGN",
      "balance": 250000,
      "address": "GDEF456..."
    }
  ],
  "createdAt": "2025-01-15T10:30:00Z",
  "updatedAt": "2025-10-22T00:15:00Z"
}
```

---

### 3. Update Profile

**Endpoint**: `PUT /users/profile`  
**Auth**: Required

**Request**:
```json
{
  "firstName": "Janet",
  "phone": "+234 802 345 6789"
}
```

**Response** (200 OK):
```json
{
  "userId": 42,
  "email": "newuser@example.com",
  "firstName": "Janet",  // Updated
  "phone": "+234 802 345 6789",  // Updated
  "updatedAt": "2025-10-22T00:20:00Z"
}
```

**Note**: Email and password require separate endpoints for security.

---

### 4. Submit KYC Documents

**Endpoint**: `POST /users/kyc/submit`  
**Auth**: Required  
**Content-Type**: `multipart/form-data`

**Request** (Form Data):
```
documentType: "passport"  // or "drivers_license", "national_id"
documentNumber: "A12345678"
documentImage: <file>  // JPEG/PNG, max 5MB
selfieImage: <file>  // For verification
proofOfAddress: <file>  // Optional for Tier 2+
```

**Response** (200 OK):
```json
{
  "kycSubmissionId": 123,
  "status": "pending_review",
  "message": "Documents submitted successfully. Review typically takes 24-48 hours.",
  "submittedAt": "2025-10-22T00:25:00Z"
}
```

---

### 5. Get KYC Status

**Endpoint**: `GET /users/kyc/status`  
**Auth**: Required

**Response** (200 OK):
```json
{
  "kycStatus": "approved",  // pending, approved, rejected
  "kycTier": 2,
  "dailyLimit": 5000,
  "monthlyLimit": 50000,
  "reviewedAt": "2025-01-17T14:30:00Z",
  "reviewNote": "All documents verified successfully."
}
```

---

## Wallet Endpoints

### 1. Get Wallet Balance

**Endpoint**: `GET /wallets/{walletId}/balance`  
**Auth**: Required

**Response** (200 OK):
```json
{
  "walletId": 42,
  "currency": "ACT",
  "balance": 1250.50,
  "balanceUSD": 10270.61,  // Converted to USD
  "address": "GABC123DEF456GHI789JKL012MNO345PQR678STU901VWX234YZ567",
  "lastUpdated": "2025-10-22T00:15:00Z"
}
```

---

### 2. Get All User Wallets

**Endpoint**: `GET /wallets`  
**Auth**: Required

**Response** (200 OK):
```json
{
  "wallets": [
    {
      "walletId": 42,
      "currency": "ACT",
      "balance": 1250.50,
      "balanceUSD": 10270.61,
      "address": "GABC123..."
    },
    {
      "walletId": 43,
      "currency": "NGN",
      "balance": 250000,
      "balanceUSD": 151.50,
      "address": "GDEF456..."
    }
  ],
  "totalBalanceUSD": 10422.11
}
```

---

### 3. Generate QR Code

**Endpoint**: `GET /wallets/{walletId}/qr`  
**Auth**: Required

**Query Params** (optional):
- `size`: QR code size in pixels (default: 300)
- `amount`: Pre-fill amount for payment request

**Example**: `/wallets/42/qr?size=400&amount=100`

**Response** (200 OK):
```json
{
  "walletId": 42,
  "address": "GABC123...",
  "qrCodeDataURL": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAA...",
  "paymentURI": "web+stellar:pay?destination=GABC123...&amount=100&asset_code=ACT"
}
```

---

### 4. Create Additional Wallet

**Endpoint**: `POST /wallets/create`  
**Auth**: Required

**Request**:
```json
{
  "currency": "KES"  // Kenyan Shilling
}
```

**Response** (201 Created):
```json
{
  "walletId": 44,
  "currency": "KES",
  "balance": 0,
  "address": "GXYZ789...",
  "createdAt": "2025-10-22T00:30:00Z"
}
```

---

## Transaction Endpoints

### 1. Send ACT

**Endpoint**: `POST /transactions/send`  
**Auth**: Required

**Request**:
```json
{
  "recipient": "GXYZ789ABC012DEF345GHI678JKL901MNO234PQR567STU890VWX123",
  "amount": 50.25,
  "currency": "ACT",
  "memo": "Payment for services",  // Optional
  "memoType": "text"  // text, id, hash (optional)
}
```

**Response** (200 OK):
```json
{
  "transactionId": 1001,
  "status": "completed",
  "from": "GABC123...",
  "to": "GXYZ789...",
  "amount": 50.25,
  "currency": "ACT",
  "stellarTxHash": "abc123def456ghi789jkl012mno345pqr678stu901vwx234yz567",
  "fee": 0.00002,
  "memo": "Payment for services",
  "createdAt": "2025-10-22T00:35:00Z",
  "confirmedAt": "2025-10-22T00:35:04Z",
  "stellarExplorerUrl": "https://stellar.expert/explorer/public/tx/abc123..."
}
```

**Error Responses**:
```json
// 400 Bad Request - Insufficient balance
{
  "statusCode": 400,
  "message": "Insufficient ACT balance. Available: 25.00, Required: 50.25",
  "error": "BadRequest"
}

// 404 Not Found - Invalid recipient
{
  "statusCode": 404,
  "message": "Recipient address not found or invalid",
  "error": "NotFound"
}
```

---

### 2. Get Transaction Details

**Endpoint**: `GET /transactions/{transactionId}`  
**Auth**: Required

**Response** (200 OK):
```json
{
  "transactionId": 1001,
  "status": "completed",
  "type": "sent",  // sent, received
  "from": {
    "address": "GABC123...",
    "email": "user@example.com"  // If AfriLink user
  },
  "to": {
    "address": "GXYZ789...",
    "email": "recipient@example.com"
  },
  "amount": 50.25,
  "currency": "ACT",
  "amountUSD": 412.55,
  "stellarTxHash": "abc123...",
  "fee": 0.00002,
  "memo": "Payment for services",
  "createdAt": "2025-10-22T00:35:00Z",
  "confirmedAt": "2025-10-22T00:35:04Z",
  "confirmations": 1000  // Stellar ledgers
}
```

---

### 3. Get Transaction History

**Endpoint**: `GET /transactions/history`  
**Auth**: Required

**Query Params** (optional):
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 20, max: 100)
- `status`: Filter by status (completed, pending, failed)
- `type`: Filter by type (sent, received)
- `startDate`: Filter from date (ISO 8601)
- `endDate`: Filter to date (ISO 8601)

**Example**: `/transactions/history?page=1&limit=10&status=completed`

**Response** (200 OK):
```json
{
  "transactions": [
    {
      "transactionId": 1001,
      "type": "sent",
      "amount": 50.25,
      "currency": "ACT",
      "recipient": "GXYZ789...",
      "status": "completed",
      "stellarHash": "abc123...",
      "createdAt": "2025-10-22T00:35:00Z"
    },
    {
      "transactionId": 1000,
      "type": "received",
      "amount": 100.00,
      "currency": "ACT",
      "sender": "GDEF456...",
      "status": "completed",
      "stellarHash": "def789...",
      "createdAt": "2025-10-21T14:20:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 10,
    "total": 45,
    "totalPages": 5
  }
}
```

---

### 4. Retry Failed Transaction

**Endpoint**: `POST /transactions/{transactionId}/retry`  
**Auth**: Required

**Response** (200 OK):
```json
{
  "transactionId": 1002,
  "originalTransactionId": 999,
  "status": "completed",
  "stellarTxHash": "new_hash_abc...",
  "retriedAt": "2025-10-22T01:00:00Z"
}
```

---

## Currency Endpoints

### 1. Get All Currencies

**Endpoint**: `GET /currencies`  
**Auth**: Not required

**Response** (200 OK):
```json
{
  "currencies": [
    {
      "currencyId": 1,
      "code": "ACT",
      "name": "African Currency Token",
      "symbol": "₳",
      "type": "crypto",
      "decimals": 7,
      "isActive": true
    },
    {
      "currencyId": 2,
      "code": "NGN",
      "name": "Nigerian Naira",
      "symbol": "₦",
      "type": "fiat",
      "decimals": 2,
      "country": "Nigeria",
      "isActive": true
    }
    // ... more currencies
  ]
}
```

---

### 2. Get Exchange Rates

**Endpoint**: `GET /currencies/rates`  
**Auth**: Not required

**Query Params** (optional):
- `from`: Base currency code (default: ACT)
- `to`: Target currency codes (comma-separated)

**Example**: `/currencies/rates?from=ACT&to=NGN,KES,USD`

**Response** (200 OK):
```json
{
  "baseCurrency": "ACT",
  "rates": {
    "NGN": {
      "rate": 13540.85,  // 1 ACT = 13,540.85 NGN
      "inverseRate": 0.0000738,
      "updatedAt": "2025-10-22T00:00:00Z"
    },
    "KES": {
      "rate": 1063.37,
      "inverseRate": 0.00094,
      "updatedAt": "2025-10-22T00:00:00Z"
    },
    "USD": {
      "rate": 8.21,
      "inverseRate": 0.1218,
      "updatedAt": "2025-10-22T00:00:00Z"
    }
  },
  "timestamp": "2025-10-22T00:00:00Z"
}
```

---

### 3. Convert Currency

**Endpoint**: `POST /currencies/convert`  
**Auth**: Not required

**Request**:
```json
{
  "amount": 1000,
  "from": "NGN",
  "to": "ACT"
}
```

**Response** (200 OK):
```json
{
  "amount": 1000,
  "fromCurrency": "NGN",
  "toCurrency": "ACT",
  "convertedAmount": 0.0738,
  "exchangeRate": 0.0000738,
  "timestamp": "2025-10-22T01:10:00Z",
  "disclaimer": "Rates are indicative and may vary at execution time."
}
```

---

### 4. Get ACT Basket Composition

**Endpoint**: `GET /currencies/ACT/basket`  
**Auth**: Not required

**Response** (200 OK):
```json
{
  "currency": "ACT",
  "basketComposition": {
    "gold": {
      "weight": 0.40,
      "currentPrice": 2050.00,  // USD per oz
      "contribution": 820.00
    },
    "usd": {
      "weight": 0.30,
      "currentPrice": 1.00,
      "contribution": 0.30
    },
    "eur": {
      "weight": 0.30,
      "currentPrice": 0.92,  // EUR/USD
      "contribution": 0.276
    }
  },
  "totalBasketValue": 820.576,  // USD
  "actValue": 8.21,  // 1 ACT = $8.21
  "basketMultiplier": 0.1,
  "lastRebalanced": "2025-10-01T00:00:00Z",
  "nextRebalanceDate": "2025-11-01T00:00:00Z",
  "updatedAt": "2025-10-22T00:00:00Z"
}
```

---

## Admin Endpoints

**Note**: All admin endpoints require `role: 'admin'` in JWT token.

### 1. Issue ACT Tokens

**Endpoint**: `POST /admin/act/issue`  
**Auth**: Required (Admin)

**Request**:
```json
{
  "recipientAddress": "GABC123...",
  "amount": "1000.50",
  "reason": "Initial funding for merchant partnership"
}
```

**Response** (200 OK):
```json
{
  "issuanceId": 501,
  "recipientAddress": "GABC123...",
  "amount": 1000.50,
  "stellarTxHash": "issue_abc123...",
  "issuedBy": "admin@afrilink.io",
  "reason": "Initial funding for merchant partnership",
  "issuedAt": "2025-10-22T01:20:00Z"
}
```

---

### 2. Freeze/Unfreeze Wallet

**Endpoint**: `PUT /admin/wallets/{walletId}/freeze`  
**Auth**: Required (Admin)

**Request**:
```json
{
  "action": "freeze",  // or "unfreeze"
  "reason": "Suspicious activity detected"
}
```

**Response** (200 OK):
```json
{
  "walletId": 42,
  "address": "GABC123...",
  "status": "frozen",
  "frozenAt": "2025-10-22T01:25:00Z",
  "frozenBy": "admin@afrilink.io",
  "reason": "Suspicious activity detected"
}
```

---

### 3. Get System Health

**Endpoint**: `GET /admin/system/health`  
**Auth**: Required (Admin)

**Response** (200 OK):
```json
{
  "status": "healthy",
  "uptime": 8640000,  // seconds
  "services": {
    "database": {
      "status": "connected",
      "latency": 15,  // ms
      "connections": {
        "active": 12,
        "idle": 8,
        "max": 100
      }
    },
    "stellar": {
      "status": "connected",
      "network": "public",
      "latency": 250,
      "lastLedger": 45678901
    },
    "redis": {
      "status": "connected",
      "memory": {
        "used": "250MB",
        "max": "2GB"
      }
    }
  },
  "metrics": {
    "totalUsers": 125000,
    "activeUsers24h": 8500,
    "transactionsToday": 3450,
    "totalVolume24h": 125000.50  // ACT
  },
  "timestamp": "2025-10-22T01:30:00Z"
}
```

---

### 4. Get All Users

**Endpoint**: `GET /admin/users`  
**Auth**: Required (Admin)

**Query Params**:
- `page`: Page number
- `limit`: Items per page
- `kycStatus`: Filter by KYC status
- `search`: Search by email/name

**Response** (200 OK):
```json
{
  "users": [
    {
      "userId": 42,
      "email": "user@example.com",
      "firstName": "John",
      "lastName": "Doe",
      "kycStatus": "approved",
      "totalBalance": 1250.50,
      "transactionCount": 45,
      "createdAt": "2025-01-15T10:30:00Z",
      "lastActive": "2025-10-22T00:30:00Z"
    }
    // ... more users
  ],
  "pagination": {
    "page": 1,
    "limit": 50,
    "total": 125000,
    "totalPages": 2500
  }
}
```

---

## Error Handling

### Standard Error Response

All errors follow this format:

```json
{
  "statusCode": 400,
  "message": "Validation failed",
  "error": "BadRequest",
  "details": [
    {
      "field": "amount",
      "message": "Amount must be greater than 0"
    }
  ],
  "timestamp": "2025-10-22T01:35:00Z",
  "path": "/api/transactions/send"
}
```

### HTTP Status Codes

| Code | Meaning | Example |
|------|---------|----------|
| `200` | OK | Successful GET/PUT |
| `201` | Created | Successful POST |
| `400` | Bad Request | Invalid input |
| `401` | Unauthorized | Invalid/missing token |
| `403` | Forbidden | Insufficient permissions |
| `404` | Not Found | Resource doesn't exist |
| `429` | Too Many Requests | Rate limit exceeded |
| `500` | Internal Server Error | Server malfunction |
| `503` | Service Unavailable | Stellar/DB connection issue |

---

## Rate Limits

### Default Limits

| Endpoint Type | Requests | Window | Authenticated |
|--------------|----------|--------|---------------|
| Public | 100 | 1 minute | No |
| Authenticated | 1000 | 1 minute | Yes |
| Admin | 5000 | 1 minute | Yes (Admin) |
| Transactions | 50 | 1 minute | Yes |

### Rate Limit Headers

Every response includes:

```http
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 995
X-RateLimit-Reset: 1698000060  # Unix timestamp
```

### Rate Limit Exceeded Response

```json
{
  "statusCode": 429,
  "message": "Too many requests. Please try again in 45 seconds.",
  "error": "TooManyRequests",
  "retryAfter": 45  // seconds
}
```

---

## Webhooks

### Subscribe to Events

**Endpoint**: `POST /webhooks/subscribe`  
**Auth**: Required

**Request**:
```json
{
  "url": "https://your-server.com/webhook",
  "events": [
    "transaction.completed",
    "transaction.failed",
    "kyc.approved",
    "wallet.created"
  ],
  "secret": "your_webhook_secret"  // For signature verification
}
```

### Webhook Event Payload

**Example** (`transaction.completed`):
```json
{
  "event": "transaction.completed",
  "timestamp": "2025-10-22T01:40:00Z",
  "data": {
    "transactionId": 1001,
    "from": "GABC123...",
    "to": "GXYZ789...",
    "amount": 50.25,
    "currency": "ACT",
    "stellarHash": "abc123..."
  },
  "signature": "sha256=abc123..."  // HMAC signature
}
```

### Verify Webhook Signature

```javascript
const crypto = require('crypto');

function verifyWebhook(payload, signature, secret) {
  const hmac = crypto.createHmac('sha256', secret);
  const digest = 'sha256=' + hmac.update(JSON.stringify(payload)).digest('hex');
  return crypto.timingSafeEqual(
    Buffer.from(signature),
    Buffer.from(digest)
  );
}
```

---

## Code Examples

### JavaScript/Node.js

```javascript
const axios = require('axios');

const API_BASE = 'https://api.afrilink.io/v1';
const TOKEN = 'your_jwt_token';

// Send ACT
async function sendACT(recipient, amount) {
  try {
    const response = await axios.post(
      `${API_BASE}/transactions/send`,
      {
        recipient,
        amount,
        currency: 'ACT'
      },
      {
        headers: {
          'Authorization': `Bearer ${TOKEN}`,
          'Content-Type': 'application/json'
        }
      }
    );
    console.log('Transaction:', response.data);
    return response.data;
  } catch (error) {
    console.error('Error:', error.response.data);
  }
}

sendACT('GXYZ789...', 50.25);
```

### Python

```python
import requests

API_BASE = 'https://api.afrilink.io/v1'
TOKEN = 'your_jwt_token'

def send_act(recipient, amount):
    headers = {
        'Authorization': f'Bearer {TOKEN}',
        'Content-Type': 'application/json'
    }
    payload = {
        'recipient': recipient,
        'amount': amount,
        'currency': 'ACT'
    }
    response = requests.post(
        f'{API_BASE}/transactions/send',
        headers=headers,
        json=payload
    )
    if response.status_code == 200:
        print('Transaction:', response.json())
        return response.json()
    else:
        print('Error:', response.json())

send_act('GXYZ789...', 50.25)
```

---

**Interactive API Explorer**: https://api.afrilink.io/docs  
**Support**: developers@afrilink.io  
**Last Updated**: October 2025