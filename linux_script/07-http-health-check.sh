#!/bin/bash

URL="http://localhost:8080"
ATTEMPT=0
MAX_RETRY=5

while [ "$ATTEMPT" -lt "$MAX_RETRY" ]; do

    ATTEMPT=$((ATTEMPT + 1))

    echo "Attempt ${ATTEMPT} of ${MAX_RETRY}"

    curl -fsS --max-time 3 "$URL" > /dev/null 2>&1

    STATUS=$?

    if [ "$STATUS" -eq 0 ]; then
        echo "SUCCESS: Application is available"
        break
    else
        echo "FAILED: Application is unavailable"
    fi

    if [ "$ATTEMPT" -lt "$MAX_RETRY" ]; then
        sleep 2
    fi

done

if [ "$STATUS" -eq 0 ]; then
    echo "Health check completed successfully"
    exit 0
else
    echo "ERROR: Maximum attempts reached"
    exit 1
fi
