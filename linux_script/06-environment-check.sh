#!/bin/bash

read -r -p "Enter environment: " ENVIRONMENT

if [ "$ENVIRONMENT" = "prod" ]; then
    echo "Production environment"
    echo "Manual approval required"
else
    echo "Non-production environment"
fi
