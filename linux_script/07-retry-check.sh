#!/bin/bash
ATTEMPT=0
MAX_RETRY=5
while [ "$ATTEMPT" -lt "$MAX_RETRY" ]; do
	ATTEMPT=$((ATTEMPT+1))
	sleep 2
	echo "ATTEMPT ${ATTEMPT} of ${MAX_RETRY}"
done
echo "All attempts completed"

