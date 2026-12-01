#!/bin/bash
read -r -p "Put disk usage: " DISK
THRESHOLD=85

if [ "$DISK" -ge "$THRESHOLD" ]; then
	echo "Warning"
	exit 1
else
	echo "Normal"
	exit 0
fi
