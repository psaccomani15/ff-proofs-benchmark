#!/bin/bash

# Usage: ./list_pattern.sh <directory> <pattern>
# Example: ./list_pattern.sh ./proofs "*.proof"

DIR="cvc5proofs/"
PATTERN="*.proof"

# Check if directory exists
if [ ! -d "$DIR" ]; then
    echo "Error: Directory '$DIR' does not exist."
    exit 1
fi

# Iterate over matching files
for file in $DIR/$PATTERN; do
    # If no files match, the pattern itself is returned
    [ -e "$file" ] || continue
    python3 extractProofs.py "$file"
done
