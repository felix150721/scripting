#!/bin/bash
read -r -p "Read CPU usage: " CPU
THRESHOLD=80

if [ "$CPU" -ge "$THRESHOLD" ]; then
	echo "WARNING : High CPU Usage"

else 
	echo "Normal usage"
fi
