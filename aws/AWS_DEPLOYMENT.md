# 🚀 AWS Deployment Guide

Complete guide for deploying the Traffic System to AWS with production-ready infrastructure.

## 📋 Prerequisites

### Local Setup
- AWS CLI v2+
- Terraform v1.0+
- Docker & Docker Compose
- Node.js 16+ (for frontend)
- Python 3.10+ (for backend)
- OpenSSL (for certificate generation)

### AWS Account Setup
1. Create AWS Account
2. Set up IAM user with permissions:
   - CloudFormation
   - EC2, ECS, ECR
   - RDS, ElastiCache
   - VPC, ALB
   - S3, CloudWatch, IAM
3. Configure AWS credentials:
```bash
aws configure
```

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                    AWS Infrastructure                    │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌─────────────────────────────────────────────────┐   │
│  │          Application Load Balancer              │   │
│  │              (Port 80/443)                      │   │
│  └────────────┬───────────────────────┬────────────┘   │
│               │                       │                │
│        ┌──────▼────────┐      ┌──────▼────────┐       │
│        │  Frontend     │      │   Backend     │       │
│        │  (React App)  │      │  (FastAPI)    │       │
│        │  ECS Fargate  │      │  ECS Fargate  │       │
│        │  3000:3000    │      │  8000:8000    │       │
│        └──────┬────────┘      └──────┬────────┘       │
│               │                       │                │
│        ┌──────▼───────────────────────▼────────┐      │
│        │       VPC (10.0.0.0/16)               │      │
│        │  Private/Public Subnets (Multi-AZ)    │      │
│        └──────────────────────────────────────┘      │
│               │                                       │
│        ┌──────▼────────────────────────────────┐     │
│        │   RDS PostgreSQL Cluster (Multi-AZ)  │     │
│        │        ElastiCache Redis              │     │
│        │        S3 for Data Storage            │     │
│        └───────────────────────────────────────┘     │
│                                                       │
└─────────────────────────────────────────────────────┘
```

## 📦 Deployment Options

### Option 1: CloudFormation (AWS Native)

#### 1. Validate Template
```bash
aws cloudformation validate-template \
    --template-body file://aws/cloudformation/traffic-stack.yaml \
    --region us-east-1
```

#### 2. Create Stack
```bash
aws cloudformation create-stack \
    --stack-name traffic-system-prod \
    --template-body file://aws/cloudformation/traffic-stack.yaml \
    --parameters \
        ParameterKey=Environment,ParameterValue=production \
        ParameterKey=InstanceType,ParameterValue=t3.medium \
        ParameterKey=DBInstanceClass,ParameterValue=db.t3.micro \
    --capabilities CAPABILITY_NAMED_IAM \
    --region us-east-1
```

#### 3. Monitor Stack Creation
```bash
aws cloudformation describe-stacks \
    --stack-name traffic-system-prod \
    --region us-east-1 \
    --query 'Stacks[0].[StackStatus,StackStatusReason]' \
    --output table

# Watch progress
aws cloudformation wait stack-create-complete \
    --stack-name traffic-system-prod \
    --region us-east-1
```

#### 4. Get Outputs
```bash
aws cloudformation describe-stacks \
    --stack-name traffic-system-prod \
    --region us-east-1 \
    --query 'Stacks[0].Outputs' \
    --output table
```

### Option 2: Terraform (IaC)

#### 1. Initialize Terraform
```bash
cd aws/terraform
terraform init
```

#### 2. Plan Deployment (Dev)
```bash
terraform plan -var-file="dev.tfvars" -out=tfplan
```

#### 3. Plan Deployment (Production)
```bash
terraform plan -var-file="prod.tfvars" -out=tfplan
```

#### 4. Apply Terraform
```bash
terraform apply tfplan
```

#### 5. Get Outputs
```bash
terraform output
terraform output -json > outputs.json
```

#### 6. Destroy Resources (if needed)
```bash
terraform destroy -var-file="prod.tfvars"
```

### Option 3: Automated Deployment Script

```bash
# Deploy with CloudFormation
bash aws/scripts/deploy.sh

# Deploy with Terraform
bash aws/scripts/deploy-terraform.sh production
```

## 🐳 Docker & ECR Setup

### 1. Build Docker Images Locally

```bash
# Build backend
docker build -f docker/Dockerfile.backend -t traffic-backend:latest .

# Build frontend
docker build -f docker/Dockerfile.frontend -t traffic-frontend:latest .

# Run locally
docker-compose up
```

### 2. Push to AWS ECR

```bash
bash aws/scripts/build-push-ecr.sh
```

This script will:
- Create ECR repositories
- Login to ECR
- Build images
- Tag images
- Push to registry

## 📊 ECS Deployment

### 1. Register Task Definitions
```bash
# Backend
aws ecs register-task-definition \
    --cli-input-json file://aws/ecs/backend-task-def.json

