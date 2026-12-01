#!/bin/bash

read -r -p "Enter disk usage: " DISK

WARNING=80
CRITICAL=90

if [ "$DISK" -ge "$CRITICAL" ]; then
    echo "CRITICAL: Disk usage is ${DISK}%"
    exit 2

elif [ "$DISK" -ge "$WARNING" ]; then
    echo "WARNING: Disk usage is ${DISK}%"
    exit 1

else
    echo "NORMAL: Disk usage is ${DISK}%"
    exit 0
fi
