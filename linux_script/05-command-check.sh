#!/bin/bash

read -r -p "Your tool: " TOOL

command -v "$TOOL" > /dev/null 2>&1

STATUS=$?

if [ "$STATUS" -eq 0 ]; then
    echo "SUCCESS: $TOOL is available"
    exit 0
else
    echo "FAILED: $TOOL is not available"
    exit 1
fi
