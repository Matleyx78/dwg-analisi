#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
"""Step 5 of tecnigrafo#1082: the table by object type and the code counts.

    bench/analysis/run.py --tools DIR --data DIR --out risultati

It reads what the bench and the session with AutoCAD already left in
risultati/ and does not run the readers or the writers of the bench again:
the DWG files written by ACadSharp change bytes at every run, and the
outcomes of AutoCAD (risultati/autocad/) belong to the files in the
repository. Its own steps:

1. the DXF 2018 that AutoCAD saved from each written DWG, compared by handle
   with the DXF 2018 that AutoCAD saved from the original (and, for the 2018
   originals, the AutoCAD twin with its DXF resaved: how much a resave
   changes by itself);
2. the references to missing handles in the written files, as LibreDWG
   reads them (dwg2dxf), compared with the originals;
3. the table by object type, from the results of steps 2, 3 and 4;
4. the lines of code of the two libraries (bench/analysis/loc.py).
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
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))

import loc as codecount  # noqa: E402
import dxfcmp  # noqa: E402

VERSIONS = ("2010", "2013", "2018")
LIBS = ("acadsharp", "libredwg")
SOURCES = ("dwg", "dxf")
NAMES = {"acadsharp": "ACadSharp", "libredwg": "LibreDWG", "autocad": "AutoCAD"}
POINTER_CODES = frozenset(list(range(330, 370)) + list(range(390, 400)) + [480, 481])

# What Tecnigrafo does with each type today (io/src/dxf_*.cpp and
# dxf_skeleton.cpp at the time of the analysis): "gestito" types become
# entities or tables of the document, "struttura" types are written by the
# skeleton of the DXF writer, everything else is kept as raw data (D2).
MANAGED = {
    "LINE", "ARC", "CIRCLE", "ELLIPSE", "LWPOLYLINE", "TEXT", "MTEXT", "SOLID",
    "HATCH", "INSERT", "ATTDEF", "ATTRIB", "DIMENSION", "LAYER", "LTYPE",
    "STYLE", "DIMSTYLE", "BLOCK_RECORD", "VPORT", "APPID", "BLOCK", "ENDBLK",
    "SEQEND", "HEADER",
}
STRUCTURE = {"TABLE", "DICTIONARY", "LAYOUT", "VIEW", "UCS"}
PARTIAL = {"DIMENSION": "in parte (lineari, raggio, diametro)",
           "HEADER": "in parte"}


def tecnigrafo(t: str) -> str:
    if t in PARTIAL:
        return "gestito " + PARTIAL[t]
    if t in MANAGED:
        return "gestito"
    if t in STRUCTURE:
        return "struttura"
    return "conserva"


CATEGORY_ORDER = ("Intestazione", "Entità", "Blocchi", "Tabelle", "Oggetti")


def category(t: str, sections: set) -> str:
    if t == "HEADER":
        return "Intestazione"
    if t in ("BLOCK", "ENDBLK"):
        return "Blocchi"
    if "TABLES" in sections:
        return "Tabelle"
    if "OBJECTS" in sections:
        return "Oggetti"
    return "Entità"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"]
    for row in rows:
        out.append("| " + " | ".join(str(c).replace("|", "\\|").replace("\n", " ")
                                     for c in row) + " |")
    return "\n".join(out) + "\n"


# --- 1. AutoCAD DXF: written file against the original -------------------

def not_in_source(summary, details, base, cand, source):
    """Same rule as bench/run.py: from a DXF source, objects that AutoCAD
    wrote with other handles are neither lost nor extra."""
    for handle, (status, _keys) in details.items():
        if status == "missing" and handle not in source.objects:
            row = summary["by_type"][base.objects[handle][0]]
            row["missing"] -= 1
            row["not_in_source"] = row.get("not_in_source", 0) + 1
            summary["totals"]["missing"] -= 1
            summary["totals"]["not_in_source"] = summary["totals"].get("not_in_source", 0) + 1
    from_source = [h for h in cand.objects if h not in base.objects and h in source.objects]
    summary["totals"]["extra"] -= len(from_source)
    summary["totals"]["from_source"] = len(from_source)


def acad_task(job):
    key, ref_path, cand_path, source_path, tolerance = job
    dxfcmp.TOLERANCE = tolerance
    ref = dxfcmp.Dxf(ref_path)
    cand = dxfcmp.Dxf(cand_path)
    summary, details = dxfcmp.compare(ref, cand)
    if source_path:
        not_in_source(summary, details, ref, cand, dxfcmp.Dxf(source_path))
    return key, {k: summary[k] for k in ("totals", "by_type", "extra_by_type",
                                         "header", "header_examples", "classes")}


def acad_compare(out: Path, data: Path, esiti, tolerance, jobs):
    tasks = []
    for e in esiti:
        if not e.get("dxf"):
            continue
        case, ver = e["disegno"], e["versione"]
        ref = out / "autocad" / "dxf" / "originali" / f"{case}-{ver}.dxf"
        cand = out / e["dxf"]
        if e["scrittore"] == "autocad":
            # Calibration: the twin of the original against the AutoCAD resave,
            # where they are in the same version.
            if ver == "2018":
                tasks.append((("autocad", "originale", case, ver), str(data / f"{case}-{ver}.dxf"),
                              str(cand), None, tolerance))
            continue
        if not ref.exists():
            continue
        source = str(data / f"{case}-{ver}.dxf") if e["fonte"] == "dxf" else None
        tasks.append(((e["scrittore"], e["fonte"], case, ver), str(ref), str(cand), source,
                      tolerance))
    results = {}
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for key, res in pool.map(acad_task, tasks):
            results[key] = res
    return results


# --- 2. References to missing handles -----------------------------------

def dangling(dxf: dxfcmp.Dxf):
    out = set()
    for handle, (otype, _section, tags) in dxf.objects.items():
        for code, value in tags:
            if code in POINTER_CODES:
                target = dxfcmp.norm_handle(value)
                if target != "0" and target not in dxf.objects:
                    out.add((handle, otype, code, target))
    return out


def dangling_task(job):
    key, dwg, tools = job
    work = Path(tempfile.mkdtemp(prefix="dangling-"))
    out = work / "out.dxf"
    try:
        proc = subprocess.run([str(Path(tools) / "libredwg" / "bin" / "dwg2dxf"), "-y", "-o",
                               str(out), str(dwg)], capture_output=True, timeout=600)
        if not out.exists() or out.stat().st_size == 0:
            return key, {"error": f"dwg2dxf exit {proc.returncode}, no DXF"}
        dxf = dxfcmp.Dxf(out)
        refs = dangling(dxf)
        types = {h: o[0] for h, o in dxf.objects.items()}
        return key, {"refs": sorted(refs), "types": types}
    except subprocess.TimeoutExpired:
        return key, {"error": "dwg2dxf timeout"}
    finally:
        shutil.rmtree(work, ignore_errors=True)


def dangling_compare(out: Path, data: Path, writes, tools, jobs):
    tasks = []
    for case, ver in sorted({(w["case"], w["version"]) for w in writes}):
        tasks.append((("autocad", "originale", case, ver), str(data / f"{case}-{ver}.dwg"), tools))
    for w in writes:
        tasks.append(((w["writer"], w["source"], w["case"], w["version"]),
                      str(out / w["path"]), tools))
    raw = {}
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for key, res in pool.map(dangling_task, tasks):
            raw[key] = res
    results = {}
    for key, res in raw.items():
        if key[0] == "autocad":
            continue
        base = raw.get(("autocad", "originale", key[2], key[3]), {})
        if "error" in res or "error" in base:
            results[key] = {"error": res.get("error") or base.get("error")}
            continue
        base_refs = {tuple(x) for x in base["refs"]}
        new = [tuple(x) for x in res["refs"] if tuple(x) not in base_refs]
        by = Counter()
        examples = []
        for handle, otype, code, target in new:
            target_type = base["types"].get(target, "?")
            by[f"{otype} {code} → {target_type}"] += 1
            if len(examples) < 10:
                examples.append([handle, otype, code, target, target_type])
        results[key] = {"new": len(new), "base": len(base_refs),
                        "by": dict(by.most_common()), "examples": examples}
    return results


# --- 2b. Structure: classes and file header -----------------------------

def structure_task(job):
    key, dwg, tools = job
    work = Path(tempfile.mkdtemp(prefix="structure-"))
    out = work / "out.json"
    try:
        subprocess.run([str(Path(tools) / "libredwg" / "bin" / "dwgread"), "-O", "JSON", "-o",
                        str(out), str(dwg)], capture_output=True, timeout=600)
        if not out.exists() or out.stat().st_size == 0:
            return key, {"error": "dwgread: no JSON"}
        d = json.loads(out.read_text(encoding="utf-8", errors="replace"))
        classes = [[c.get("dxfname"), c.get("dwg_version"), c.get("maint_version"),
                    c.get("proxyflag")] for c in d.get("CLASSES", [])]
        objects = Counter((o.get("object") or o.get("entity") or "?") for o in d.get("OBJECTS", []))
        return key, {"maint": (d.get("FILEHEADER") or {}).get("maint_version"),
                     "classes": classes, "objects": dict(objects)}
    except (subprocess.TimeoutExpired, ValueError) as ex:
        return key, {"error": f"{type(ex).__name__}"}
    finally:
        shutil.rmtree(work, ignore_errors=True)


def structure_compare(out: Path, data: Path, writes, tools, jobs):
    tasks = []
    for case, ver in sorted({(w["case"], w["version"]) for w in writes}):
        tasks.append((("autocad", "originale", case, ver), str(data / f"{case}-{ver}.dwg"), tools))
    for w in writes:
        tasks.append(((w["writer"], w["source"], w["case"], w["version"]),
                      str(out / w["path"]), tools))
    raw = {}
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for key, res in pool.map(structure_task, tasks):
            raw[key] = res
    results = {}
    for key, res in raw.items():
        base = raw.get(("autocad", "originale", key[2], key[3]), {})
        if "error" in res or "error" in base:
            results[key] = {"error": res.get("error") or base.get("error")}
            continue
        names = {c[0] for c in res["classes"]}
        base_names = {c[0] for c in base["classes"]}
        base_ver = {c[0]: (c[1], c[2]) for c in base["classes"]}
        changed = sorted(c[0] for c in res["classes"]
                         if c[0] in base_ver and (c[1], c[2]) != base_ver[c[0]])
        lost_types = sorted(t for t, n in base["objects"].items()
                            if res["objects"].get(t, 0) < n)
        results[key] = {
            "maint": res["maint"], "base_maint": base["maint"],
            "classes": len(res["classes"]), "base_classes": len(base["classes"]),
            "classes_v0": sum(1 for c in res["classes"] if not c[1]),
            "classes_missing": sorted(base_names - names),
            "classes_extra": sorted(names - base_names),
            "classes_version_changed": changed,
            "objects": sum(res["objects"].values()), "base_objects": sum(base["objects"].values()),
            "types_fewer": lost_types,
        }
    return results


def write_structure(target: Path, res, esiti):
    opened = {(e["scrittore"], e["fonte"], e["disegno"], e["versione"]): e.get("aperto")
              for e in esiti}
    text = ["# Struttura dei file riscritti: classi e intestazione del file\n",
            "Scritto dalla CI. LibreDWG (`dwgread -O JSON`) legge ogni DWG riscritto "
            "e il suo originale: versione di manutenzione nell'intestazione del file, "
            "classi (quante, quante con versione 0, quali mancano o si aggiungono, "
            "quali cambiano versione), oggetti e tipi con meno oggetti "
            "dell'originale. Accanto, se AutoCAD LT 2026 l'ha aperto (passo 4).\n"]
    rows = []
    for (w, s, case, ver), r in sorted(res.items()):
        if w == "autocad":
            continue
        aperto = {True: "sì", False: "no"}.get(opened.get((w, s, case, ver)), "?")
        if "error" in r:
            rows.append([case, ver, NAMES[w], s.upper(), aperto, r["error"], "", "", "", "", ""])
            continue
        rows.append([case, ver, NAMES[w], s.upper(), aperto, f"{r['maint']} ({r['base_maint']})",
                     f"{r['classes']} ({r['base_classes']})", r["classes_v0"],
                     ", ".join(r["classes_missing"]) + (" / +" + ", ".join(r["classes_extra"])
                                                         if r["classes_extra"] else ""),
                     len(r["classes_version_changed"]),
                     f"{r['objects']} ({r['base_objects']}); " + ", ".join(r["types_fewer"][:8])])
    text.append(table(["Disegno", "Versione", "Scrittore", "Da", "Aperto", "Manutenzione (orig.)",
                       "Classi (orig.)", "Classi con versione 0", "Classi mancanti / in più",
                       "Classi con versione cambiata", "Oggetti (orig.); tipi con meno oggetti"],
                      rows))
    agg = defaultdict(Counter)
    for (w, s, case, ver), r in res.items():
        if w == "autocad" or "error" in r:
            continue
        k = (w, s)
        agg[k]["file"] += 1
        agg[k]["aperti"] += 1 if opened.get((w, s, case, ver)) else 0
        agg[k]["v0"] += 1 if r["classes_v0"] else 0
        agg[k]["all_v0"] += 1 if r["classes_v0"] == r["classes"] else 0
        agg[k]["missing"] += 1 if r["classes_missing"] else 0
        agg[k]["changed"] += 1 if r["classes_version_changed"] else 0
    text.append("\n" + table(["Scrittore", "Da", "File", "Aperti", "Con classi a versione 0",
                              "Tutte le classi a versione 0", "Con classi mancanti",
                              "Con classi a versione cambiata"],
                             [[NAMES[w], s.upper(), c["file"], c["aperti"], c["v0"], c["all_v0"],
                               c["missing"], c["changed"]] for (w, s), c in sorted(agg.items())]))
    (target / "struttura.md").write_text("\n".join(text) + "\n", encoding="utf-8")
    (target / "struttura.json").write_text(json.dumps(
        [{"writer": k[0], "source": k[1], "case": k[2], "version": k[3], **v}
         for k, v in sorted(res.items()) if k[0] != "autocad"], ensure_ascii=False, indent=1)
        + "\n", encoding="utf-8")


# --- 3. Table by type ---------------------------------------------------

AUDIT_ITEM = re.compile(r"^(AcDb\w+)\(([0-9A-Fa-f]+)\)\s+\S")
AUDIT_RECORD = re.compile(r"^(AcDb\w+TableRecord):")
AUDIT_VAR = re.compile(r"^\s*[A-Z][A-Z0-9_]{2,}\s+\S")
CLASS_TYPES = {"AcDbDimStyleTableRecord": "DIMSTYLE", "AcDbLayerTableRecord": "LAYER",
               "AcDbTextStyleTableRecord": "STYLE", "AcDbLinetypeTableRecord": "LTYPE",
               "AcDbBlockTableRecord": "BLOCK_RECORD"}


def audit_types(lines, twin: dxfcmp.Dxf | None):
    """Errors of AUDIT by type: an error line with a handle goes to the type
    of that handle in the twin; variable lines go to the header, or to the
    table record named right after them; "Dim Block" to DIMENSION."""
    out = Counter()
    pending = 0
    for line in lines:
        m = AUDIT_ITEM.match(line)
        if m:
            handle = dxfcmp.norm_handle(m.group(2))
            if "was not repaired" in line:
                continue
            otype = (twin.objects.get(handle, ("?",))[0] if twin else None) or "?"
            out[otype] += 1
            continue
        m = AUDIT_RECORD.match(line.strip())
        if m:
            out[CLASS_TYPES.get(m.group(1), m.group(1))] += pending
            pending = 0
            continue
        if line.strip().startswith("Dim Block"):
            out["DIMENSION"] += 1
            continue
        if "auditing header variables" in line:
            out["HEADER"] += pending
            pending = 0
            continue
        if AUDIT_VAR.match(line) and "was not repaired" not in line:
            pending += 1
    if pending:
        out["?"] += pending
    return out


def merge_versions(cells: dict) -> str:
    """One text for the three versions, split only where they differ."""
    values = [cells.get(v) for v in VERSIONS]
    present = [(v, c) for v, c in zip(VERSIONS, values) if c is not None]
    if not present:
        return "—"
    if len({c for _, c in present}) == 1:
        return present[0][1]
    groups = defaultdict(list)
    for v, c in present:
        groups[c].append(v)
    return " · ".join(f"{', '.join(vs)}: {c}" for c, vs in
                      sorted(groups.items(), key=lambda x: x[1][0]))


def read_cell(cov: Counter, dwg: Counter):
    n = cov["autocad"] - cov["not_in_dwg"]
    if cov["autocad"] == 0:
        return None
    if n <= 0:
        return "non nel DWG"
    unknown = cov["unknown"]
    absent = cov["absent"]
    diff = dwg["dwg"]
    if absent == n:
        return "perso"
    if unknown == n:
        return "sconosciuto"
    parts = []
    if diff:
        parts.append(f"diff. {diff}/{n}")
    if unknown:
        parts.append(f"sconosc. {unknown}/{n}")
    if absent:
        parts.append(f"persi {absent}/{n}")
    if not parts:
        return "bene" + (" (bit avanzati)" if cov["partial"] else "")
    return ", ".join(parts)


def compare_cell(c: Counter):
    n = c["autocad"] - c["not_in_source"]
    if c["autocad"] == 0:
        return None
    if n <= 0:
        return "non nella fonte"
    bad = c["different"] + c["type"]
    lost = c["missing"]
    if lost == n:
        return "perso"
    parts = []
    if bad:
        parts.append(f"diff. {bad}/{n}")
    if lost:
        parts.append(f"persi {lost}/{n}")
    return ", ".join(parts) if parts else "bene"


def header_cell(c: Counter):
    if not c["total"]:
        return None
    parts = []
    if c["different"]:
        parts.append(f"{c['different']} diverse")
    if c["missing"]:
        parts.append(f"{c['missing']} assenti")
    return (", ".join(parts) + f" su {c['total']}") if parts else f"bene ({c['total']})"


def header_counts(h) -> Counter:
    c = Counter()
    if not h:
        return c
    c["different"] = len(h.get("close", [])) + len(h.get("superset", [])) + len(h.get("different", []))
    c["missing"] = len(h.get("missing", []))
    c["total"] = h.get("equal", 0) + c["different"] + c["missing"]
    return c


def build_table(out: Path, data: Path, esiti, acad, dangling_res):
    # Types present in the twins, with their sections and counts.
    twins = {}
    types = defaultdict(set)
    counts = defaultdict(Counter)    # type -> version -> objects
    for path in sorted(data.glob("*.dxf")):
        m = re.match(r"(.+)-(\d{4})\.dxf$", path.name)
        if not m or m.group(2) not in VERSIONS:
            continue
        dxf = dxfcmp.Dxf(path)
        twins[(m.group(1), m.group(2))] = dxf
        for otype, section, _ in dxf.objects.values():
            types[otype].add(section)
            counts[otype][m.group(2)] += 1
    files_with = defaultdict(set)    # type -> {(case, ver)}
    for key, dxf in twins.items():
        for t in dxf.types():
            files_with[t].add(key)

    # Step 2: reading.
    read = defaultdict(lambda: defaultdict(lambda: [Counter(), Counter()]))
    read_codes = defaultdict(lambda: defaultdict(Counter))
    read_header = defaultdict(lambda: defaultdict(Counter))
    for lib in LIBS:
        for path in sorted((out / "lettura" / "dettagli" / lib).glob("*.json")):
            d = load_json(path)
            ver = d["version"]
            if ver not in VERSIONS:
                continue
            for t, row in ((d.get("coverage") or {}).get("by_type") or {}).items():
                read[(lib, t)][ver][0].update({k: v for k, v in row.items() if isinstance(v, int)})
            for t, row in ((d.get("dwg") or {}).get("by_type") or {}).items():
                read[(lib, t)][ver][1].update({k: v for k, v in row.items() if isinstance(v, int)})
                read_codes[lib][t].update(row.get("codes", {}))
            read_header[lib][ver].update(header_counts((d.get("compare") or {}).get("header")))

    # Step 3: writing, as both libraries read the written file back.
    write = defaultdict(lambda: defaultdict(lambda: defaultdict(Counter)))
    write_codes = defaultdict(lambda: defaultdict(Counter))
    write_header = defaultdict(lambda: defaultdict(Counter))
    reread_failed = defaultdict(list)
    writes = []
    for w in LIBS:
        for s in SOURCES:
            for path in sorted((out / "scrittura" / "dettagli" / f"{w}-da-{s}").glob("*.json")):
                d = load_json(path)
                writes.append(d)
                ver = d["version"]
                for reader in LIBS:
                    r = (d.get("reread") or {}).get(reader) or {}
                    comp = r.get("compare")
                    run = r.get("run") or {}
                    if not comp or "read_exception" in run or "dxf_exception" in run:
                        reread_failed[(w, s)].append(f"{d['case']}-{ver} ({NAMES[reader]})")
                    if not comp:
                        continue
                    for t, row in comp["by_type"].items():
                        write[(w, s, t)][ver][reader].update(
                            {k: v for k, v in row.items() if isinstance(v, int)})
                        write_codes[(w, s)][t].update(row.get("codes", {}))
                    if reader == "libredwg":
                        write_header[(w, s)][ver].update(header_counts(comp.get("header")))

    # Step 4: AutoCAD.
    by_key = {(e["scrittore"], e["fonte"], e["disegno"], e["versione"]): e for e in esiti}
    audit = defaultdict(lambda: defaultdict(Counter))      # (w,s) -> ver -> type
    not_open = defaultdict(lambda: defaultdict(set))       # (w,s) -> ver -> {case}
    all_files = defaultdict(lambda: defaultdict(set))
    sha_bad = []
    for e in esiti:
        if e["scrittore"] == "autocad":
            continue
        w, s, case, ver = e["scrittore"], e["fonte"], e["disegno"], e["versione"]
        path = out / e["file"]
        if path.exists() and sha256(path) != e["sha256"]:
            sha_bad.append(e["file"])
        all_files[(w, s)][ver].add(case)
        if not e.get("aperto"):
            not_open[(w, s)][ver].add(case)
        elif e.get("audit_righe"):
            audit[(w, s)][ver].update(audit_types(e["audit_righe"], twins.get((case, ver))))
    acad_types = defaultdict(lambda: defaultdict(Counter))  # (w,s,t) -> ver
    acad_codes = defaultdict(lambda: defaultdict(Counter))
    acad_header = defaultdict(lambda: defaultdict(Counter))
    for (w, s, case, ver), res in acad.items():
        if w == "autocad":
            continue
        for t, row in res["by_type"].items():
            acad_types[(w, s, t)][ver].update({k: v for k, v in row.items() if isinstance(v, int)})
            acad_codes[(w, s)][t].update(row.get("codes", {}))
        acad_header[(w, s)][ver].update(header_counts(res.get("header")))

    def acad_cell(w, s, t, ver):
        files = all_files[(w, s)][ver]
        if not files:
            return None
        closed = not_open[(w, s)][ver]
        with_t = {c for (c, v) in files_with.get(t, set()) if v == ver} if t != "HEADER" \
            else set(files)
        if not with_t and t != "HEADER":
            return None
        if closed >= files:
            return "nessun file si apre"
        parts = []
        if t == "HEADER":
            cell = header_cell(acad_header[(w, s)][ver])
        else:
            cell = compare_cell(acad_types[(w, s, t)][ver])
        if cell:
            parts.append(cell)
        if audit[(w, s)][ver][t]:
            parts.append(f"AUDIT {audit[(w, s)][ver][t]}")
        shut = len(closed & with_t)
        if shut and (t == "HEADER" or len(with_t) < len(files)):
            # Types in every drawing say nothing about the files that fail.
            parts.append(f"in {shut}/{len(with_t)} file non aperti")
        return ", ".join(parts) if parts else None

    rows = []
    json_rows = []
    all_types = sorted(types) + ["HEADER"]
    for t in all_types:
        cat = category(t, types.get(t, set()))
        n = {v: counts[t][v] for v in VERSIONS if counts[t][v]}
        if t == "HEADER":
            objects = "—"
        elif len(set(n.values())) == 1:
            objects = str(next(iter(n.values())))
        else:
            objects = "/".join(str(counts[t][v]) for v in VERSIONS)
        cells = {}
        for lib in LIBS:
            if t == "HEADER":
                cells[f"read-{lib}"] = merge_versions(
                    {v: header_cell(read_header[lib][v]) for v in VERSIONS})
            else:
                cells[f"read-{lib}"] = merge_versions(
                    {v: read_cell(read[(lib, t)][v][0], read[(lib, t)][v][1])
                     for v in VERSIONS if read[(lib, t)][v][0]["autocad"]})
        for w in LIBS:
            for s in SOURCES:
                per_ver = {}
                for v in VERSIONS:
                    if t == "HEADER":
                        per_ver[v] = header_cell(write_header[(w, s)][v])
                        continue
                    readers = write[(w, s, t)][v]
                    best = None
                    worst = -1.0
                    for reader in LIBS:
                        c = readers[reader]
                        n_obj = c["autocad"] - c["not_in_source"]
                        if c["autocad"] == 0:
                            continue
                        bad = (c["different"] + c["type"] + c["missing"]) / max(1, n_obj)
                        if bad > worst:
                            worst, best = bad, c
                    if best is not None:
                        per_ver[v] = compare_cell(best)
                cells[f"write-{w}-{s}"] = merge_versions(per_ver)
                cells[f"acad-{w}-{s}"] = merge_versions(
                    {v: acad_cell(w, s, t, v) for v in VERSIONS})
        rows.append((CATEGORY_ORDER.index(cat), 0 if tecnigrafo(t).startswith("gestito") else
                     (1 if tecnigrafo(t) == "struttura" else 2), t, cat, objects, cells))
        json_rows.append({"type": t, "category": cat, "tecnigrafo": tecnigrafo(t),
                          "objects": {v: counts[t][v] for v in VERSIONS}, **cells})
    rows.sort()
    return {"rows": rows, "json": json_rows, "read_codes": read_codes,
            "write_codes": write_codes, "acad_codes": acad_codes, "audit": audit,
            "not_open": not_open, "reread_failed": reread_failed, "sha_bad": sha_bad,
            "writes": writes}


def codes_text(counter: Counter, n=4):
    parts = []
    for key, value in counter.most_common(n):
        code, kind = key.split(":")
        kind = {"missing": "manca", "extra": "in più", "different": "diverso",
                "close": "quasi", "count": "numero", "type": "tipo"}.get(kind, kind)
        parts.append(f"{code} {kind} ×{value}")
    return ", ".join(parts)


def write_table(target: Path, t, acad, acad_cal, dangling_res):
    head = ["Tipo", "Categoria", "Tecnigrafo", "Oggetti", "Legge ACadSharp", "Legge LibreDWG",
            "Scrive ACadSharp da DWG", "Scrive ACadSharp da DXF", "Scrive LibreDWG da DWG",
            "Scrive LibreDWG da DXF", "AutoCAD: ACadSharp da DWG", "AutoCAD: LibreDWG da DWG",
            "AutoCAD: LibreDWG da DXF"]
    rows = []
    for _o, _m, typ, cat, objects, c in t["rows"]:
        rows.append([f"`{typ}`", cat, tecnigrafo(typ), objects, c["read-acadsharp"],
                     c["read-libredwg"], c["write-acadsharp-dwg"], c["write-acadsharp-dxf"],
                     c["write-libredwg-dwg"], c["write-libredwg-dxf"], c["acad-acadsharp-dwg"],
                     c["acad-libredwg-dwg"], c["acad-libredwg-dxf"]])
    text = [
        "# Tabella per tipo di oggetto\n",
        "Scritta dalla CI (`bench/analysis/run.py`) dai risultati dei passi 2, 3 e 4. "
        "Una riga per ogni tipo dei DXF gemelli 2010, 2013 e 2018 di dxf-test-file, "
        "più l'intestazione. Quando le tre versioni danno lo stesso esito c'è un "
        "solo valore; dove no, le versioni sono separate con `·`.\n",
        "- **Tecnigrafo:** «gestito» = diventa un'entità o una tabella del "
        "documento (`io/src/dxf_*.cpp`); «struttura» = lo scheletro del DXF di "
        "Tecnigrafo lo scrive da sé; «conserva» = va tenuto grezzo (D2 della #1075).",
        "- **Oggetti:** quanti sono nei gemelli (somma sui file; tre numeri se "
        "cambiano con la versione).",
        "- **Legge** (passo 2): «bene» = tutti decodificati e nessuna differenza "
        "dovuta alla lettura del DWG; altrimenti quanti hanno differenze, quanti "
        "restano sconosciuti, quanti si perdono, sugli oggetti che sono nel DWG. "
        "«Non nel DWG» = AutoCAD lo scrive solo nel DXF.",
        "- **Scrive** (passo 3): il file riscritto, riletto da tutte e due le "
        "librerie e confrontato con la rilettura dell'originale; vale il lettore che "
        "vede più differenze. «Non nella fonte» = dal DXF l'oggetto ha altri handle "
        "(round-trip dei 2010 e 2013).",
        "- **AutoCAD** (passo 4): il DXF 2018 che AutoCAD salva dal file riscritto, "
        "confrontato per handle con quello che salva dall'originale; «AUDIT n» = "
        "errori di AUDIT attribuiti al tipo; «in a/b file non aperti» = il tipo è in "
        "b file di quella versione e a non si aprono. ACadSharp da DXF non ha "
        "colonna: nessuno dei suoi 52 file si apre.\n",
        table(head, rows),
    ]

    text.append("\n## Dove non tornano: codici di gruppo\n")
    text.append("Per ogni tipo con differenze, i codici di gruppo che più spesso non "
                "tornano (codice, genere, oggetti), somma su tutte le versioni.\n")
    rows = []
    for _o, _m, typ, _cat, _obj, _c in t["rows"]:
        if typ == "HEADER":
            continue
        cells = [codes_text(t["read_codes"][lib][typ]) for lib in LIBS]
        cells += [codes_text(t["write_codes"][(w, s)][typ]) for w in LIBS for s in SOURCES]
        cells += [codes_text(t["acad_codes"][(w, s)][typ])
                  for w, s in (("acadsharp", "dwg"), ("libredwg", "dwg"), ("libredwg", "dxf"))]
        if any(cells):
            rows.append([f"`{typ}`"] + cells)
    text.append(table(["Tipo", "Legge ACadSharp", "Legge LibreDWG", "Scrive ACadSharp da DWG",
                       "Scrive ACadSharp da DXF", "Scrive LibreDWG da DWG",
                       "Scrive LibreDWG da DXF", "AutoCAD: ACadSharp da DWG",
                       "AutoCAD: LibreDWG da DWG", "AutoCAD: LibreDWG da DXF"], rows))

    notes = ["\n## Note\n"]
    for (w, s), files in sorted(t["reread_failed"].items()):
        notes.append(f"- Riletture non riuscite, {NAMES[w]} da {s.upper()}: "
                     + ", ".join(sorted(set(files))) + ".")
    if t["sha_bad"]:
        notes.append("- **SHA-256 diverso da quello aperto con AutoCAD**, gli esiti "
                     "del passo 4 non valgono per: " + ", ".join(t["sha_bad"]) + ".")
    else:
        notes.append("- Tutti i DWG riscritti nel repository hanno lo SHA-256 aperto "
                     "con AutoCAD nel passo 4.")
    text += notes
    (target / "tabella.md").write_text("\n".join(text) + "\n", encoding="utf-8")
    (target / "tabella.json").write_text(json.dumps(t["json"], ensure_ascii=False, indent=1)
                                         + "\n", encoding="utf-8")


def write_acad(target: Path, acad, esiti):
    text = ["# AutoCAD: DXF dei file riscritti contro quelli degli originali\n",
            "Scritto dalla CI. Per ogni DWG riscritto che AutoCAD LT 2026 ha aperto "
            "nel passo 4, il DXF 2018 che ha salvato confrontato per handle con il DXF "
            "2018 che ha salvato dall'originale (stessa sessione, stesso salvataggio): "
            "uguali / quasi o con codici in più / diversi / persi / in più, e le "
            "variabili d'intestazione diverse o assenti. Da DXF gli oggetti che "
            "AutoCAD ha scritto con altri handle non contano. `dwg-grande` non c'è: "
            "il suo DXF non è nel repository.\n"]
    cal = [(k, v) for k, v in acad.items() if k[0] == "autocad"]
    rows = []
    for (w, s, case, ver), res in sorted(acad.items()):
        if w == "autocad":
            continue
        tt = res["totals"]
        h = header_counts(res.get("header"))
        bad_types = ", ".join(f"`{t}`" for t, r in sorted(res["by_type"].items())
                              if r.get("different") or r.get("missing") or r.get("type"))
        rows.append([case, ver, NAMES[w], s.upper(), tt.get("equal", 0),
                     tt.get("close", 0) + tt.get("superset", 0),
                     tt.get("different", 0) + tt.get("type", 0), tt.get("missing", 0),
                     tt.get("extra", 0), f"{h['different']} / {h['missing']}", bad_types])
    text.append(table(["Disegno", "Versione", "Scrittore", "Da", "Uguali", "Quasi o in più",
                       "Diversi", "Persi", "In più", "HEADER diverse / assenti",
                       "Tipi con differenze"], rows))
    text.append("\n## Taratura: il gemello contro il DXF risalvato da AutoCAD LT 2026\n")
    text.append("Per i 18 originali 2018: il DXF gemello di dxf-test-file (fatto con "
                "il DWG) contro il DXF che AutoCAD LT 2026 ha salvato riaprendo il DWG. "
                "È quanto cambia un salvataggio da solo, e la soglia sotto la quale una "
                "differenza dei riscritti non dice niente.\n")
    rows = []
    for (w, s, case, ver), res in sorted(cal):
        tt = res["totals"]
        h = header_counts(res.get("header"))
        bad_types = ", ".join(f"`{t}`" for t, r in sorted(res["by_type"].items())
                              if r.get("different") or r.get("missing") or r.get("type"))
        rows.append([case, tt.get("equal", 0), tt.get("close", 0) + tt.get("superset", 0),
                     tt.get("different", 0) + tt.get("type", 0), tt.get("missing", 0),
                     tt.get("extra", 0), f"{h['different']} / {h['missing']}", bad_types])
    text.append(table(["Disegno", "Uguali", "Quasi o in più", "Diversi", "Persi", "In più",
                       "HEADER diverse / assenti", "Tipi con differenze"], rows))
    (target / "autocad.md").write_text("\n".join(text) + "\n", encoding="utf-8")


def write_dangling(target: Path, res):
    text = ["# Riferimenti a handle che non ci sono\n",
            "Scritto dalla CI. LibreDWG (`dwg2dxf`) legge ogni DWG riscritto e il "
            "suo originale; un riferimento (codici 330–369, 390–399, 480–481) a un "
            "handle che nel DXF non c'è è «pendente». Qui solo quelli **nuovi**, che "
            "l'originale non ha: oggetto, codice e tipo che l'handle ha "
            "nell'originale. Un riferimento nuovo vuol dire che lo scrittore ha "
            "perso l'oggetto puntato, o che LibreDWG non riesce più a leggerlo.\n"]
    rows = []
    for (w, s, case, ver), r in sorted(res.items()):
        if "error" in r:
            rows.append([case, ver, NAMES[w], s.upper(), "—", r["error"]])
            continue
        if not r["new"]:
            continue
        rows.append([case, ver, NAMES[w], s.upper(), r["new"],
                     "; ".join(f"{k} ×{v}" for k, v in list(r["by"].items())[:6])])
    text.append(table(["Disegno", "Versione", "Scrittore", "Da", "Nuovi", "Oggetto, codice → tipo puntato"],
                      rows))
    summary = defaultdict(lambda: [0, 0])
    for (w, s, _c, _v), r in res.items():
        summary[(w, s)][0] += 1
        if r.get("new"):
            summary[(w, s)][1] += 1
    text.append("\n" + table(["Scrittore", "Da", "File", "Con riferimenti nuovi"],
                             [[NAMES[w], s.upper(), a, b] for (w, s), (a, b) in sorted(summary.items())]))
    (target / "riferimenti.md").write_text("\n".join(text) + "\n", encoding="utf-8")
    (target / "riferimenti.json").write_text(json.dumps(
        [{"writer": k[0], "source": k[1], "case": k[2], "version": k[3], **v}
         for k, v in sorted(res.items())], ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")


# --- 4. Code ------------------------------------------------------------

PART_NAMES = {
    "types-read": "Tipi e intestazione: lettura",
    "types-write": "Tipi e intestazione: scrittura",
    "types-both": "Tipi e intestazione: comune (descrizione unica)",
    "container-read": "Contenitore: lettura",
    "container-write": "Contenitore: scrittura",
    "container-both": "Contenitore: comune",
    "bits-read": "Bit: lettura",
    "bits-write": "Bit: scrittura",
    "bits-both": "Bit: comune",
    "old": "Solo versioni prima del 2010",
    "shared-builder": "Costruzione del documento (comune con il DXF)",
    "shared-model": "Modello del documento (comune con il DXF)",
}
PART_ORDER = list(PART_NAMES)


def write_code(target: Path, tools: Path, versions):
    acad_parts, acad_ex = codecount.acadsharp(tools / "src" / "acadsharp")
    lib_parts, lib_ex, lib_other = codecount.libredwg(tools / "src" / "libredwg")
    text = ["# Righe di codice delle due librerie\n",
            "Scritto dalla CI (`bench/analysis/loc.py`) sui sorgenti ai commit di "
            f"`bench/versions.env`: ACadSharp `{versions['ACADSHARP_COMMIT'][:7]}`, "
            f"LibreDWG {versions['LIBREDWG_TAG']} `{versions['LIBREDWG_COMMIT'][:7]}`. "
            "«Righe» = tutte; «codice» = senza righe vuote e di solo commento. "
            "ACadSharp si divide per file (lettore e scrittore sono classi "
            "separate); LibreDWG per funzione dentro `decode.c` ed `encode.c` e per "
            "file altrove (i tipi stanno una volta sola nei `.spec`, che le macro "
            "espandono in lettura, scrittura e il resto). I file di ogni parte sono "
            "in [righe.json](righe.json).\n"]
    rows = []
    for part in PART_ORDER:
        a = acad_parts.get(part)
        b = lib_parts.get(part)
        if not a and not b:
            continue
        rows.append([PART_NAMES[part],
                     f"{a['lines']} / {a['code']} ({a['files']} file)" if a else "—",
                     f"{b['lines']} / {b['code']}" if b else "—"])
    text.append(table(["Parte", "ACadSharp: righe / codice", "LibreDWG: righe / codice"], rows))
    text.append("\nAltri file di LibreDWG che non sono il codec DWG, per confronto: "
                + ", ".join(f"`{k}` {v[0]} / {v[1]}" for k, v in lib_other.items()) + ".\n")
    text.append("\n## Tipi di esempio\n")
    rows = []
    for typ in ("LINE", "MTEXT"):
        for key, label in (("read", "ACadSharp, lettura"), ("write", "ACadSharp, scrittura"),
                           ("model", "ACadSharp, modello")):
            for ex in acad_ex[typ][key]:
                rows.append([f"`{typ}`", label, f"`{ex['file']}` {ex['lines'][0]}–{ex['lines'][1]}",
                             f"{ex['count'][0]} / {ex['count'][1]}"])
        for key, label in (("spec", "LibreDWG, descrizione (lettura e scrittura)"),
                           ("model", "LibreDWG, struttura C")):
            for ex in lib_ex[typ][key]:
                rows.append([f"`{typ}`", label, f"`{ex['file']}` {ex['lines'][0]}–{ex['lines'][1]}",
                             f"{ex['count'][0]} / {ex['count'][1]}"])
    text.append(table(["Tipo", "Parte", "File e righe", "Righe / codice"], rows))
    (target / "righe.md").write_text("\n".join(text) + "\n", encoding="utf-8")
    (target / "righe.json").write_text(json.dumps(
        {"acadsharp": acad_parts, "libredwg": lib_parts, "libredwg_other": lib_other,
         "examples": {"acadsharp": acad_ex, "libredwg": lib_ex}},
        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def ensure_source(directory: Path, repo: str, commit: str):
    """bench/build.sh leaves no LibreDWG sources when the build comes from the
    cache: fetch the pinned commit for the line counts."""
    if (directory / ".git").exists():
        head = subprocess.run(["git", "-C", str(directory), "rev-parse", "HEAD"],
                              capture_output=True, text=True).stdout.strip()
        if head == commit:
            return
    directory.mkdir(parents=True, exist_ok=True)
    git = ["git", "-C", str(directory)]
    if not (directory / ".git").exists():
        subprocess.run(git + ["init", "-q"], check=True)
        subprocess.run(git + ["remote", "add", "origin", repo], check=True)
    subprocess.run(git + ["fetch", "-q", "--depth", "1", "origin", commit], check=True)
    subprocess.run(git + ["checkout", "-q", "--force", "FETCH_HEAD"], check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tools", required=True)
    parser.add_argument("--data", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    out = Path(args.out).resolve()
    data = Path(args.data).resolve()
    tools = Path(args.tools).resolve()
    versions = {}
    for line in (HERE.parent / "versions.env").read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            versions[k.strip()] = v.strip()
    tolerance = float(versions.get("TOLERANCE", "1e-9"))
    dxfcmp.TOLERANCE = tolerance

    esiti = load_json(out / "autocad" / "esiti.json")["esiti"]
    writes = load_json(out / "scrittura" / "elenco.json")
    for w in writes:
        w["path"] = w["file"]

    per_type = out / "per-tipo"
    shutil.rmtree(per_type, ignore_errors=True)
    per_type.mkdir(parents=True)
    code_dir = out / "codice"
    shutil.rmtree(code_dir, ignore_errors=True)
    code_dir.mkdir(parents=True)

    print("== AutoCAD DXF", flush=True)
    acad = acad_compare(out, data, esiti, tolerance, args.jobs)
    write_acad(per_type, acad, esiti)
    (per_type / "autocad.json").write_text(json.dumps(
        [{"writer": k[0], "source": k[1], "case": k[2], "version": k[3], **v}
         for k, v in sorted(acad.items())], ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    print("== references", flush=True)
    dang = dangling_compare(out, data, writes, tools, args.jobs)
    write_dangling(per_type, dang)
    print("== structure", flush=True)
    write_structure(per_type, structure_compare(out, data, writes, tools, args.jobs), esiti)
    print("== table", flush=True)
    t = build_table(out, data, esiti, acad, dang)
    write_table(per_type, t, acad, None, dang)
    print("== code", flush=True)
    ensure_source(tools / "src" / "acadsharp", versions["ACADSHARP_REPO"],
                  versions["ACADSHARP_COMMIT"])
    ensure_source(tools / "src" / "libredwg", versions["LIBREDWG_REPO"],
                  versions["LIBREDWG_COMMIT"])
    write_code(code_dir, tools, versions)


if __name__ == "__main__":
    main()