# Frontend
aws ecs register-task-definition \
    --cli-input-json file://aws/ecs/frontend-task-def.json
```

### 2. Create ECS Services (via CloudFormation/Terraform)

### 3. Monitor Services
```bash
# List services
aws ecs list-services --cluster traffic-cluster

# Describe service
aws ecs describe-services \
    --cluster traffic-cluster \
    --services traffic-backend-service

# List tasks
aws ecs list-tasks --cluster traffic-cluster

# Describe task
aws ecs describe-tasks \
    --cluster traffic-cluster \
    --tasks <task-arn>
```

## 🔐 Secrets Management

### 1. Store Database Password
```bash
aws secretsmanager create-secret \
    --name traffic-db-password \
    --secret-string '{"username":"traffic_user","password":"your-secure-password"}'
```

### 2. Access Secret
```bash
aws secretsmanager get-secret-value \
    --secret-id traffic-db-password \
    --query SecretString --output text
```

## 📝 Environment Configuration

### Backend Environment Variables
```bash
ENVIRONMENT=production
DATABASE_URL=postgresql://user:pass@db-host:5432/traffic_db
REDIS_URL=redis://redis-host:6379
AWS_REGION=us-east-1
AWS_S3_BUCKET=traffic-data-{account-id}
```

### Frontend Environment Variables
```bash
REACT_APP_API_URL=https://traffic.example.com/api
REACT_APP_ENVIRONMENT=production
```

## 🔄 CI/CD Pipeline

GitHub Actions automatically:
1. Tests code (pytest, npm test)
2. Builds Docker images
3. Pushes to ECR
4. Deploys to AWS CloudFormation

**Triggers:**
- Push to `main` branch → Deploy to production
- Push to `develop` branch → Deploy to staging
- Pull requests → Run tests only

## 📈 Monitoring & Logs

### CloudWatch Logs
```bash
# View backend logs
aws logs tail /ecs/traffic-backend/production --follow

# View frontend logs
aws logs tail /ecs/traffic-frontend/production --follow

# Search logs
aws logs filter-log-events \
    --log-group-name /ecs/traffic-backend/production \
    --filter-pattern "ERROR"
```

### CloudWatch Metrics
- CPU Utilization
- Memory Utilization
- Network In/Out
- Task count
- Service health

### X-Ray Tracing (Optional)
```bash
aws xray create-service-graph \
    --start-time 2024-01-01T00:00:00Z \
    --end-time 2024-01-01T01:00:00Z
```

## 💰 Cost Optimization

### Use Spot Instances
```hcl
# In Terraform
launch_template {
  spot_price = "0.05"
}
```

### Auto Scaling
```bash
aws application-autoscaling register-scalable-target \
    --service-namespace ecs \
    --resource-id service/traffic-cluster/traffic-backend-service \
    --scalable-dimension ecs:service:DesiredCount \
    --min-capacity 2 \
    --max-capacity 10
```

### RDS Aurora (instead of PostgreSQL)
- 50% cheaper than standard RDS
- Auto-scaling
- Better performance

## 🔧 Troubleshooting

### Stack Creation Failed
```bash
aws cloudformation describe-stack-events \
    --stack-name traffic-system-prod \
    --query 'StackEvents[?ResourceStatus==`CREATE_FAILED`]'
```

### ECS Tasks Not Running
```bash
# Check task status
aws ecs describe-tasks \
    --cluster traffic-cluster \
    --tasks <task-arn> \
    --query 'tasks[0].{Status:lastStatus,StopReason:stoppedReason}'

# Check logs
aws logs get-log-events \
    --log-group-name /ecs/traffic-backend/production \
    --log-stream-name <stream-name>
```

### Database Connection Issues
```bash
# Test connection
psql -h <rds-endpoint> -U traffic_user -d traffic_db

# Check security group
aws ec2 describe-security-groups \
    --group-ids <sg-id> \
    --query 'SecurityGroups[0].IpPermissions'
```

## 📚 Additional Resources

- [AWS CloudFormation Documentation](https://docs.aws.amazon.com/cloudformation/)
- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
- [AWS ECS Best Practices](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/best_practices.html)
- [AWS Well-Architected Framework](https://wa.aws.amazon.com/)

## 🎯 Next Steps

1. ✅ Set up AWS account and credentials
2. ✅ Deploy infrastructure (CloudFormation or Terraform)
3. ✅ Push Docker images to ECR
4. ✅ Configure GitHub Actions for CI/CD
5. ✅ Set up monitoring and alerts
6. ✅ Configure custom domain and SSL
7. ✅ Set up backup and disaster recovery

---

**Deployment Status:** Production Ready | Fully Automated | Multi-Region Ready
