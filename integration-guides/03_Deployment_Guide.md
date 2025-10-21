# AfriLink Platform: Deployment & Production Guide
**Version**: 2.0  
**Environment**: AWS Cloud Infrastructure  
**Date**: October 2025  
**Author**: MiniMax Agent

---

## Table of Contents
1. [Production Architecture](#1-production-architecture)
2. [Pre-Deployment Checklist](#2-pre-deployment-checklist)
3. [AWS Infrastructure Setup](#3-aws-infrastructure-setup)
4. [Database Deployment](#4-database-deployment)
5. [Backend Deployment](#5-backend-deployment)
6. [Frontend Deployment](#6-frontend-deployment)
7. [Monitoring & Logging](#7-monitoring--logging)
8. [Security Hardening](#8-security-hardening)
9. [Backup & Disaster Recovery](#9-backup--disaster-recovery)
10. [Scaling Strategy](#10-scaling-strategy)

---

## 1. Production Architecture

### 1.1 AWS Infrastructure Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    ROUTE 53 (DNS)                           │
│             afrilink.io → CloudFront CDN                    │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│                   CLOUDFRONT CDN                            │
│  - SSL/TLS Termination                                      │
│  - DDoS Protection (AWS Shield)                             │
│  - Global Edge Caching                                      │
└────────────────────┬────────────────────────────────────────┘
                     │
    ┌────────────────┴────────────────┐
    │                                 │
┌───▼──────────────┐     ┌───────────▼──────────┐
│  S3 Bucket       │     │  Application Load    │
│  (Static Assets) │     │  Balancer (ALB)      │
│  - Frontend HTML │     │  - Health Checks     │
│  - JS/CSS        │     │  - SSL Termination   │
└──────────────────┘     └───────────┬──────────┘
                                     │
        ┌────────────────────────────┴─────────────────────┐
        │                                                  │
  ┌─────▼──────┐  ┌──────────┐  ┌──────────┐  ┌──────────▼────┐
  │ ECS/Fargate│  │ ECS/Fargate│  │ ECS/Fargate│  │  ECS/Fargate │
  │ (Backend-1)│  │ (Backend-2)│  │ (Backend-3)│  │  (Backend-N) │
  │ NestJS API │  │ NestJS API │  │ NestJS API │  │  NestJS API  │
  └─────┬──────┘  └─────┬──────┘  └─────┬──────┘  └──────┬───────┘
        │               │               │                │
        └───────────────┴───────────────┴────────────────┘
                             │
        ┌────────────────────┴─────────────────────┐
        │                                          │
  ┌─────▼──────────┐                    ┌─────────▼────────┐
  │  RDS (MySQL)   │                    │ ElastiCache      │
  │  - Multi-AZ    │                    │ (Redis)          │
  │  - Auto Backup │                    │ - Cluster Mode   │
  │  - Read Replica│                    │ - Encryption     │
  └────────────────┘                    └──────────────────┘
```

### 1.2 Resource Requirements

**Minimum Production Setup**:

| Component | Instance Type | Count | Monthly Cost |
|-----------|--------------|-------|-------------|
| **Backend (ECS Fargate)** | 2 vCPU, 4GB RAM | 3 | $180 |
| **Database (RDS)** | db.t3.medium | 1 (Multi-AZ) | $150 |
| **Cache (ElastiCache)** | cache.t3.micro | 2 (cluster) | $40 |
| **Load Balancer (ALB)** | - | 1 | $25 |
| **CloudFront** | - | 1 | $50 (est.) |
| **S3 Storage** | - | - | $15 |
| **Total** | - | - | **~$460/month** |

---

## 2. Pre-Deployment Checklist

### 2.1 Prerequisites

```bash
# Required tools
✓ AWS CLI (v2.x)
✓ Docker (v20.x+)
✓ Terraform (v1.5+) or AWS CDK
✓ kubectl (for ECS management)
✓ Node.js (v18+)
```

### 2.2 Environment Variables

**Create** `.env.production`:

```env
# Server
NODE_ENV=production
PORT=3000
HOST=0.0.0.0

# Database (RDS Endpoint)
DB_HOST=afrilink-prod.c9akjxyz1234.us-east-1.rds.amazonaws.com
DB_PORT=3306
DB_USERNAME=afrilink_admin
DB_PASSWORD=<SECURE_PASSWORD_FROM_AWS_SECRETS_MANAGER>
DB_DATABASE=afrilink_production

# Redis (ElastiCache Endpoint)
REDIS_HOST=afrilink-redis.abc123.0001.use1.cache.amazonaws.com
REDIS_PORT=6379

# JWT
JWT_SECRET=<GENERATED_256_BIT_KEY>
JWT_EXPIRATION=24h

# Stellar (Mainnet)
STELLAR_NETWORK=public
STELLAR_HORIZON_URL=https://horizon.stellar.org
STELLAR_SECRET=<ISSUER_SECRET_FROM_AWS_SECRETS_MANAGER>

# Encryption
MASTER_ENCRYPTION_KEY=<GENERATED_256_BIT_KEY>

# External APIs
GOLD_PRICE_API_KEY=<API_KEY>
ECB_API_URL=https://api.exchangerate.host/latest

# AWS
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=<IAM_ACCESS_KEY>
AWS_SECRET_ACCESS_KEY=<IAM_SECRET_KEY>

# Monitoring
SENTRY_DSN=<SENTRY_PROJECT_DSN>
NEW_RELIC_LICENSE_KEY=<NEW_RELIC_KEY>
```

### 2.3 Security Secrets

**Store in AWS Secrets Manager**:

```bash
aws secretsmanager create-secret \
  --name afrilink/prod/db-password \
  --secret-string '<STRONG_PASSWORD>'

aws secretsmanager create-secret \
  --name afrilink/prod/stellar-secret \
  --secret-string '<STELLAR_ISSUER_SECRET>'

aws secretsmanager create-secret \
  --name afrilink/prod/jwt-secret \
  --secret-string '<256_BIT_RANDOM_KEY>'
```

---

## 3. AWS Infrastructure Setup

### 3.1 VPC Configuration

```bash
# Create VPC
aws ec2 create-vpc \
  --cidr-block 10.0.0.0/16 \
  --tag-specifications 'ResourceType=vpc,Tags=[{Key=Name,Value=afrilink-vpc}]'

# Create Subnets (Multi-AZ)
aws ec2 create-subnet \
  --vpc-id vpc-xxxxxx \
  --cidr-block 10.0.1.0/24 \
  --availability-zone us-east-1a \
  --tag-specifications 'ResourceType=subnet,Tags=[{Key=Name,Value=afrilink-public-1a}]'

aws ec2 create-subnet \
  --vpc-id vpc-xxxxxx \
  --cidr-block 10.0.2.0/24 \
  --availability-zone us-east-1b \
  --tag-specifications 'ResourceType=subnet,Tags=[{Key=Name,Value=afrilink-public-1b}]'

# Create private subnets for database
aws ec2 create-subnet \
  --vpc-id vpc-xxxxxx \
  --cidr-block 10.0.3.0/24 \
  --availability-zone us-east-1a \
  --tag-specifications 'ResourceType=subnet,Tags=[{Key=Name,Value=afrilink-private-1a}]'
```

### 3.2 Security Groups

```bash
# Application Load Balancer
aws ec2 create-security-group \
  --group-name afrilink-alb-sg \
  --description "ALB Security Group" \
  --vpc-id vpc-xxxxxx

aws ec2 authorize-security-group-ingress \
  --group-id sg-alb-xxxxxx \
  --protocol tcp \
  --port 443 \
  --cidr 0.0.0.0/0

# Backend (ECS)
aws ec2 create-security-group \
  --group-name afrilink-backend-sg \
  --description "Backend Security Group" \
  --vpc-id vpc-xxxxxx

aws ec2 authorize-security-group-ingress \
  --group-id sg-backend-xxxxxx \
  --protocol tcp \
  --port 3000 \
  --source-group sg-alb-xxxxxx

# Database (RDS)
aws ec2 create-security-group \
  --group-name afrilink-db-sg \
  --description "Database Security Group" \
  --vpc-id vpc-xxxxxx

aws ec2 authorize-security-group-ingress \
  --group-id sg-db-xxxxxx \
  --protocol tcp \
  --port 3306 \
  --source-group sg-backend-xxxxxx
```

---

## 4. Database Deployment

### 4.1 Create RDS Instance

```bash
aws rds create-db-instance \
  --db-instance-identifier afrilink-prod-db \
  --db-instance-class db.t3.medium \
  --engine mysql \
  --engine-version 8.0.35 \
  --master-username afrilink_admin \
  --master-user-password <PASSWORD_FROM_SECRETS> \
  --allocated-storage 100 \
  --storage-type gp3 \
  --storage-encrypted \
  --multi-az \
  --vpc-security-group-ids sg-db-xxxxxx \
  --db-subnet-group-name afrilink-db-subnet-group \
  --backup-retention-period 30 \
  --preferred-backup-window "03:00-04:00" \
  --preferred-maintenance-window "sun:04:00-sun:05:00" \
  --enable-cloudwatch-logs-exports '["error","slowquery"]' \
  --tags Key=Environment,Value=production Key=Project,Value=AfriLink

# Wait for instance to be available (10-15 minutes)
aws rds wait db-instance-available \
  --db-instance-identifier afrilink-prod-db
```

### 4.2 Initialize Database

```bash
# Get RDS endpoint
RDS_ENDPOINT=$(aws rds describe-db-instances \
  --db-instance-identifier afrilink-prod-db \
  --query 'DBInstances[0].Endpoint.Address' \
  --output text)

# Connect and create database
mysql -h $RDS_ENDPOINT \
  -u afrilink_admin \
  -p afrilink_production < database/schema/init.sql

# Run migrations
cd backend
DB_HOST=$RDS_ENDPOINT npm run migration:run

# Seed initial data
DB_HOST=$RDS_ENDPOINT npm run seed:production
```

### 4.3 Create Read Replica

```bash
aws rds create-db-instance-read-replica \
  --db-instance-identifier afrilink-prod-db-replica \
  --source-db-instance-identifier afrilink-prod-db \
  --db-instance-class db.t3.medium \
  --publicly-accessible false
```

---

## 5. Backend Deployment

### 5.1 Build Docker Image

```dockerfile
# backend/Dockerfile.production
FROM node:18-alpine AS builder

WORKDIR /app

COPY package*.json ./
RUN npm ci --only=production

COPY . .
RUN npm run build

# Production image
FROM node:18-alpine

WORKDIR /app

COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/dist ./dist
COPY package.json ./

EXPOSE 3000

CMD ["node", "dist/main.js"]
```

```bash
# Build and push to ECR
aws ecr create-repository --repository-name afrilink/backend

# Login to ECR
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin \
  <AWS_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com

# Build image
cd backend
docker build -f Dockerfile.production -t afrilink/backend:v2.0 .

# Tag and push
docker tag afrilink/backend:v2.0 \
  <AWS_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/afrilink/backend:v2.0

docker push \
  <AWS_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/afrilink/backend:v2.0
```

### 5.2 Deploy to ECS Fargate

**Task Definition** (`ecs-task-definition.json`):

```json
{
  "family": "afrilink-backend",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "2048",
  "memory": "4096",
  "executionRoleArn": "arn:aws:iam::<ACCOUNT_ID>:role/ecsTaskExecutionRole",
  "taskRoleArn": "arn:aws:iam::<ACCOUNT_ID>:role/afrilink-backend-task-role",
  "containerDefinitions": [
    {
      "name": "backend",
      "image": "<ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/afrilink/backend:v2.0",
      "portMappings": [
        {
          "containerPort": 3000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {"name": "NODE_ENV", "value": "production"},
        {"name": "PORT", "value": "3000"}
      ],
      "secrets": [
        {
          "name": "DB_PASSWORD",
          "valueFrom": "arn:aws:secretsmanager:us-east-1:<ACCOUNT_ID>:secret:afrilink/prod/db-password"
        },
        {
          "name": "JWT_SECRET",
          "valueFrom": "arn:aws:secretsmanager:us-east-1:<ACCOUNT_ID>:secret:afrilink/prod/jwt-secret"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/afrilink-backend",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "backend"
        }
      },
      "healthCheck": {
        "command": ["CMD-SHELL", "curl -f http://localhost:3000/health || exit 1"],
        "interval": 30,
        "timeout": 5,
        "retries": 3
      }
    }
  ]
}
```

```bash
# Register task definition
aws ecs register-task-definition \
  --cli-input-json file://ecs-task-definition.json

# Create ECS cluster
aws ecs create-cluster --cluster-name afrilink-production

# Create service
aws ecs create-service \
  --cluster afrilink-production \
  --service-name afrilink-backend \
  --task-definition afrilink-backend:1 \
  --desired-count 3 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={
      subnets=[subnet-xxxxxx,subnet-yyyyyy],
      securityGroups=[sg-backend-xxxxxx],
      assignPublicIp=DISABLED
    }" \
  --load-balancers "[
      {
        targetGroupArn=arn:aws:elasticloadbalancing:...,
        containerName=backend,
        containerPort=3000
      }
    ]"
```

---

## 6. Frontend Deployment

### 6.1 Build Production Frontend

```bash
cd frontend

# Set production API URL
echo "REACT_APP_API_URL=https://api.afrilink.io/v1" > .env.production

# Build
npm run build
# Output: build/ directory
```

### 6.2 Deploy to S3 + CloudFront

```bash
# Create S3 bucket
aws s3 mb s3://afrilink-frontend-prod

# Configure bucket for static website hosting
aws s3 website s3://afrilink-frontend-prod \
  --index-document index.html \
  --error-document index.html

# Upload build files
aws s3 sync build/ s3://afrilink-frontend-prod/ \
  --delete \
  --cache-control "max-age=31536000" \
  --exclude "index.html"

# Upload index.html with no-cache
aws s3 cp build/index.html s3://afrilink-frontend-prod/index.html \
  --cache-control "no-cache"

# Create CloudFront distribution
aws cloudfront create-distribution \
  --origin-domain-name afrilink-frontend-prod.s3-website-us-east-1.amazonaws.com \
  --default-root-object index.html
```

---

## 7. Monitoring & Logging

### 7.1 CloudWatch Setup

```bash
# Create log groups
aws logs create-log-group --log-group-name /ecs/afrilink-backend
aws logs create-log-group --log-group-name /rds/afrilink-prod-db

# Set retention (30 days)
aws logs put-retention-policy \
  --log-group-name /ecs/afrilink-backend \
  --retention-in-days 30
```

### 7.2 Alarms

```bash
# High CPU alarm
aws cloudwatch put-metric-alarm \
  --alarm-name afrilink-backend-high-cpu \
  --alarm-description "Backend CPU > 80%" \
  --metric-name CPUUtilization \
  --namespace AWS/ECS \
  --statistic Average \
  --period 300 \
  --threshold 80 \
  --comparison-operator GreaterThanThreshold \
  --evaluation-periods 2 \
  --alarm-actions arn:aws:sns:us-east-1:<ACCOUNT_ID>:ops-team

# Database connections alarm
aws cloudwatch put-metric-alarm \
  --alarm-name afrilink-db-high-connections \
  --metric-name DatabaseConnections \
  --namespace AWS/RDS \
  --statistic Average \
  --period 300 \
  --threshold 90 \
  --comparison-operator GreaterThanThreshold \
  --evaluation-periods 1
```

---

## 8. Security Hardening

### 8.1 SSL/TLS Configuration

```bash
# Request certificate from ACM
aws acm request-certificate \
  --domain-name afrilink.io \
  --subject-alternative-names "*.afrilink.io" \
  --validation-method DNS

# Attach to ALB
aws elbv2 create-listener \
  --load-balancer-arn arn:aws:elasticloadbalancing:... \
  --protocol HTTPS \
  --port 443 \
  --certificates CertificateArn=arn:aws:acm:... \
  --default-actions Type=forward,TargetGroupArn=arn:aws:elasticloadbalancing:...
```

### 8.2 WAF Rules

```bash
# Create Web ACL
aws wafv2 create-web-acl \
  --name afrilink-waf \
  --scope CLOUDFRONT \
  --default-action Allow={} \
  --rules '[
      {
        "Name": "RateLimitRule",
        "Priority": 1,
        "Statement": {
          "RateBasedStatement": {
            "Limit": 2000,
            "AggregateKeyType": "IP"
          }
        },
        "Action": {"Block": {}}
      }
    ]'
```

---

## 9. Backup & Disaster Recovery

### 9.1 Automated Backups

**RDS** (already configured):
- Daily automated backups (30-day retention)
- Backup window: 03:00-04:00 UTC

**Manual Snapshot**:
```bash
aws rds create-db-snapshot \
  --db-snapshot-identifier afrilink-manual-$(date +%Y%m%d) \
  --db-instance-identifier afrilink-prod-db
```

### 9.2 Disaster Recovery Plan

**RPO (Recovery Point Objective)**: 1 hour  
**RTO (Recovery Time Objective)**: 4 hours

**Failover Procedure**:
```bash
# 1. Promote read replica to master
aws rds promote-read-replica \
  --db-instance-identifier afrilink-prod-db-replica

# 2. Update backend config
aws secretsmanager update-secret \
  --secret-id afrilink/prod/db-host \
  --secret-string "<NEW_REPLICA_ENDPOINT>"

# 3. Restart ECS tasks
aws ecs update-service \
  --cluster afrilink-production \
  --service afrilink-backend \
  --force-new-deployment
```

---

## 10. Scaling Strategy

### 10.1 Auto Scaling Configuration

```bash
# Register scalable target
aws application-autoscaling register-scalable-target \
  --service-namespace ecs \
  --resource-id service/afrilink-production/afrilink-backend \
  --scalable-dimension ecs:service:DesiredCount \
  --min-capacity 3 \
  --max-capacity 20

# Create scaling policy (CPU-based)
aws application-autoscaling put-scaling-policy \
  --service-namespace ecs \
  --resource-id service/afrilink-production/afrilink-backend \
  --scalable-dimension ecs:service:DesiredCount \
  --policy-name cpu-scaling \
  --policy-type TargetTrackingScaling \
  --target-tracking-scaling-policy-configuration '{
      "TargetValue": 70.0,
      "PredefinedMetricSpecification": {
        "PredefinedMetricType": "ECSServiceAverageCPUUtilization"
      },
      "ScaleInCooldown": 300,
      "ScaleOutCooldown": 60
    }'
```

---

## Deployment Checklist

**Pre-Launch**:
- [ ] All environment variables configured
- [ ] Secrets stored in AWS Secrets Manager
- [ ] SSL certificate validated
- [ ] Database migrations tested
- [ ] Load testing completed (1000+ concurrent users)
- [ ] Monitoring dashboards created
- [ ] Backup/restore tested
- [ ] DDoS protection enabled (AWS Shield)
- [ ] WAF rules configured
- [ ] Incident response plan documented

**Launch Day**:
- [ ] DNS switched to CloudFront
- [ ] Health checks passing
- [ ] Logs streaming to CloudWatch
- [ ] Team on standby (4-hour window)
- [ ] Rollback plan ready

**Post-Launch**:
- [ ] Monitor metrics for 24 hours
- [ ] Review error logs
- [ ] Performance optimization
- [ ] User feedback collection

---

**Maintained by**: AfriLink DevOps Team  
**Emergency Contact**: ops@afrilink.io  
**Last Updated**: October 2025