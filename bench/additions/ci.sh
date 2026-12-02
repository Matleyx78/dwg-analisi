#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
#
# Run steps 2 and 3 of the bench (bench/run.py, unchanged) on the test files
# added after the core was fixed, and write the results to
# risultati/aggiunte/. The core results in risultati/ are not touched.
#
#     bench/additions/ci.sh <tools dir> <data dir>
#
# <data dir> is the dwg/ folder of dxf-test-file at
# DXF_TEST_FILE_ADDITIONS_COMMIT (bench/additions/versions.env).
set -uo pipefail

tools=$1
data=$2
here=$(cd "$(dirname "$0")" && pwd)
bench=$(dirname "$here")
root=$(dirname "$bench")
out=$root/risultati/aggiunte
logs=$out/log
cases=$(grep -E '^ADDITIONS_CASES=' "$here/versions.env" | cut -d= -f2-)
rm -rf "$out"
mkdir -p "$logs"

clean() {
    sed -e "s#$root#<repo>#g" -e "s#$HOME#<home>#g" \
        -e "s#${RUNNER_TEMP:-/nonexistent}#<lavoro>#g"
}

step() {
    local name=$1
    shift
    echo "== $name"
    "$@" 2>&1 | clean | tee "$logs/$name.txt"
    local status=${PIPESTATUS[0]}
    if (( status != 0 )); then
        tail -n 25 "$logs/$name.txt" | while IFS= read -r line; do
            echo "::error title=additions-$name::$line"
        done
        echo "::error title=additions-$name::exit status $status"
    fi
    return "$status"
}

ok=1
step build "$bench/build.sh" "$tools" || ok=0
if (( ok )); then
    for stage in read write; do
        step "run-$stage" python3 "$bench/run.py" --tools "$tools" --data "$data" \
            --out "$out" --only "$cases" "$stage" || ok=0
    done
fi

{
    echo "# Ambiente delle aggiunte"
    echo
    echo "Scritto dalla CI (\`bench/additions/ci.sh\`). Casi: \`$cases\`."
    echo
    echo "| Che cosa | Versione |"
    echo "|---|---|"
    echo "| ACadSharp | $(git -C "$tools/src/acadsharp" rev-parse HEAD 2>/dev/null) |"
    echo "| LibreDWG | $("$tools/libredwg/bin/dwg2dxf" --version 2>/dev/null | head -n 1), $(cat "$tools/libredwg/COMMIT" 2>/dev/null) |"
    echo "| dxf-test-file | $(git -C "$data" rev-parse HEAD 2>/dev/null) |"
    echo "| ezdxf | $(python3 -c 'import ezdxf; print(ezdxf.__version__)' 2>&1) |"
} > "$out/ambiente.md"

if (( ok )); then
    "$bench/signature.sh" additions > "$out/firma.txt"
    echo "Additions complete."
    exit 0
fi
echo "Additions incomplete: see risultati/aggiunte/log/."
exit 1
