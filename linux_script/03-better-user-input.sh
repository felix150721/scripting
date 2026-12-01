#!/bin/bash
read -r -p -s "Enter project:" PROJECT

read -r -p "Enter environment:" ENVIRONMENT

read -r -p "Enter region:" REGION

read -r -p "Enter resource type:" RESOURCE

echo "${PROJECT}"
echo "${ENVIRONMENT}"
echo "${REGION}"
echo "${RESOURCE}"
