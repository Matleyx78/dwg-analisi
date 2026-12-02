#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
#
# The part of .github/workflows/bench.yml that builds the libraries and runs
# the bench. It always leaves something to commit in risultati/: the results,
# or the cleaned logs of the step that failed. Errors also become annotations
# of the check, readable with the REST API where logs cannot be downloaded.
#
#     bench/ci.sh <tools dir> <data dir> <stage>...
#
# Stages: read and write (bench/run.py, the core), analysis
# (bench/analysis/run.py), experiments (bench/experiments/run.py), dxfdwg
# (bench/dxfdwg/run.py). Exit status 0 only when every stage ran to the
# end; then risultati/firma.txt holds the signature of the core, if it ran,
# and risultati/firma-analisi.txt that of the analysis, if it ran.
set -uo pipefail

tools=$1
data=$2
shift 2
here=$(cd "$(dirname "$0")" && pwd)
root=$(dirname "$here")
out=$root/risultati
logs=$out/log
mkdir -p "$logs"
core=0
analysis=0
experiments=0
dxfdwg=0
for stage in "$@"; do
    case $stage in
        read|write) core=1 ;;
        analysis) analysis=1 ;;
        experiments) experiments=1 ;;
        dxfdwg) dxfdwg=1 ;;
    esac
done
(( core )) && rm -f "$out/firma.txt"
(( analysis )) && rm -f "$out/firma-analisi.txt"
(( experiments )) && rm -f "$out/firma-esperimenti.txt"
(( dxfdwg )) && rm -f "$out/firma-dxf-dwg.txt"

clean() {
    sed -e "s#$root#<repo>#g" -e "s#$HOME#<home>#g" \
        -e "s#${RUNNER_TEMP:-/nonexistent}#<lavoro>#g"
}

# Run a command, keep its cleaned output in risultati/log/<name>.txt and turn
# its last lines into error annotations when it fails.
step() {
    local name=$1
    shift
    echo "== $name"
    "$@" 2>&1 | clean | tee "$logs/$name.txt"
    local status=${PIPESTATUS[0]}
    if (( status != 0 )); then
        tail -n 25 "$logs/$name.txt" | while IFS= read -r line; do
            echo "::error title=$name::$line"
        done
        echo "::error title=$name::exit status $status"
    fi
    return "$status"
}

ok=1
step build "$here/build.sh" "$tools" || ok=0
if (( ok )); then
    for stage in "$@"; do
        if [[ $stage == analysis || $stage == experiments || $stage == dxfdwg ]]; then
            step "run-$stage" python3 "$here/$stage/run.py" --tools "$tools" \
                --data "$data" --out "$out" || ok=0
        else
            step "run-$stage" python3 "$here/run.py" --tools "$tools" --data "$data" \
                --out "$out" "$stage" || ok=0
        fi
    done
fi

{
    echo "# Ambiente dell'ultima esecuzione del banco"
    echo
    echo "Scritto dalla CI (\`bench/ci.sh\`). Versioni fissate in \`bench/versions.env\`."
    echo
    echo "| Che cosa | Versione |"
    echo "|---|---|"
    echo "| Sistema | $(lsb_release -ds 2>/dev/null || uname -sr) |"
    echo "| ACadSharp | $(git -C "$tools/src/acadsharp" rev-parse HEAD 2>/dev/null) |"
    echo "| CSUtilities (sottomodulo di ACadSharp) | $(git -C "$tools/src/acadsharp/src/CSUtilities" rev-parse HEAD 2>/dev/null) |"
    echo "| LibreDWG | $("$tools/libredwg/bin/dwg2dxf" --version 2>/dev/null | head -n 1), $(cat "$tools/libredwg/COMMIT" 2>/dev/null) |"
    echo "| dxf-test-file | $(git -C "$data" rev-parse HEAD 2>/dev/null) |"
    echo "| .NET SDK | $(dotnet --version 2>/dev/null) |"
    echo "| Compilatore C | $(cc --version 2>/dev/null | head -n 1) |"
    echo "| CMake | $(cmake --version 2>/dev/null | head -n 1) |"
    echo "| Python | $(python3 --version 2>&1) |"
    echo "| ezdxf | $(python3 -c 'import ezdxf; print(ezdxf.__version__)' 2>&1) |"
} > "$out/ambiente.md"

if (( ok )); then
    (( core )) && "$here/signature.sh" core > "$out/firma.txt"
    (( analysis )) && "$here/signature.sh" analysis > "$out/firma-analisi.txt"
    (( experiments )) && "$here/signature.sh" experiments > "$out/firma-esperimenti.txt"
    (( dxfdwg )) && "$here/signature.sh" dxfdwg > "$out/firma-dxf-dwg.txt"
    echo "Bench complete."
    exit 0
fi
echo "Bench incomplete: see risultati/log/."
exit 1
