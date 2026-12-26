#!/usr/bin/env bash
set -euo pipefail

SRC=src
OUT=build

mkdir -p "$OUT"

# remove outputs with no matching source
find "$OUT" -type f -print0 |
while IFS= read -r -d '' out; do
    rel="${out#"$OUT"/}"
    if [[ $rel == *.mpy ]]; then
        [[ -f "$SRC/${rel%.mpy}.py" || -f "$SRC/$rel" ]] && continue
    elif [[ -f "$SRC/$rel" ]]; then
        [[ $rel != *.py || $rel == main.py || $rel == boot.py ]] && continue
    fi
    echo "Removing $rel"
    rm "$out"
done

find "$SRC" -type f ! -path '*/__pycache__/*' -print0 |
while IFS= read -r -d '' file; do
    rel="${file#"$SRC"/}"
    dest="$OUT/$rel"
    if [[ $rel == *.py && $rel != main.py && $rel != boot.py ]]; then
        dest="${dest%.py}.mpy"
    fi

    [[ -f $dest && ! $file -nt $dest ]] && continue
    mkdir -p "$(dirname "$dest")"

    if [[ $dest == *.mpy && $file == *.py ]]; then
        echo "Compiling $rel"
        mpy-cross -march=armv6m -s "$rel" -o "$dest" "$file"
    else
        echo "Copying $rel"
        cp "$file" "$dest"
    fi
done

echo "Built to $OUT/"