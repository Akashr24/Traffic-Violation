#!/bin/bash

# Build and push Docker images to ECR

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

REGION="us-east-1"
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
ECR_REGISTRY="${ACCOUNT_ID}.dkr.ecr.${REGION}.amazonaws.com"

echo -e "${YELLOW}📦 Building and pushing Docker images to ECR${NC}"

# Create ECR repositories if they don't exist
echo -e "${YELLOW}🔧 Creating ECR repositories...${NC}"

aws ecr describe-repositories --repository-names traffic-backend --region $REGION 2>/dev/null || \
    aws ecr create-repository --repository-name traffic-backend --region $REGION

aws ecr describe-repositories --repository-names traffic-frontend --region $REGION 2>/dev/null || \
    aws ecr create-repository --repository-name traffic-frontend --region $REGION

# Login to ECR
echo -e "${YELLOW}🔐 Logging into ECR${NC}"
aws ecr get-login-password --region $REGION | \
    docker login --username AWS --password-stdin $ECR_REGISTRY

# Build backend image
echo -e "${YELLOW}🔨 Building backend image${NC}"
docker build -f docker/Dockerfile.backend -t traffic-backend:latest .
docker tag traffic-backend:latest ${ECR_REGISTRY}/traffic-backend:latest

# Build frontend image
echo -e "${YELLOW}🔨 Building frontend image${NC}"
docker build -f docker/Dockerfile.frontend -t traffic-frontend:latest .
docker tag traffic-frontend:latest ${ECR_REGISTRY}/traffic-frontend:latest

# Push images
echo -e "${YELLOW}📤 Pushing backend image${NC}"
docker push ${ECR_REGISTRY}/traffic-backend:latest

echo -e "${YELLOW}📤 Pushing frontend image${NC}"
docker push ${ECR_REGISTRY}/traffic-frontend:latest

echo -e "${GREEN}✅ Images pushed successfully!${NC}"
echo "Backend: ${ECR_REGISTRY}/traffic-backend:latest"
echo "Frontend: ${ECR_REGISTRY}/traffic-frontend:latest"
