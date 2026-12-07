#!/bin/bash

AVAILABLE=0
MISSING=0

check_tool() {

    local TOOL="$1"

    if command -v "$TOOL" >/dev/null 2>&1; then
        echo "AVAILABLE: ${TOOL}"
        return 0
    else
        echo "NOT AVAILABLE: ${TOOL}"
        return 1
    fi
}

for ITEM in terraform docker kubectl git aws helm google-cloud-sdk; do

    check_tool "$ITEM"

    STATUS=$?

    # TODO 1: Check STATUS using if / else
    if [ $STATUS -eq 0 ]; then
        AVAILABLE=$((AVAILABLE + 1))
    else
        MISSING=$((MISSING + 1))
    fi

    # TODO 2: Increase AVAILABLE or MISSING
done

# TODO 3: Calculate TOTAL
TOTAL=$((AVAILABLE + MISSING))

echo "========== Summary =========="
echo "Available Tools: ${AVAILABLE}"
echo "Missing Tools: ${MISSING}"
echo "Total Tools: ${TOTAL}"

# TODO 4: Check MISSING
# Display validation result
# Return final script exit code
if [ $MISSING -gt 0 ]; then
    echo "Validation failed: Some tools are missing."
    exit 1
else
    echo "Validation passed: All tools are available."
    exit 0
fi
