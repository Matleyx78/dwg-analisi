#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
"""Write the DWG variants of the experiments (step 5 of tecnigrafo#1082).

    bench/experiments/run.py --tools DIR --data DIR --out risultati

Each variant changes one thing in a file written by ACadSharp, to tell with
AutoCAD why some written files do not open (docs/analisi.md § 4.3). The
files go to risultati/esperimenti/dwg/<variant>/ with a list for the session
with AutoCAD (elenco.json, elenco.md). They are written once: ACadSharp
writes different bytes at every run, so this stage has its own signature and
runs again only when its code changes.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

CLASS_CASES = ("dwg-vuoto", "dwg-entita-base", "dwg-testi", "dwg-quote")
VERSIONS = ("2010", "2013", "2018")

# variant: (description, what is expected if the hypothesis holds)
VARIANTS = {
    "classi-zero": (
        "ACadSharp da DWG, con le versioni di tutte le classi a 0 (come da DXF)",
        "se le classi a 0 bastano a far rifiutare il file, non si apre"),
    "dxf-classi-originali": (
        "ACadSharp da DXF, con le versioni delle classi prese dal DWG originale",
        "se la causa sono le classi a 0, si apre"),
    "blocchi-nessuna": (
        "ACadSharp da DWG di dwg-blocchi, senza togliere niente (controllo)",
        "non si apre, come nel passo 4"),
    "blocchi-senza-minsert": (
        "ACadSharp da DWG di dwg-blocchi, senza il MINSERT",
        "si apre se la causa è il MINSERT"),
    "blocchi-senza-attributi-multiriga": (
        "ACadSharp da DWG di dwg-blocchi, senza attributi e definizioni su più righe",
        "si apre se la causa sono gli attributi su più righe"),
    "blocchi-senza-attributi": (
        "ACadSharp da DWG di dwg-blocchi, senza nessun ATTRIB negli inserimenti",
        "si apre se la causa sono gli attributi degli inserimenti"),
    "blocchi-senza-annidati": (
        "ACadSharp da DWG di dwg-blocchi, senza inserimenti dentro altri blocchi",
        "si apre se la causa sono i blocchi annidati"),
}
BLOCK_VARIANTS = {
    "blocchi-nessuna": "none",
    "blocchi-senza-minsert": "no-minsert",
    "blocchi-senza-attributi-multiriga": "no-multiline-attributes",
    "blocchi-senza-attributi": "no-attributes",
    "blocchi-senza-annidati": "no-nested-inserts",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tools", required=True)
    parser.add_argument("--data", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    tools = Path(args.tools).resolve()
    data = Path(args.data).resolve()
    out = Path(args.out).resolve()
    target = out / "esperimenti"
    shutil.rmtree(target, ignore_errors=True)
    target.mkdir(parents=True)

    build = tools / "experiments"
    subprocess.run(["dotnet", "build", str(HERE / "Experiments.csproj"), "-c", "Release",
                    "-nologo", "-v:q", f"-p:ACadSharpDll={tools / 'acadsharp-lib' / 'ACadSharp.dll'}",
                    "-o", str(build)], check=True)
    dll = build / "Experiments.dll"

    jobs = []
    for case in CLASS_CASES:
        for ver in VERSIONS:
            dwg = data / f"{case}-{ver}.dwg"
            dxf = data / f"{case}-{ver}.dxf"
            jobs.append(("classi-zero", case, ver, ["classes-zero", str(dwg)]))
            jobs.append(("dxf-classi-originali", case, ver, ["classes-from", str(dxf), str(dwg)]))
    for ver in VERSIONS:
        dwg = data / f"dwg-blocchi-{ver}.dwg"
        for variant, arg in BLOCK_VARIANTS.items():
            jobs.append((variant, "dwg-blocchi", ver, ["blocks", arg, str(dwg)]))

    listed = []
    failed = 0
    work = Path(tempfile.mkdtemp(prefix="experiments-"))
    for variant, case, ver, cmd in jobs:
        dst = target / "dwg" / variant / f"{case}-{ver}.dwg"
        dst.parent.mkdir(parents=True, exist_ok=True)
        report = work / "report.json"
        proc = subprocess.run(["dotnet", str(dll)] + cmd + [str(dst), str(report)],
                              capture_output=True, text=True)
        info = json.loads(report.read_text(encoding="utf-8")) if report.exists() else {}
        entry = {"file": f"esperimenti/dwg/{variant}/{case}-{ver}.dwg", "variant": variant,
                 "case": case, "version": ver, "exit": proc.returncode,
                 "report": {k: v for k, v in info.items() if k != "notifications"},
                 "notifications": len(info.get("notifications", []))}
        if dst.exists() and dst.stat().st_size > 0:
            entry["bytes"] = dst.stat().st_size
            entry["sha256"] = sha256(dst)
        else:
            failed += 1
            print(f"::error::{variant} {case}-{ver}: exit {proc.returncode} "
                  f"{info.get('exception', '')} {proc.stderr[-300:]}")
        listed.append(entry)
        print(f"{variant:36} {case}-{ver}: exit {proc.returncode}, {entry.get('bytes')} bytes",
              flush=True)
    shutil.rmtree(work, ignore_errors=True)

    (target / "elenco.json").write_text(json.dumps(listed, ensure_ascii=False, indent=1) + "\n",
                                        encoding="utf-8")
    lines = ["# Esperimenti: varianti dei DWG scritti da ACadSharp\n",
             "Scritto dalla CI (`bench/experiments/run.py`), per il secondo giro con "
             "AutoCAD (`docs/analisi.md`, § 4.3). Ogni variante cambia una cosa sola "
             "rispetto a un file del passo 3; si aprono con lo stesso script del "
             "passo 4 (apertura, `AUDIT` senza correggere, DXF 2018). Lo stesso "
             "elenco, con gli SHA-256, è in [elenco.json](elenco.json).\n",
             "| Variante | Che cosa | Se l'ipotesi è giusta |", "|---|---|---|"]
    for variant, (what, expected) in VARIANTS.items():
        lines.append(f"| `{variant}` | {what} | {expected} |")
    lines += ["", "| File | Byte | SHA-256 | Tolti |", "|---|---|---|---|"]
    for e in listed:
        removed = e["report"].get("removed")
        removed = ", ".join(f"{k} ×{v}" for k, v in removed.items()) if removed else ""
        lines.append(f"| `{e['file']}` | {e.get('bytes', '—')} | {e.get('sha256', 'non scritto')} "
                     f"| {removed} |")
    (target / "elenco.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
