#!/bin/bash

# Terraform Deployment Script
# Deploy using Terraform

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

ENVIRONMENT=${1:-"development"}
TF_DIR="aws/terraform"

echo -e "${YELLOW}🚀 Terraform Deployment${NC}"
echo "Environment: $ENVIRONMENT"

# Check Terraform is installed
if ! command -v terraform &> /dev/null; then
    echo -e "${RED}❌ Terraform is not installed${NC}"
    exit 1
fi

cd $TF_DIR

# Initialize Terraform
echo -e "${YELLOW}📦 Initializing Terraform${NC}"
terraform init

# Validate
echo -e "${YELLOW}✅ Validating Terraform${NC}"
terraform validate

# Plan
echo -e "${YELLOW}📋 Planning deployment${NC}"
terraform plan -var-file="${ENVIRONMENT}.tfvars" -out=tfplan

# Apply
echo -e "${YELLOW}🔄 Applying Terraform${NC}"
terraform apply -auto-approve tfplan

# Output values
echo -e "${GREEN}✅ Deployment Complete!${NC}"
echo -e "${YELLOW}📊 Outputs:${NC}"
terraform output

cd ../..
