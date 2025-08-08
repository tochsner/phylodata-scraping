#!/bin/bash

# Usage: ./recursive_unzip.sh /path/to/folder

TARGET_DIR="/cluster/scratch/ochsneto/phylodata_scraped_data/zenodo"

extract_archive() {
    local filepath="$1"
    local dir="$(dirname "$filepath")"
    local filename="$(basename "$filepath")"

    case "$filename" in
        *.zip)
            echo "[*] Unzipping $filename"
            unzip -n "$filepath" -d "$dir"
            ;;
        *.tar.gz|*.tgz)
            echo "[*] Extracting $filename (tar.gz)"
            tar -xzf "$filepath" -C "$dir"
            ;;
        *.tar)
            echo "[*] Extracting $filename (tar)"
            tar -xf "$filepath" -C "$dir"
            ;;
        *.gz)
            echo "[*] Decompressing $filename (gz)"
            gunzip -k "$filepath"
            ;;
        *)
            echo "[!] Skipping unknown format: $filename"
            ;;
    esac
}

export -f extract_archive

# Find all archives and extract them
find "$TARGET_DIR" -type f \( \
    -iname "*.zip" -o \
    -iname "*.tar.gz" -o \
    -iname "*.tgz" -o \
    -iname "*.tar" -o \
    -iname "*.gz" \) \
    -exec bash -c 'extract_archive "$0"' {} \;

echo "✅ Done."
