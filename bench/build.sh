#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
#
# Fetch ACadSharp and LibreDWG at the commits pinned in bench/versions.env and
# build them, together with the ACadSharp driver of the bench.
#
#     bench/build.sh [tools dir]     (default: ~/.cache/dwg-bench)
#
# Afterwards:
#     <tools>/dwgbench/DwgBench.dll      the ACadSharp driver (dotnet)
#     <tools>/libredwg/bin/dwg2dxf ...   the LibreDWG programs
set -euo pipefail

here=$(cd "$(dirname "$0")" && pwd)
tools=${1:-$HOME/.cache/dwg-bench}
mkdir -p "$tools/src"
set -a
# shellcheck source=versions.env
source "$here/versions.env"
set +a

# Check out a pinned commit of a repository into a directory.
fetch_commit() {
    local url=$1 commit=$2 dir=$3
    if [[ ! -d $dir/.git ]]; then
        git init -q "$dir"
        git -C "$dir" remote add origin "$url"
    fi
    git -C "$dir" fetch -q --depth 1 origin "$commit"
    git -C "$dir" checkout -q --force FETCH_HEAD
    if [[ $(git -C "$dir" rev-parse HEAD) != "$commit" ]]; then
        echo "::error::$url is not at $commit" >&2
        exit 1
    fi
}

echo "== ACadSharp $ACADSHARP_COMMIT"
fetch_commit "$ACADSHARP_REPO" "$ACADSHARP_COMMIT" "$tools/src/acadsharp"
git -C "$tools/src/acadsharp" submodule update -q --init
dotnet build "$tools/src/acadsharp/src/ACadSharp/ACadSharp.csproj" \
    -c Release -f net8.0 -nologo -v:q \
    -p:GeneratePackageOnBuild=false -p:TreatWarningsAsErrors=false \
    -o "$tools/acadsharp-lib"
dotnet build "$here/acadsharp/DwgBench.csproj" -c Release -nologo -v:q \
    -p:ACadSharpDll="$tools/acadsharp-lib/ACadSharp.dll" \
    -o "$tools/dwgbench"

echo "== LibreDWG $LIBREDWG_TAG ($LIBREDWG_COMMIT)"
if [[ -x $tools/libredwg/bin/dwg2dxf && -f $tools/libredwg/COMMIT \
      && $(cat "$tools/libredwg/COMMIT") == "$LIBREDWG_COMMIT" ]]; then
    echo "cached"
else
    fetch_commit "$LIBREDWG_REPO" "$LIBREDWG_COMMIT" "$tools/src/libredwg"
    git -C "$tools/src/libredwg" submodule update -q --init --depth 1
    rm -rf "$tools/build-libredwg" "$tools/libredwg"
    # From the source directory: CMakeLists.txt takes the version from
    # "git describe" in the current directory.
    (cd "$tools/src/libredwg" && cmake -S . -B "$tools/build-libredwg" \
        -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED_LIBS=OFF \
        -DENABLE_LTO=OFF -DDISABLE_WERROR=ON > /dev/null)
    programs=(dwgread dwg2dxf dwgrewrite dxf2dwg dxfwrite)
    cmake --build "$tools/build-libredwg" -j "$(nproc)" \
        --target "${programs[@]}" > /dev/null
    mkdir -p "$tools/libredwg/bin"
    for p in "${programs[@]}"; do
        cp "$tools/build-libredwg/$p" "$tools/libredwg/bin/"
    done
    echo "$LIBREDWG_COMMIT" > "$tools/libredwg/COMMIT"
fi
"$tools/libredwg/bin/dwg2dxf" --version | head -n 1
