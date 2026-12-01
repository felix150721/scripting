#!/bin/bash

PROJECT="ecommerce"
REGION="us-east-1"
ENVIRONMENT="dev"
CLUSTER_NAME="${PROJECT}-${REGION}"
NAMESPACE="ecommerce-product"

echo "Project: $PROJECT"
echo "AWS Region: $REGION"
echo "Environment: $ENVIRONMENT"
echo "Cluster Name: $CLUSTER_NAME"
echo "Namespace: $NAMESPACE"
