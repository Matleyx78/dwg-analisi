#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
"""Write the DXF to DWG experiment (after step 6 of tecnigrafo#1082).

    bench/dxfdwg/run.py --tools DIR --data DIR --out risultati

ACadSharp reads the DXF twin of every test drawing and writes it as DWG,
with fixes that differ by variant (Program.cs):

    segnaposto        the placeholders of the plot style dictionary given back
    stili             the same, plus the table and visual styles read from
                      the DWG
    senza-grezzi      stili, without the raw types that Tecnigrafo would omit
                      (ACAD_TABLE, ACIS): only drawings that have them
    senza-annotazioni senza-grezzi, and without LEADER, MULTILEADER, MLINE and
                      WIPEOUT too: only drawings that have any of them

The files go to risultati/dxf-dwg/dwg/<variant>/ with a list for a session
with AutoCAD (elenco.json, elenco.md). A variant is written once: ACadSharp
writes different bytes at every run, and AutoCAD has opened them. When this
part runs again (its signature changed), the variants already in elenco.json
with all their files in place are kept as they are; only new ones are
written.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = "ACAD_TABLE,3DSOLID,REGION,BODY"
VARIANTS = {"segnaposto": ["placeholder"], "stili": ["styles"],
            "senza-grezzi": ["omit", RAW],
            "senza-annotazioni": ["omit", RAW + ",LEADER,MULTILEADER,MLINE,WIPEOUT"]}
VERSIONS = ("2010", "2013", "2018")
# dwg-blocchi has a MINSERT that ACadSharp writes badly (§ 4.4), and
# dwg-versioni-rifiutate is only in versions that are not read.
SKIP = {"dwg-blocchi", "dwg-versioni-rifiutate"}
CASE_RE = re.compile(r"^(dwg-[a-z0-9-]+)-(2010|2013|2018)\.dwg$")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def counts(d: dict) -> str:
    return ", ".join(f"{k} ×{v}" for k, v in sorted(d.items())) if d else "—"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tools", required=True)
    parser.add_argument("--data", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    tools = Path(args.tools).resolve()
    data = Path(args.data).resolve()
    out = Path(args.out).resolve()
    target = out / "dxf-dwg"
    target.mkdir(parents=True, exist_ok=True)
    listing = target / "elenco.json"
    previous = json.loads(listing.read_text(encoding="utf-8")) if listing.exists() else []
    kept = {}
    for e in previous:
        kept.setdefault(e["variant"], []).append(e)
    for variant, entries in list(kept.items()):
        if variant not in VARIANTS or not all(
                (out / e["file"]).exists() and e.get("sha256") == sha256(out / e["file"]) for e in entries):
            del kept[variant]
    for variant in VARIANTS:
        if variant not in kept:
            shutil.rmtree(target / "dwg" / variant, ignore_errors=True)

    build = tools / "dxfdwg"
    subprocess.run(["dotnet", "build", str(HERE / "DxfDwg.csproj"), "-c", "Release",
                    "-nologo", "-v:q", f"-p:ACadSharpDll={tools / 'acadsharp-lib' / 'ACadSharp.dll'}",
                    "-o", str(build)], check=True)
    dll = build / "DxfDwg.dll"

    jobs = []
    for dwg in sorted(data.iterdir()):
        m = CASE_RE.match(dwg.name)
        if not m or m.group(1) in SKIP:
            continue
        dxf = dwg.with_suffix(".dxf")
        if dxf.exists():
            jobs.append((m.group(1), m.group(2), dxf, dwg))

    listed = []
    failed = 0
    work = Path(tempfile.mkdtemp(prefix="dxfdwg-"))
    todo = []
    for variant in VARIANTS:
        if variant in kept:
            listed.extend(kept[variant])
            print(f"{variant}: kept ({len(kept[variant])} files)", flush=True)
        else:
            todo.extend((variant, *job) for job in jobs)
    for variant, case, ver, dxf, dwg in todo:
        dst = target / "dwg" / variant / f"{case}-{ver}.dwg"
        dst.parent.mkdir(parents=True, exist_ok=True)
        report = work / "report.json"
        report.unlink(missing_ok=True)
        proc = subprocess.run(["dotnet", str(dll), *VARIANTS[variant], str(dxf), str(dwg), str(dst),
                               str(report)], capture_output=True, text=True)
        info = json.loads(report.read_text(encoding="utf-8")) if report.exists() else {}
        if info.get("skipped") and proc.returncode == 0:
            continue
        entry = {"file": f"dxf-dwg/dwg/{variant}/{case}-{ver}.dwg", "variant": variant,
                 "case": case, "version": ver, "exit": proc.returncode,
                 "report": {k: v for k, v in info.items() if k != "notifications"},
                 "notifications": len(info.get("notifications", []))}
        if dst.exists() and dst.stat().st_size > 0:
            entry["bytes"] = dst.stat().st_size
            entry["sha256"] = sha256(dst)
        else:
            failed += 1
            print(f"::error::{case}-{ver}: exit {proc.returncode} "
                  f"{info.get('exception', '')} {proc.stderr[-300:]}")
        listed.append(entry)
        print(f"{variant}/{case}-{ver}: exit {proc.returncode}, {entry.get('bytes')} bytes, "
              f"added {info.get('fix', {}).get('added')}", flush=True)
    shutil.rmtree(work, ignore_errors=True)

    (target / "elenco.json").write_text(json.dumps(listed, ensure_ascii=False, indent=1) + "\n",
                                        encoding="utf-8")
    lines = ["# Prova DXF → DWG con ACadSharp\n",
             "Scritto dalla CI (`bench/dxfdwg/run.py`). ACadSharp legge il DXF gemello di "
             "ogni disegno e lo scrive in DWG, con correzioni che dipendono dalla variante. "
             "Senza `dwg-blocchi` (il `MINSERT`) e `dwg-versioni-rifiutate`. Si aprono con "
             "lo stesso script del passo 4; lo stesso elenco, con gli SHA-256, è in "
             "[elenco.json](elenco.json). Una variante, una volta scritta, non si riscrive.\n",
             "- **segnaposto:** il dizionario `ACAD_PLOTSTYLENAME` riceve i segnaposto e il "
             "valore predefinito del DWG originale, con gli stessi nomi e handle "
             "(`docs/analisi.md`, § 4.4);",
             "- **stili:** in più, le voci di `ACAD_TABLESTYLE` e `ACAD_VISUALSTYLE` sono "
             "copie degli oggetti letti dal DWG originale, con gli stessi nomi e handle "
             "(`docs/analisi.md`, § 8);",
             "- **senza-grezzi:** come `stili`, senza le entità dei tipi che Tecnigrafo "
             "lascerebbe grezzi (`ACAD_TABLE`, `3DSOLID`, `REGION`, `BODY`), tolte anche "
             "dai gruppi e dagli ordini di disegno; solo i disegni che le hanno;",
             "- **senza-annotazioni:** come `senza-grezzi`, e senza `LEADER`, `MULTILEADER`, "
             "`MLINE` e `WIPEOUT`; solo i disegni che le hanno.\n",
             "«Mancanti» sono gli oggetti del DWG originale, letto da ACadSharp, che non "
             "ci sono nel documento letto dal DXF: prima e dopo la correzione.\n",
             "| File | Byte | SHA-256 | Aggiunti | Mancanti prima | Mancanti dopo | Note |",
             "|---|---|---|---|---|---|---|"]
    for e in listed:
        r = e["report"]
        fix = r.get("fix", {})
        style_notes = [n for v in r.get("styles", {}).values() for n in v.get("notes", [])]
        notes = "; ".join(fix.get("notes", []) + style_notes
                          + ([r["exception"]] if "exception" in r else []))
        styles = r.get("styles", {})
        replaced = sum(len(v.get("replaced", [])) for v in styles.values())
        if styles:
            notes = (f"{replaced} stili sostituiti" + ("; " + notes if notes else ""))
        omitted = r.get("omitted")
        if omitted:
            notes = (f"omessi {counts(omitted.get('by_type', {}))} (gruppi {omitted.get('from_groups')}, "
                     f"ordini di disegno {omitted.get('from_sortents')})" + ("; " + notes if notes else ""))
        lines.append(f"| `{e['file']}` | {e.get('bytes', '—')} | {e.get('sha256', 'non scritto')} "
                     f"| {', '.join(fix.get('added', [])) or '—'} "
                     f"| {counts(r.get('missing_before', {}))} | {counts(r.get('missing_after', {}))} "
                     f"| {notes} |")
    (target / "elenco.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
