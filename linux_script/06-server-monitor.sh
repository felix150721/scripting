#!/bin/bash
read -r -p "CPU usage: " CPU
read -r -p "Memory usage: " MEMORY
read -r -p "Disk usage: " DISK

WARNING=80
CRITICAL=90

if [ "$CPU" -ge "$CRITICAL" ] || [ "$MEMORY" -ge "$CRITICAL" ] || [ "$DISK" -ge "$CRITICAL" ]; then
	echo "CRITICAL STATE"
	exit 1
elif [ "$CPU" -ge "$WARNING" ] || [ "$MEMORY" -ge "$WARNING" ] || [ "$DISK" -ge "$WARNING" ]; then
	echo "WARNING STATE"
	exit 2
else
	echo "NORMAL"
fi
