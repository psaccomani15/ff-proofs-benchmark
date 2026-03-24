#!/bin/bash

# Usage: ./extractAll.sh
# Iterates over benchmark output directories and extracts proof blocks in parallel

DIR="/home/pedro/Projects/ff-proofs-raw/ff-alex-benchmarks"
OUTDIR="pacproofs/alex-bench/"
JOBS=$(nproc)

# Check if directory exists
if [ ! -d "$DIR" ]; then
    echo "Error: Directory '$DIR' does not exist."
    exit 1
fi

mkdir -p "$OUTDIR"

# Iterate over subdirectories containing output.log, run in parallel
for logfile in "$DIR"/*/output.log; do
    [ -e "$logfile" ] || continue
    # Extract folder name and strip .smt2 suffix
    folder=$(basename "$(dirname "$logfile")")
    name="${folder%.smt2}"
    python3 extractProofs.py "$logfile" "$OUTDIR/$name" &

    # Limit concurrent jobs
    while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do
        wait -n
    done
done

wait
echo "All extractions complete."
