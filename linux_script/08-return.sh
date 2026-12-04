#!/bin/bash

check_directory() {

    DIRECTORY="$1"

    if [ -d "$DIRECTORY" ]; then
        echo "EXISTS: ${DIRECTORY}"
        return 0
    else
        echo "NOT FOUND: ${DIRECTORY}"
        return 1
    fi
}

check_directory "/etc"
STATUS=$?
echo "Function status: ${STATUS}"

check_directory "/invalid-directory"
STATUS=$?
echo "Function status: ${STATUS}"

echo "Script completed"