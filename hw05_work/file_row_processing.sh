#!/usr/bin/env bash

set -e
set -o pipefail

input_text=mobydick.txt
rows_file=rows.txt
output_file=process_file.txt

: > "$output_file"

count=0
while IFS= read -r row_no || [ -n "$row_no" ]; do
    if [ -z "$row_no" ]; then
        continue
    fi
    case "$row_no" in
        *[!0-9]*)
            echo "行号不对：$row_no" >&2
            exit 1
            ;;
    esac
    sed -n "${row_no}p" "$input_text" >> "$output_file"
    count=$((count + 1))
done < "$rows_file"

echo "处理行数：$count"
