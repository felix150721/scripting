#!/bin/bash

echo "Enter your project name:"
read PROJECT

echo "Enter your environment:"
read ENVIRONMENT

echo "Enter your AWS region:"
read REGION

echo "Enter your resource type:"
read RESOURCE

echo "=============================="
echo "Infrastructure Information"
echo "=============================="

echo "Project: ${PROJECT}"
echo "Environment: ${ENVIRONMENT}"
echo "Region: ${REGION}"
echo "Resource: ${RESOURCE}"
echo "Resource Name: ${PROJECT}-${ENVIRONMENT}-${RESOURCE}"
