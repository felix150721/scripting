#!/bin/bash
PROJECT="ecommerce"
ENVIRONMENT="prod"
REGION="us-east-1"
RESOURCE="vpc"

echo Project: ${PROJECT}
echo Enviroment: ${ENVIRONMENT}
echo Region: ${REGION}
echo Resource Name: "${PROJECT}-${ENVIRONMENT}-${RESOURCE}"
