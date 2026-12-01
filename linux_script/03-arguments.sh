#!/bin/bash

PROJECT="$1"
ENVIRONMENT="$2"
REGION="$3"
RESOURCE="$4"

echo "Project: ${PROJECT}"
echo "Environment: ${ENVIRONMENT}"
echo "Region: ${REGION}"
echo "Resource Name: ${PROJECT}-${ENVIRONMENT}-${RESOURCE}"
