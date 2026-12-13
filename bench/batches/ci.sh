#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
#
# Run steps 2 and 3 of the bench (bench/run.py, unchanged) on one batch of
# test files added to dxf-test-file/dwg/ after the first additions
# (bench/additions/), and write the results to risultati/aggiunte-<n>/.
#
#     bench/batches/ci.sh <n> <tools dir> <data dir>
#
# Batch <n> is described by bench/batches/<n>.env: the commit of
# dxf-test-file (DXF_TEST_FILE_BATCH_COMMIT) and a regular expression on the
# case names (BATCH_CASES). The script checks out that commit into
# <data dir>. Each batch has its own signature (bench/signature.sh batch <n>),
# so a new batch never runs the older ones again: their rewritten DWG files,
# which ACadSharp writes with different bytes at every run, stay the ones
# AutoCAD may have opened. For the same reason this script and the .env of a
# batch do not change once the batch has results: a change runs every batch
# again.
set -uo pipefail

n=$1
tools=$2
data=$3
here=$(cd "$(dirname "$0")" && pwd)
bench=$(dirname "$here")
root=$(dirname "$bench")
env_file=$here/$n.env
out=$root/risultati/aggiunte-$n
logs=$out/log

if [[ ! -f $env_file ]]; then
    echo "::error::$env_file is missing"
    exit 2
fi
value() { grep -E "^$1=" "$2" | cut -d= -f2-; }
repo=$(value DXF_TEST_FILE_REPO "$bench/versions.env")
commit=$(value DXF_TEST_FILE_BATCH_COMMIT "$env_file")
cases=$(value BATCH_CASES "$env_file")
rm -rf "$out"
mkdir -p "$logs"

clean() {
    sed -e "s#$root#<repo>#g" -e "s#$HOME#<home>#g" \
        -e "s#${RUNNER_TEMP:-/nonexistent}#<lavoro>#g"
}

step() {
    local name=$1
    shift
    echo "== batch $n: $name"
    "$@" 2>&1 | clean | tee "$logs/$name.txt"
    local status=${PIPESTATUS[0]}
    if (( status != 0 )); then
        tail -n 25 "$logs/$name.txt" | while IFS= read -r line; do
            echo "::error title=batch-$n-$name::$line"
        done
        echo "::error title=batch-$n-$name::exit status $status"
    fi
    return "$status"
}

fetch_data() {
    if [[ ! -d $data/.git ]]; then
        git init -q "$data"
        git -C "$data" remote add origin "https://github.com/$repo"
    fi
    git -C "$data" fetch -q --depth 1 origin "$commit"
    git -C "$data" checkout -q --force FETCH_HEAD
    if [[ $(git -C "$data" rev-parse HEAD) != "$commit" ]]; then
        echo "$repo is not at $commit"
        return 1
    fi
    echo "$repo at $commit"
}

ok=1
step data fetch_data || ok=0
if (( ok )); then
    step build "$bench/build.sh" "$tools" || ok=0
fi
if (( ok )); then
    for stage in read write; do
        step "run-$stage" python3 "$bench/run.py" --tools "$tools" --data "$data/dwg" \
            --out "$out" --only "$cases" "$stage" || ok=0
    done
fi

{
    echo "# Ambiente delle aggiunte, lotto $n"
    echo
    echo "Scritto dalla CI (\`bench/batches/ci.sh\`, \`bench/batches/$n.env\`). Casi: \`$cases\`."
    echo
    echo "| Che cosa | Versione |"
    echo "|---|---|"
    echo "| ACadSharp | $(git -C "$tools/src/acadsharp" rev-parse HEAD 2>/dev/null) |"
    echo "| LibreDWG | $("$tools/libredwg/bin/dwg2dxf" --version 2>/dev/null | head -n 1), $(cat "$tools/libredwg/COMMIT" 2>/dev/null) |"
    echo "| dxf-test-file | $(git -C "$data" rev-parse HEAD 2>/dev/null) |"
    echo "| ezdxf | $(python3 -c 'import ezdxf; print(ezdxf.__version__)' 2>&1) |"
} > "$out/ambiente.md"

if (( ok )); then
    "$bench/signature.sh" batch "$n" > "$out/firma.txt"
    echo "Batch $n complete."
    exit 0
fi
echo "Batch $n incomplete: see risultati/aggiunte-$n/log/."
exit 1
