#!/bin/bash
for DIRECTORY in /etc /var /tmp /opt /invalid-directory; do
	if [ -d "$DIRECTORY" ]; then
		echo "EXISTS: ${DIRECTORY}"
	else 
		echo "NOT FOUND: ${DIRECTORY}"
	fi
done
