#!/bin/bash

for TOOL in terraform docker kubectl git aws istio; do

    command -v "$TOOL" > /dev/null 2>&1

    STATUS=$?

    if [ "$STATUS" -eq 0 ]; then
        echo "AVAILABLE: ${TOOL}"
    else
        echo "NOT AVAILABLE: ${TOOL}"
    fi

done
