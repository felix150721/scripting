#!/bin/bash
FOUND=0
MISSING=0
for DIRECTORY in /etc /var /tmp /opt /invalid-directory; do
	if [ -d "$DIRECTORY" ]; then
		echo "Exists ${DIRECTORY}"
		FOUND=$((FOUND+1))
	else
		echo "NOT FOUND ${DIRECTORY}"
		MISSING=$((MISSING+1))
	fi
done
TOTAL=$((FOUND+MISSING))
echo ========Summary========
echo "Found Dir : ${FOUND}"
echo "Missing Dir : ${MISSING}"
echo "Total Dir : ${TOTAL}"
