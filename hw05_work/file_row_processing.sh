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
            echo "错误：rows.txt 中出现非法行号 '$row_no'" >&2
            exit 1
            ;;
    esac
    sed -n "${row_no}p" "$input_text" >> "$output_file"
    count=$((count + 1))
done < "$rows_file"

echo "已处理行数：$count"
echo "处理结果已写入：$output_file"
