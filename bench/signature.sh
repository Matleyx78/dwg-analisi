#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
#
# Print the signature of the bench: a hash of every tracked file of bench/
# and .github/workflows/. The CI writes it to risultati/firma.txt with the
# results; when it is unchanged the results are up to date.
set -euo pipefail
cd "$(dirname "$0")/.."
git ls-files -z bench .github/workflows | sort -z \
    | xargs -0 sha256sum | sha256sum | cut -d ' ' -f 1
