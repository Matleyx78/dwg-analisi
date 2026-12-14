#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
#
# Print a signature of the bench: a hash of the tracked files of one part.
#
#     bench/signature.sh core       readers, writers and comparison of steps 2
#                                   and 3 (risultati/firma.txt)
#     bench/signature.sh analysis   step 5, on the results already in
#                                   risultati/ (risultati/firma-analisi.txt)
#     bench/signature.sh experiments  DWG variants for the second session
#                                   with AutoCAD (risultati/firma-esperimenti.txt)
#     bench/signature.sh dxfdwg     DXF to DWG experiment with the
#                                   placeholders (risultati/firma-dxf-dwg.txt)
#     bench/signature.sh additions  steps 2 and 3 on the test files added
#                                   later (risultati/aggiunte/firma.txt)
#     bench/signature.sh batch <n>  steps 2 and 3 on batch <n> of the test
#                                   files added after those
#                                   (risultati/aggiunte-<n>/firma.txt)
#     bench/signature.sh holes      method of the holes, bit by bit
#                                   comparison of the DWG test files
#                                   (risultati/buchi/firma.txt)
#
# The CI writes each signature with the results of its part; when it is
# unchanged those results are up to date. The two parts are separate because
# running the core again rewrites the DWG files of risultati/scrittura/dwg/,
# and ACadSharp writes different bytes at every run: the outcomes of AutoCAD
# (risultati/autocad/) would no longer belong to the files.
set -euo pipefail
cd "$(dirname "$0")/.."
case ${1:-core} in
    core)
        files=(bench/run.py bench/dxfcmp.py bench/report.py bench/build.sh
               bench/versions.env bench/acadsharp) ;;
    analysis)
        files=(bench/analysis bench/dxfcmp.py bench/versions.env) ;;
    experiments)
        files=(bench/experiments bench/versions.env) ;;
    dxfdwg)
        files=(bench/dxfdwg bench/versions.env) ;;
    additions)
        files=(bench/additions bench/run.py bench/dxfcmp.py bench/report.py
               bench/build.sh bench/versions.env bench/acadsharp) ;;
    batch)
        n=${2:?usage: $0 batch <n>}
        files=(bench/batches/ci.sh "bench/batches/$n.env" bench/run.py
               bench/dxfcmp.py bench/report.py bench/build.sh bench/versions.env
               bench/acadsharp) ;;
    holes)
        files=(bench/holes bench/versions.env) ;;
    *)
        echo "usage: $0 core|analysis|experiments|dxfdwg|additions|batch <n>|holes" >&2
        exit 2 ;;
esac
git ls-files -z "${files[@]}" | sort -z | xargs -0 sha256sum | sha256sum | cut -d ' ' -f 1
