#!/bin/bash

# AWS Deployment Script
# This script deploys the Traffic System to AWS using CloudFormation

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Configuration
STACK_NAME="traffic-system-stack"
TEMPLATE_FILE="aws/cloudformation/traffic-stack.yaml"
REGION="us-east-1"
ENVIRONMENT="production"

echo -e "${YELLOW}🚀 Starting AWS Deployment${NC}"
echo "Region: $REGION"
echo "Environment: $ENVIRONMENT"
echo "Stack: $STACK_NAME"

# Check if AWS CLI is installed
if ! command -v aws &> /dev/null; then
    echo -e "${RED}❌ AWS CLI is not installed${NC}"
    exit 1
fi

# Validate template
echo -e "${YELLOW}📋 Validating CloudFormation template...${NC}"
aws cloudformation validate-template \
    --template-body file://$TEMPLATE_FILE \
    --region $REGION > /dev/null

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Template validation passed${NC}"
else
    echo -e "${RED}❌ Template validation failed${NC}"
    exit 1
fi

# Check if stack exists
STACK_EXISTS=$(aws cloudformation describe-stacks \
    --stack-name $STACK_NAME \
    --region $REGION \
    --query 'Stacks[0].StackName' \
    --output text 2>/dev/null || echo "")

if [ "$STACK_EXISTS" == "$STACK_NAME" ]; then
    echo -e "${YELLOW}♻️  Stack exists. Updating...${NC}"
    OPERATION="update-stack"
else
    echo -e "${YELLOW}✨ Creating new stack...${NC}"
    OPERATION="create-stack"
fi

# Deploy stack
echo -e "${YELLOW}🔄 Deploying stack${NC}"
aws cloudformation $OPERATION \
    --stack-name $STACK_NAME \
    --template-body file://$TEMPLATE_FILE \
    --parameters \
        ParameterKey=Environment,ParameterValue=$ENVIRONMENT \
        ParameterKey=DBPassword,ParameterValue=$(openssl rand -base64 32) \
    --capabilities CAPABILITY_NAMED_IAM \
    --region $REGION

# Wait for stack to complete
echo -e "${YELLOW}⏳ Waiting for stack to complete...${NC}"
aws cloudformation wait stack-${OPERATION%-stack}-complete \
    --stack-name $STACK_NAME \
    --region $REGION

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Stack deployment successful${NC}"
else
    echo -e "${RED}❌ Stack deployment failed${NC}"
    exit 1
fi

# Get outputs
echo -e "${YELLOW}📊 Stack Outputs:${NC}"
aws cloudformation describe-stacks \
    --stack-name $STACK_NAME \
    --region $REGION \
    --query 'Stacks[0].Outputs' \
    --output table

echo -e "${GREEN}✅ Deployment Complete!${NC}"
