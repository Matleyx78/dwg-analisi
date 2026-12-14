#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
#
# The method of the holes (tecnigrafo#1075) on the DWG test files: bit by bit
# comparison of the base and of the variants with one parameter each, and of
# the decoded fields with the DXF twin of AutoCAD. Pure Python, no library:
# it needs neither ACadSharp nor LibreDWG. It also reads the TABLESTYLE of
# the DWG files rewritten in batch 2 and compares the DXF files that AutoCAD
# saved from them with those of the originals (voce 5 of docs/da-fare.md).
#
#     bench/holes/ci.sh <data dir>
#
# The script checks out DXF_TEST_FILE_HOLES_COMMIT (bench/holes/versions.env)
# into <data dir> and writes risultati/buchi/, with its signature
# (bench/signature.sh holes) in risultati/buchi/firma.txt.
set -uo pipefail

data=$1
here=$(cd "$(dirname "$0")" && pwd)
bench=$(dirname "$here")
root=$(dirname "$bench")
out=$root/risultati/buchi
value() { grep -E "^$1=" "$2" | cut -d= -f2-; }
repo=$(value DXF_TEST_FILE_REPO "$bench/versions.env")
commit=$(value DXF_TEST_FILE_HOLES_COMMIT "$here/versions.env")
rm -rf "$out"
mkdir -p "$out"

if [[ ! -d $data/.git ]]; then
    git init -q "$data"
    git -C "$data" remote add origin "https://github.com/$repo"
fi
git -C "$data" fetch -q --depth 1 origin "$commit"
git -C "$data" checkout -q --force FETCH_HEAD
if [[ $(git -C "$data" rev-parse HEAD) != "$commit" ]]; then
    echo "::error title=holes::$repo is not at $commit"
    exit 1
fi

python3 -I "$here/run.py" --data "$data/dwg" --out "$out" --commit "${commit:0:7}" \
    --rewritten "$root/risultati/aggiunte-2/scrittura/dwg" \
    --autocad "$root/risultati/autocad-aggiunte-2/dxf" \
    2>&1 | sed -e "s#$root#<repo>#g" -e "s#$HOME#<home>#g" | tee "$out/log.txt"
status=${PIPESTATUS[0]}
if (( status != 0 )); then
    tail -n 25 "$out/log.txt" | while IFS= read -r line; do
        echo "::error title=holes::$line"
    done
    exit "$status"
fi
"$bench/signature.sh" holes > "$out/firma.txt"
echo "Holes complete."
