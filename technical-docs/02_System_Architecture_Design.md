# AfriLink Platform - System Architecture Design
**Document Type**: Technical Architecture  
**Version**: 2.0  
**Date**: October 2025  
**Author**: MiniMax Agent

---

## Table of Contents
1. [Architecture Overview](#1-architecture-overview)
2. [Technology Stack](#2-technology-stack)
3. [System Components](#3-system-components)
4. [Data Flow Diagrams](#4-data-flow-diagrams)
5. [Security Architecture](#5-security-architecture)
6. [Scalability Design](#6-scalability-design)
7. [Deployment Architecture](#7-deployment-architecture)

---

## 1. Architecture Overview

### 1.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER LAYER                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ Web App      │  │ Mobile App   │  │ USSD Gateway │         │
│  │ (React)      │  │ (React Native│  │ (Feature     │         │
│  │              │  │  - Future)   │  │  Phones)     │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                       API GATEWAY                               │
│  ┌──────────────────────────────────────────────────────┐      │
│  │ NGINX Reverse Proxy                                  │      │
│  │ - Load Balancing                                     │      │
│  │ - SSL Termination                                    │      │
│  │ - Rate Limiting                                      │      │
│  └──────────────────────────────────────────────────────┘      │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                     BACKEND LAYER (NestJS)                      │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐          │
│  │  User    │ │  Wallet  │ │Transaction│ │ Currency │          │
│  │  Module  │ │  Module  │ │  Module   │ │  Module  │          │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘          │
│                                                                 │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐          │
│  │   Auth   │ │   Admin  │ │   News   │ │ Economic │          │
│  │  Module  │ │  Module  │ │  Module  │ │ Indicator│          │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘          │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                    INTEGRATION LAYER                            │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   Stellar    │  │     KYC      │  │  External    │         │
│  │   Service    │  │   Service    │  │  Rate APIs   │         │
│  │              │  │  (Jumio)     │  │              │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                     DATA LAYER                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │    MySQL     │  │    Redis     │  │   Stellar    │         │
│  │  (Primary DB)│  │   (Cache)    │  │  Blockchain  │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
```

### 1.2 Design Principles

**1. Separation of Concerns**:
- Frontend (presentation) completely decoupled from backend (business logic)
- Each backend module handles a single domain (user, wallet, transaction)

**2. Scalability First**:
- Stateless backend services (horizontal scaling)
- Database read replicas for high-traffic queries
- Redis caching for frequently accessed data

**3. Security by Default**:
- All API endpoints require JWT authentication
- Role-based access control (RBAC) on sensitive operations
- Encrypted storage for private keys

**4. Blockchain as Source of Truth**:
- Local database mirrors blockchain state
- Periodic reconciliation to ensure consistency
- Stellar transaction hashes stored for audit trail

---

## 2. Technology Stack

### 2.1 Frontend Stack

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|----------|
| **Framework** | React | 18.x | UI rendering |
| **Language** | JavaScript (ES6+) | - | Application logic |
| **Routing** | React Router | 6.x | Navigation |
| **State Management** | Context API | - | Global state |
| **HTTP Client** | Axios | 1.x | API communication |
| **Charts** | Chart.js | 4.x | Data visualization |
| **Styling** | CSS Modules | - | Component styles |
| **Build Tool** | Create React App | 5.x | Development/build |

### 2.2 Backend Stack

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|----------|
| **Framework** | NestJS | 10.x | API development |
| **Language** | TypeScript | 5.x | Type-safe code |
| **ORM** | TypeORM | 0.3.x | Database abstraction |
| **Validation** | class-validator | 0.14.x | Input validation |
| **Authentication** | JWT (Passport) | 10.x | User auth |
| **Blockchain** | Stellar SDK | 11.x | Blockchain ops |
| **Testing** | Jest | 29.x | Unit/integration tests |
| **Documentation** | Swagger | 7.x | API docs |

### 2.3 Infrastructure Stack

| Component | Technology | Purpose |
|-----------|-----------|----------|
| **Database** | MySQL 8.0 | Primary data store |
| **Cache** | Redis 7.x | Session/rate caching |
| **Web Server** | NGINX 1.24 | Reverse proxy |
| **Process Manager** | PM2 | Node.js management |
| **Containerization** | Docker | Environment isolation |
| **Orchestration** | Docker Compose | Local development |
| **Monitoring** | Prometheus + Grafana | System metrics |
| **Logging** | Winston + ELK Stack | Centralized logs |

### 2.4 Blockchain Stack

| Component | Technology | Purpose |
|-----------|-----------|----------|
| **Network** | Stellar (Mainnet) | Production blockchain |
| **Test Network** | Stellar Testnet | Development/testing |
| **Node API** | Horizon Server | Blockchain queries |
| **SDK** | Stellar SDK (JS) | Transaction building |
| **Explorer** | Stellar.Expert | Transaction verification |

---

## 3. System Components

### 3.1 Backend Modules (NestJS)

#### **User Module**
**Responsibilities**:
- User registration and profile management
- KYC verification workflow
- Role assignment (user, admin, merchant)

**Key Files**:
```
backend/src/modules/user/
├── user.module.ts           # Module definition
├── user.controller.ts       # HTTP endpoints
├── user.service.ts          # Business logic
├── user.repository.ts       # Database queries
├── user.entity.ts           # TypeORM entity
└── dto/
    ├── create-user.dto.ts   # Registration payload
    └── user-response.dto.ts # API response
```

**API Endpoints**:
```typescript
POST   /api/users/register      # Create account
GET    /api/users/profile       # Get user profile
PUT    /api/users/profile       # Update profile
POST   /api/users/kyc/submit    # Submit KYC docs
GET    /api/users/kyc/status    # Check KYC status
```

#### **Wallet Module**
**Responsibilities**:
- Create Stellar wallets for users
- Manage wallet balances (ACT + other currencies)
- Generate QR codes for receiving payments

**Key Files**:
```
backend/src/modules/wallet/
├── wallet.module.ts
├── wallet.controller.ts
├── wallet.service.ts
├── wallet.entity.ts
└── dto/
    ├── create-wallet.dto.ts
    └── wallet-balance.dto.ts
```

**API Endpoints**:
```typescript
POST   /api/wallets/create          # Create wallet
GET    /api/wallets/{userId}        # Get user wallets
GET    /api/wallets/{id}/balance    # Get balance
GET    /api/wallets/{id}/qr         # Generate QR code
```

#### **Transaction Module**
**Responsibilities**:
- Process ACT transfers between users
- Submit transactions to Stellar blockchain
- Track transaction status and history

**Key Files**:
```
backend/src/modules/transaction/
├── transaction.module.ts
├── transaction.controller.ts
├── transaction.service.ts
├── transaction.entity.ts
└── dto/
    ├── create-transaction.dto.ts
    └── transaction-history.dto.ts
```

**API Endpoints**:
```typescript
POST   /api/transactions/send        # Send ACT
GET    /api/transactions/{id}        # Get transaction
GET    /api/transactions/history     # User history
POST   /api/transactions/{id}/retry  # Retry failed TX
```

#### **Currency Module**
**Responsibilities**:
- Manage supported currencies (ACT, NGN, KES, ZAR, etc.)
- Update exchange rates
- Currency conversion calculations

**Key Files**:
```
backend/src/modules/currency/
├── currency.module.ts
├── currency.controller.ts
├── currency.service.ts
├── currency.entity.ts
└── dto/
    ├── currency-response.dto.ts
    └── exchange-rate.dto.ts
```

**API Endpoints**:
```typescript
GET    /api/currencies              # List currencies
GET    /api/currencies/{code}       # Get currency details
POST   /api/currencies/convert      # Convert amount
```

#### **Admin Module**
**Responsibilities**:
- Platform administration
- ACT issuance and treasury management
- User/transaction oversight

**API Endpoints** (Protected by admin guard):
```typescript
POST   /admin/act/issue             # Issue ACT tokens
PUT    /admin/wallets/{id}/freeze   # Freeze wallet
GET    /admin/users                 # List all users
GET    /admin/system/health         # System health
POST   /admin/rates/update          # Manual rate update
```

### 3.2 Frontend Components (React)

#### **Component Structure**
```
frontend/src/
├── screens/              # Full-page views
│   ├── Home/            # Landing page
│   ├── Wallet/          # Wallet dashboard
│   ├── Transactions/    # Transaction history
│   ├── Currency/        # Currency rates
│   └── Admin/           # Admin dashboard
├── components/          # Reusable UI
│   ├── Layout/          # Header, Footer, Nav
│   ├── Wallet/          # WalletCard, Balance
│   ├── Transaction/     # TransactionList, Form
│   ├── Currency/        # Converter, Chart
│   └── UI/              # Button, Input, Modal
├── contexts/            # React Context
│   ├── AuthContext.js   # User authentication
│   ├── WalletContext.js # Wallet state
│   └── CurrencyContext.js # Currency data
└── services/            # API calls
    ├── api.js           # Axios instance
    ├── authService.js   # Auth API
    ├── walletService.js # Wallet API
    └── transactionService.js # TX API
```

#### **Key Screens**

**1. Wallet Dashboard** (`/wallet`):
```javascript
// Displays:
- ACT balance
- Stellar address (with QR code)
- Recent transactions
- Send/Receive buttons

// Components:
<WalletCard />
<TransactionList limit={5} />
<SendACTForm />
```

**2. Currency Converter** (`/converter`):
```javascript
// Features:
- Select from/to currency
- Real-time rate display
- Amount input with conversion
- Historical rate chart

// Components:
<CurrencyConverter />
<CurrencyChart />
```

**3. Admin Dashboard** (`/admin`):
```javascript
// Tabs:
- User Management
- Transaction Oversight
- ACT Issuance
- System Health

// Components:
<ManageUsers />
<ManageTransactions />
<IssueACT />
<SystemHealth />
```

---

## 4. Data Flow Diagrams

### 4.1 User Registration Flow

```
┌──────────┐
│  User    │
└────┬─────┘
     │ 1. POST /api/users/register
     │    { email, password, phone }
     ↓
┌──────────────────┐
│ User Controller  │
└────┬─────────────┘
     │ 2. Validate input
     ↓
┌──────────────────┐
│  User Service    │
└────┬─────────────┘
     │ 3. Hash password
     │ 4. Create user record
     ↓
┌──────────────────┐
│  MySQL Database  │
└────┬─────────────┘
     │ 5. User created
     ↓
┌──────────────────┐
│ Wallet Service   │
└────┬─────────────┘
     │ 6. Generate Stellar keypair
     │ 7. Create wallet record
     ↓
┌──────────────────┐
│ Stellar Network  │
└────┬─────────────┘
     │ 8. Account created
     ↓
┌──────────────────┐
│  Response to     │
│  User (200 OK)   │
│  { wallet_id,    │
│    address }     │
└──────────────────┘
```

### 4.2 ACT Transaction Flow

```
┌──────────┐                    ┌──────────┐
│ Sender   │                    │ Receiver │
└────┬─────┘                    └────┬─────┘
     │                                │
     │ 1. POST /api/transactions/send │
     │    { to: receiver_address,     │
     │      amount: 100 }             │
     ↓                                │
┌──────────────────┐                  │
│ TX Controller    │                  │
└────┬─────────────┘                  │
     │ 2. Validate                    │
     ↓                                │
┌──────────────────┐                  │
│  TX Service      │                  │
└────┬─────────────┘                  │
     │ 3. Check balance ≥ 100         │
     ↓                                │
┌──────────────────┐                  │
│ Wallet Service   │                  │
└────┬─────────────┘                  │
     │ 4. Balance: 500 ACT ✓          │
     ↓                                │
┌──────────────────┐                  │
│ Stellar Service  │                  │
└────┬─────────────┘                  │
     │ 5. Build TX:                   │
     │    PAYMENT(100 ACT)            │
     │ 6. Sign with sender key        │
     ↓                                │
┌──────────────────┐                  │
│ Stellar Network  │                  │
└────┬─────────────┘                  │
     │ 7. Submit TX                   │
     │ 8. Ledger update (3-5 sec)     │
     │    Sender: -100 ACT            │
     │    Receiver: +100 ACT ─────────┤
     ↓                                ↓
┌──────────────────┐          ┌──────────────────┐
│ MySQL Database   │          │ Webhook/Notify   │
└────┬─────────────┘          └──────────────────┘
     │ 9. Log transaction
     │    { stellar_hash, status }
     ↓
┌──────────────────┐
│ Response (200)   │
│ { tx_id,         │
│   stellar_hash } │
└──────────────────┘
```

### 4.3 Exchange Rate Update Flow

```
┌──────────────────┐
│  Cron Job        │
│  (Every 60 min)  │
└────┬─────────────┘
     │ 1. Trigger
     ↓
┌──────────────────┐
│ Exchange Rate    │
│    Service       │
└────┬─────────────┘
     │ 2. Fetch external data
     ├─────────────────────────┐
     ↓                         ↓
┌──────────────┐      ┌──────────────┐
│ GoldPrice.org│      │  ECB API     │
│ API          │      │  (EUR/USD)   │
└────┬─────────┘      └────┬─────────┘
     │ Gold: $2,050/oz      │ EUR: 0.92
     ↓                      ↓
┌────────────────────────────────┐
│ Calculate ACT Rate:            │
│ (2050*0.4 + 1*0.3 + 0.92*0.3)  │
│ * 0.1 = $8.21                  │
└────┬───────────────────────────┘
     │ 3. Save to DB
     ↓
┌──────────────────┐
│  MySQL           │
│  exchange_rates  │
└────┬─────────────┘
     │ 4. Invalidate cache
     ↓
┌──────────────────┐
│  Redis Cache     │
│  (Clear rates)   │
└────┬─────────────┘
     │ 5. Broadcast update
     ↓
┌──────────────────┐
│  WebSocket       │
│  (Frontend)      │
└──────────────────┘
```

---

## 5. Security Architecture

### 5.1 Authentication Flow

**JWT-Based Auth**:
```
1. User Login:
   POST /api/auth/login { email, password }
   ↓
2. Backend validates credentials
   ↓
3. Generate JWT:
   {
     userId: 123,
     role: 'user',
     exp: timestamp + 24h
   }
   ↓
4. Return token to client
   ↓
5. Client stores in localStorage
   ↓
6. Subsequent requests:
   Headers: { Authorization: 'Bearer <token>' }
```

**Token Validation Middleware**:
```typescript
// Every protected endpoint
@UseGuards(AuthGuard)
export class WalletController {
  // JWT verified before method execution
}
```

### 5.2 Private Key Management

**Encryption at Rest**:
```typescript
// When creating wallet
const { address, secret } = Keypair.random();

// Encrypt secret before storing
const encrypted = CryptoUtil.encrypt(
  secret,
  process.env.MASTER_ENCRYPTION_KEY
);

// Save to database
await walletRepo.save({
  address,
  encryptedSecret: encrypted  // Never plain text!
});
```

**Decryption for Signing**:
```typescript
// Only decrypt when needed
const wallet = await walletRepo.findOne(walletId);
const secret = CryptoUtil.decrypt(
  wallet.encryptedSecret,
  process.env.MASTER_ENCRYPTION_KEY
);

const keypair = Keypair.fromSecret(secret);
transaction.sign(keypair);

// Immediately discard secret from memory
delete secret;
```

### 5.3 API Security Measures

**Rate Limiting** (NGINX):
```nginx
limit_req_zone $binary_remote_addr zone=api:10m rate=100r/m;

location /api/ {
    limit_req zone=api burst=20;
}
```

**Input Validation** (NestJS):
```typescript
export class CreateTransactionDto {
  @IsNotEmpty()
  @IsString()
  recipient: string;

  @IsNumber()
  @Min(0.0000001)
  @Max(1000000)
  amount: number;
}
```

**SQL Injection Prevention** (TypeORM):
```typescript
// Parameterized queries automatically
await userRepo.findOne({
  where: { email: userInput }  // Safe from injection
});
```

### 5.4 Compliance & Auditing

**Transaction Monitoring**:
```typescript
if (transaction.amount > 10000_USD) {
  // Flag for AML review
  await amlService.flagTransaction({
    txId: transaction.id,
    reason: 'High value transaction',
    status: 'pending_review'
  });
  
  // Notify compliance team
  await notificationService.alert(
    'compliance@afrilink.io',
    'High-value TX requires review'
  );
}
```

**Audit Trail**:
```typescript
// Every admin action logged
AuditLogger.log({
  action: 'issue_act',
  adminId: currentUser.id,
  target: recipientAddress,
  amount: issueAmount,
  timestamp: new Date(),
  ipAddress: request.ip
});
```

---

## 6. Scalability Design

### 6.1 Horizontal Scaling

**Backend Instances**:
```yaml
# docker-compose.prod.yml
services:
  backend:
    image: afrilink/backend:latest
    deploy:
      replicas: 5  # Run 5 instances
    environment:
      - NODE_ENV=production
```

**Load Balancer (NGINX)**:
```nginx
upstream backend {
    least_conn;  # Route to least busy server
    server backend-1:3000;
    server backend-2:3000;
    server backend-3:3000;
    server backend-4:3000;
    server backend-5:3000;
}
```

### 6.2 Database Optimization

**Read Replicas**:
```
Master DB (Write):
  └─> Replica 1 (Read)
  └─> Replica 2 (Read)
  └─> Replica 3 (Read)
```

**Indexing Strategy**:
```sql
-- Optimize frequent queries
CREATE INDEX idx_user_email ON users(email);
CREATE INDEX idx_wallet_user ON wallets(user_id);
CREATE INDEX idx_tx_from ON transactions(from_wallet_id);
CREATE INDEX idx_tx_date ON transactions(created_at DESC);
```

**Query Optimization Example**:
```typescript
// Before: N+1 query problem
const users = await userRepo.find();
for (const user of users) {
  user.wallets = await walletRepo.find({ userId: user.id });
}

// After: Single query with JOIN
const users = await userRepo.find({
  relations: ['wallets']  // Eager loading
});
```

### 6.3 Caching Strategy

**Redis Cache Layers**:
```typescript
// Layer 1: Exchange rates (60 min TTL)
await redis.set(
  'rates:ACT:USD',
  JSON.stringify({ rate: 8.21 }),
  'EX', 3600  // Expire in 1 hour
);

// Layer 2: User sessions (24 hour TTL)
await redis.set(
  `session:${userId}`,
  JSON.stringify(userData),
  'EX', 86400
);

// Layer 3: Hot data (wallet balances)
await redis.set(
  `balance:${walletId}`,
  balance.toString(),
  'EX', 300  // 5 min cache
);
```

**Cache Invalidation**:
```typescript
// After transaction
await transactionService.send(...);

// Invalidate affected balances
await redis.del(`balance:${senderWallet}`);
await redis.del(`balance:${receiverWallet}`);
```

---

## 7. Deployment Architecture

### 7.1 Production Environment

```
┌─────────────────────────────────────────────┐
│           CLOUDFLARE CDN                    │
│  (DDoS protection, SSL, Global cache)       │
└─────────────────┬───────────────────────────┘
                  │
┌─────────────────▼───────────────────────────┐
│         AWS Application Load Balancer       │
│         (Multi-AZ, Health checks)           │
└─────────────────┬───────────────────────────┘
                  │
      ┌───────────┴───────────┐
      │                       │
┌─────▼─────┐           ┌─────▼─────┐
│  EC2      │           │  EC2      │
│  Instance │           │  Instance │
│  (Backend)│           │  (Backend)│
└─────┬─────┘           └─────┬─────┘
      │                       │
      └───────────┬───────────┘
                  │
      ┌───────────┴───────────┐
      │                       │
┌─────▼─────┐           ┌─────▼─────┐
│  RDS      │           │ ElastiCache│
│  (MySQL)  │           │  (Redis)  │
│  Multi-AZ │           │           │
└───────────┘           └───────────┘
```

### 7.2 Monitoring & Logging

**Metrics Collection (Prometheus)**:
```yaml
# Metrics tracked:
- API request rate (per endpoint)
- Response times (p50, p95, p99)
- Database query performance
- Stellar transaction success rate
- Active user sessions
- Error rates by type
```

**Alerting Rules**:
```yaml
alerts:
  - name: HighErrorRate
    condition: error_rate > 5%
    action: notify_ops_team
    
  - name: StellarNodeDown
    condition: stellar_health == false
    action: failover_to_backup
    
  - name: DatabaseLatency
    condition: db_query_time > 1s
    action: scale_read_replicas
```

---

## Conclusion

The AfriLink architecture is designed for:
- **Reliability**: Multi-AZ deployment, automatic failover
- **Security**: End-to-end encryption, audit logging
- **Scalability**: Horizontal scaling, caching, read replicas
- **Performance**: <100ms API response, 3-5s blockchain finality

**Next Steps**:
1. Review deployment guides
2. Set up local development environment
3. Explore API documentation (Swagger UI)

---

**Maintained by**: AfriLink DevOps Team  
**Last Updated**: October 2025  
**Version**: 2.0