#!/bin/bash
check_tool() {
    TOOL="$1"
    if command -v "$TOOL" >/dev/null 2>&1; then
        echo "AVAILABLE $TOOL"
    else
        echo "NOT AVAILABLE $TOOL"
        exit 1
    fi

}

for ITEM in terraform docker kubectl git aws helm; do

    check_tool "$ITEM"

done