#!/bin/bash
read -r -p "Enter directory:" DIRECTORY
ls -l "${DIRECTORY}"
STATUS=$?

echo "exit code : ${STATUS}"

