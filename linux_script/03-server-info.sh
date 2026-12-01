#!/bin/bash
read -r -p "Project name:" PROJECT
read -r -p "Enviroment name:" ENVIRONMENT
read -r -p "Region name:" REGION
read -r -p "Instance-type:" INSTANCE_TYPE
read -r -p "Server-role:" SERVER_ROLE

echo ========== EC2 Configuration ==========
echo "Project: ${PROJECT}"
echo "Environment: ${ENVIRONMENT}"
echo "Region: ${REGION}"
echo "Instance Type: ${INSTANCE_TYPE}"
echo "Server Role: ${SERVER_ROLE}"
echo "Server Name: ${PROJECT}-${ENVIRONMENT}-${SERVER_ROLE}"
echo =======================================
