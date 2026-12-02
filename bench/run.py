#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
"""Run the DWG bench and write the results into the repository.

    bench/run.py --tools DIR --data DIR --out risultati read

Stage "read" (step 2 of tecnigrafo#1082): every DWG of dxf-test-file/dwg/ is
read by ACadSharp (DwgReader, then DxfWriter) and by LibreDWG (dwg2dxf, and
dwgread -O JSON for the list of decoded objects). Each DXF written by a
library is compared by handle with the DXF twin that AutoCAD saved in the
same session (bench/dxfcmp.py) and opened with ezdxf's recover module.

As a control, each library also reads the AutoCAD twin itself and writes it
back as DXF (ACadSharp DxfReader + DxfWriter, LibreDWG dxfwrite): the issues
that the control shows too belong to the DXF path, the others to the DWG
reader (dxfcmp.attribute).

Stage "write" (step 3): each library writes every DWG of the versions 2010,
2013 and 2018 again as DWG in the same version, from the DWG and from the
AutoCAD twin DXF (ACadSharp DwgWriter; LibreDWG dwgrewrite and dxf2dwg). The
written files go to risultati/scrittura/dwg/ for the session with AutoCAD.
Both libraries read every written file back, and the DXF they write is
compared by handle with the DXF the same library writes from the original
DWG: what changes was lost or altered by the writer (or the DXF reader).

Everything that goes into the repository is cleaned first: paths of the
runner become <dati>, <lavoro> and <strumenti>.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import dxfcmp  # noqa: E402
import report  # noqa: E402

LIBRARIES = ("acadsharp", "libredwg")
TARGET_VERSIONS = ("2010", "2013", "2018")
TIMEOUT = 1200
LOG_LINES = 300
CASE_RE = re.compile(r"^(?P<case>.+)-(?P<ver>\d{4})\.dwg$")


def load_versions(path: Path) -> dict:
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return values


class Cleaner:
    """Replace the paths of the runner with neutral names."""

    def __init__(self, **paths):
        self.pairs = sorted(((str(Path(p).resolve()), f"<{name}>")
                             for name, p in paths.items() if p),
                            key=lambda x: -len(x[0]))
        home = os.path.expanduser("~")
        self.pairs.append((home, "<home>"))

    def __call__(self, text: str) -> str:
        for path, name in self.pairs:
            text = text.replace(path, name)
        return text


NORMALIZE = re.compile(r"0x[0-9A-Fa-f]+|\b[0-9A-F]{2,}\b|\d+(\.\d+)?")


def normalize(line: str) -> str:
    return NORMALIZE.sub("#", line.strip())[:160]


def run(cmd, timeout=None):
    timeout = timeout or TIMEOUT
    start = time.monotonic()
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True,
                              errors="replace", timeout=timeout)
        code, out, err = proc.returncode, proc.stdout, proc.stderr
    except OSError as ex:
        code, out, err = "oserror", "", f"{type(ex).__name__}: {ex}"
    except subprocess.TimeoutExpired as ex:
        code = "timeout"
        out = ex.stdout.decode(errors="replace") if isinstance(ex.stdout, bytes) else (ex.stdout or "")
        err = ex.stderr.decode(errors="replace") if isinstance(ex.stderr, bytes) else (ex.stderr or "")
    return {"code": code, "ms": int((time.monotonic() - start) * 1000),
            "stdout": out, "stderr": err}


def ezdxf_check(path: Path) -> dict:
    try:
        from ezdxf import recover
        _doc, auditor = recover.readfile(str(path))
        return {"ok": True, "errors": len(auditor.errors),
                "fixes": len(auditor.fixes)}
    except Exception as ex:  # noqa: BLE001
        return {"ok": False, "error": f"{type(ex).__name__}: {ex}"[:300]}


def coverage(ref: dxfcmp.Dxf, objects: dict) -> dict:
    """objects: handle -> (name, state) with state 'decoded', 'unknown' or
    'partial' (decoded with bits left over)."""
    by_type = {}
    totals = Counter()
    for handle, (otype, _section, _tags) in ref.objects.items():
        entry = objects.get(handle)
        state = entry[1] if entry else "absent"
        row = by_type.setdefault(otype, Counter())
        row["autocad"] += 1
        row[state] += 1
        totals["autocad"] += 1
        totals[state] += 1
    extra = Counter(name for h, (name, _s) in objects.items()
                    if h not in ref.objects)
    absent = sorted(h for h in ref.objects if h not in objects)
    return {"totals": dict(totals),
            "by_type": {t: dict(c) for t, c in sorted(by_type.items())},
            "extra": dict(extra),
            "absent_handles": absent}


def read_acadsharp(ctx, dwg: Path, work: Path):
    out_dxf = work / "out.dxf"
    out_json = work / "report.json"
    dll = Path(ctx["tools"]) / "dwgbench" / "DwgBench.dll"
    res = run(["dotnet", str(dll), "read", str(dwg), str(out_dxf), str(out_json)])
    info = {"exit": res["code"], "ms": res["ms"]}
    log = []
    objects = None
    if out_json.exists():
        data = json.loads(out_json.read_text(encoding="utf-8"))
        for key in ("read_exception", "dxf_exception", "version", "objects_note",
                    "read_ms", "dxf_ms"):
            if key in data:
                info[key] = data[key]
        notes = data.get("notifications", [])
        info["notifications"] = dict(Counter(
            f"{n['Stage']} {n['Type']}: {normalize(n['Message'])}"
            for n in notes).most_common(40))
        log += [f"{n['Stage']} {n['Type']}: {n['Message']}" for n in notes]
        objects = {}
        for o in data.get("objects", []):
            h = dxfcmp.norm_handle(o["handle"])
            objects[h] = (o.get("name") or o.get("class"),
                          "unknown" if o.get("unknown") else "decoded")
    log += ["--- stderr", res["stderr"], "--- stdout", res["stdout"]]
    return out_dxf, info, objects, log


def control_acadsharp(ctx, twin: Path, ver: str, work: Path):
    out_dxf = work / "control.dxf"
    out_json = work / "control.json"
    dll = Path(ctx["tools"]) / "dwgbench" / "DwgBench.dll"
    res = run(["dotnet", str(dll), "dxf", str(twin), str(out_dxf), str(out_json)])
    info = {"exit": res["code"], "ms": res["ms"]}
    if out_json.exists():
        data = json.loads(out_json.read_text(encoding="utf-8"))
        for key in ("read_exception", "dxf_exception"):
            if key in data:
                info[key] = data[key]
    return out_dxf, info


def read_libredwg(ctx, dwg: Path, work: Path):
    out_dxf = work / "out.dxf"
    out_json = work / "out.json"
    bin_dir = Path(ctx["tools"]) / "libredwg" / "bin"
    res = run([str(bin_dir / "dwg2dxf"), "-y", "-o", str(out_dxf), str(dwg)])
    info = {"exit": res["code"], "ms": res["ms"]}
    log = ["--- dwg2dxf stderr", res["stderr"]]
    lines = [normalize(x) for x in res["stderr"].splitlines() if x.strip()]
    info["messages"] = dict(Counter(lines).most_common(40))

    res_json = run([str(bin_dir / "dwgread"), "-O", "JSON", "-o", str(out_json), str(dwg)])
    info["dwgread_exit"] = res_json["code"]
    objects = None
    if out_json.exists():
        try:
            data = json.loads(out_json.read_text(encoding="utf-8", errors="replace"))
            objects = {}
            for o in data.get("OBJECTS", []):
                name = o.get("dxfname") or o.get("object") or o.get("entity")
                hdl = o.get("handle")
                if not isinstance(hdl, list) or len(hdl) < 3:
                    continue
                h = format(int(hdl[2]), "X")
                kind = o.get("object") or o.get("entity")
                if kind in ("UNKNOWN_OBJ", "UNKNOWN_ENT"):
                    state = "unknown"
                elif "unknown_bits" in o:
                    state = "partial"
                else:
                    state = "decoded"
                objects[h] = (name, state)
        except (ValueError, TypeError) as ex:
            info["json_error"] = f"{type(ex).__name__}: {ex}"[:300]
        out_json.unlink()
    log += ["--- dwgread stderr", res_json["stderr"][-20000:]]
    return out_dxf, info, objects, log


def control_libredwg(ctx, twin: Path, ver: str, work: Path):
    out_dxf = work / "control.dxf"
    bin_dir = Path(ctx["tools"]) / "libredwg" / "bin"
    res = run([str(bin_dir / "dxfwrite"), "-y", "-I", "DXF", "--as", f"r{ver}",
               "-o", str(out_dxf), str(twin)])
    info = {"exit": res["code"], "ms": res["ms"]}
    lines = [normalize(x) for x in res["stderr"].splitlines() if x.strip()]
    info["messages"] = dict(Counter(lines).most_common(10))
    return out_dxf, info


READERS = {"acadsharp": read_acadsharp, "libredwg": read_libredwg}
CONTROLS = {"acadsharp": control_acadsharp, "libredwg": control_libredwg}


def downgrade(ref, objects, dwg, statuses):
    """An object the library did not decode is not "ok" even when both paths
    agree (both leave it out): its verdict becomes 'unknown' (kept as an
    unknown object) or 'missing' (not in the document)."""
    for handle, (otype, _section, _tags) in ref.objects.items():
        entry = objects.get(handle)
        new = "missing" if entry is None else ("unknown" if entry[1] == "unknown" else None)
        old = statuses.get(handle)
        if new is None or old == new:
            continue
        statuses[handle] = new
        row = dwg["by_type"][otype]
        row[old] -= 1
        row[new] = row.get(new, 0) + 1
        dwg["totals"][old] -= 1
        dwg["totals"][new] = dwg["totals"].get(new, 0) + 1


def read_task(ctx, lib, case, ver):
    data = Path(ctx["data"])
    dwg = data / f"{case}-{ver}.dwg"
    twin = data / f"{case}-{ver}.dxf"
    work = Path(tempfile.mkdtemp(prefix=f"{lib}-{case}-{ver}-", dir=ctx["work"]))
    clean = Cleaner(dati=ctx["data"], lavoro=ctx["work"], strumenti=ctx["tools"])
    dxfcmp.TOLERANCE = ctx["tolerance"]
    result = {"library": lib, "case": case, "version": ver}
    statuses = {}
    try:
        out_dxf, info, objects, log = READERS[lib](ctx, dwg, work)
        result["run"] = info
        ref = dxfcmp.Dxf(twin)
        result["autocad"] = {"objects": len(ref.objects),
                             "types": dict(ref.types()),
                             "handle_types": {h: o[0] for h, o in ref.objects.items()
                                              if h not in (objects or {})},
                             "header": len(ref.header),
                             "classes": len(ref.classes)}
        if objects is not None:
            result["coverage"] = coverage(ref, objects)
        if out_dxf.exists() and out_dxf.stat().st_size > 0:
            result["dxf_bytes"] = out_dxf.stat().st_size
            cand = dxfcmp.Dxf(out_dxf)
            result["compare"], details = dxfcmp.compare(ref, cand)
            result["ezdxf"] = ezdxf_check(out_dxf)
            control_dxf, result["control_run"] = CONTROLS[lib](ctx, twin, ver, work)
            control = None
            if control_dxf.exists() and control_dxf.stat().st_size > 0:
                control_summary, control = dxfcmp.compare(ref, dxfcmp.Dxf(control_dxf))
                result["control"] = {"totals": control_summary["totals"]}
            result["dwg"], statuses = dxfcmp.attribute(ref, cand, details, control)
            if objects is not None:
                downgrade(ref, objects, result["dwg"], statuses)
        else:
            result["compare"] = None
    except Exception as ex:  # noqa: BLE001 - a broken case must not stop the bench
        result["bench_error"] = f"{type(ex).__name__}: {ex}"[:500]
        log = [f"bench error: {ex}"]
    text = clean("\n".join(log))
    lines = text.splitlines()
    if len(lines) > LOG_LINES:
        lines = lines[:LOG_LINES] + [f"... {len(lines) - LOG_LINES} more lines"]
    result = json.loads(clean(json.dumps(result, ensure_ascii=False)))
    shutil.rmtree(work, ignore_errors=True)
    return result, statuses, "\n".join(lines) + "\n"


def discover(data: Path):
    cases = []
    for dwg in sorted(data.glob("*.dwg")):
        m = CASE_RE.match(dwg.name)
        if m and (data / f"{m['case']}-{m['ver']}.dxf").exists():
            cases.append((m["case"], m["ver"], dwg.stat().st_size))
    return cases


def mark_not_in_dwg(results, statuses):
    """Objects of the AutoCAD twin that neither library finds in the DWG.

    AutoCAD writes some objects only when it saves the DXF (CELLSTYLEMAP,
    the ACAD_ROUNDTRIP data of the older versions...), or gives them other
    handles in the DWG. When both libraries read the DWG and neither has the
    handle, the object is counted as "not in the DWG" instead of "lost"."""
    by_file = {}
    for r in results:
        by_file.setdefault((r["case"], r["version"]), []).append(r)
    for (case, ver), group in by_file.items():
        covs = [r.get("coverage") for r in group]
        if len(group) != len(LIBRARIES) or any(c is None for c in covs):
            continue
        common = set(covs[0]["absent_handles"])
        for c in covs[1:]:
            common &= set(c["absent_handles"])
        for r in group:
            cov = r["coverage"]
            cov["not_in_dwg_handles"] = sorted(common)
            types = r.get("autocad", {}).get("handle_types", {})
            for h in common:
                t = types.get(h, "?")
                row = cov["by_type"].setdefault(t, {})
                row["absent"] = row.get("absent", 0) - 1
                row["not_in_dwg"] = row.get("not_in_dwg", 0) + 1
                cov["totals"]["absent"] = cov["totals"].get("absent", 0) - 1
                cov["totals"]["not_in_dwg"] = cov["totals"].get("not_in_dwg", 0) + 1
                st = statuses.get((r["library"], case, ver), {})
                dwg = r.get("dwg")
                if dwg and st.get(h) == "missing":
                    old = st[h]
                    st[h] = "not_in_dwg"
                    row = dwg["by_type"].setdefault(t, {})
                    row[old] = row.get(old, 0) - 1
                    row["not_in_dwg"] = row.get("not_in_dwg", 0) + 1
                    dwg["totals"][old] = dwg["totals"].get(old, 0) - 1
                    dwg["totals"]["not_in_dwg"] = dwg["totals"].get("not_in_dwg", 0) + 1
        for r in group:
            r.get("autocad", {}).pop("handle_types", None)


def coherence(statuses):
    """statuses: (lib, case, ver) -> {handle: status}."""
    out = {}
    for lib in LIBRARIES:
        for case in sorted({c for (l, c, _v) in statuses if l == lib}):
            per_ver = [statuses.get((lib, case, v)) for v in TARGET_VERSIONS]
            if any(s is None for s in per_ver):
                continue
            common = set(per_ver[0]) & set(per_ver[1]) & set(per_ver[2])
            bad = sorted(h for h in common
                         if len({s[h] for s in per_ver}) > 1)
            out.setdefault(lib, {})[case] = {
                "common": len(common), "inconsistent": len(bad),
                "examples": [[h] + [s[h] for s in per_ver] for h in bad[:10]],
            }
    return out


def stage_read(ctx, out: Path, jobs: int, only: str | None):
    cases = discover(Path(ctx["data"]))
    if only:
        cases = [c for c in cases if re.search(only, c[0])]
    cases.sort(key=lambda c: -c[2])
    target = out / "lettura"
    shutil.rmtree(target, ignore_errors=True)
    results = []
    statuses = {}
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        futures = {pool.submit(read_task, ctx, lib, case, ver): (lib, case, ver)
                   for case, ver, _size in cases for lib in LIBRARIES}
        for fut in as_completed(futures):
            lib, case, ver = futures[fut]
            result, st, log = fut.result()
            print(f"{lib:9} {case}-{ver}: "
                  f"{(result.get('compare') or {}).get('totals')}", flush=True)
            results.append(result)
            statuses[(lib, case, ver)] = st
            logf = target / "log" / lib / f"{case}-{ver}.txt"
            logf.parent.mkdir(parents=True, exist_ok=True)
            logf.write_text(log, encoding="utf-8")
    results.sort(key=lambda r: (r["case"], r["version"], r["library"]))
    mark_not_in_dwg(results, statuses)
    for r in results:
        details = target / "dettagli" / r["library"] / f"{r['case']}-{r['version']}.json"
        details.parent.mkdir(parents=True, exist_ok=True)
        details.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n",
                           encoding="utf-8")
    coh = coherence({k: v for k, v in statuses.items() if k[2] in TARGET_VERSIONS})
    report.write_read(target, results, coh, TARGET_VERSIONS)
    failures = [r for r in results if r.get("bench_error")]
    for r in failures:
        print(f"::error::{r['library']} {r['case']}-{r['version']}: {r['bench_error']}")
    return not failures


REREAD_TIMEOUT = 300


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def base_task(ctx, reader, case, ver):
    """Read an original DWG and keep the DXF: the baseline of the re-reads."""
    work = Path(ctx["work"]) / "base" / reader / f"{case}-{ver}"
    work.mkdir(parents=True, exist_ok=True)
    dwg = Path(ctx["data"]) / f"{case}-{ver}.dwg"
    try:
        out_dxf, _info, _objects, _log = READERS[reader](ctx, dwg, work)
    except Exception:  # noqa: BLE001 - no baseline, the re-read says so
        return reader, case, ver, None
    ok = out_dxf.exists() and out_dxf.stat().st_size > 0
    return reader, case, ver, str(out_dxf) if ok else None


def write_task(ctx, writer, source, case, ver, dst: Path):
    clean = Cleaner(dati=ctx["data"], lavoro=ctx["work"], strumenti=ctx["tools"],
                    risultati=ctx["out"])
    src = Path(ctx["data"]) / f"{case}-{ver}.{source}"
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        dst.unlink()
    work = Path(tempfile.mkdtemp(prefix=f"w-{writer}-{case}-{ver}-", dir=ctx["work"]))
    info = {"writer": writer, "source": source, "case": case, "version": ver}
    if writer == "acadsharp":
        report_json = work / "report.json"
        dll = Path(ctx["tools"]) / "dwgbench" / "DwgBench.dll"
        res = run(["dotnet", str(dll), "write", str(src), str(dst), str(report_json)])
        if report_json.exists():
            data = json.loads(report_json.read_text(encoding="utf-8"))
            for key in ("read_exception", "write_exception", "read_ms", "write_ms"):
                if key in data:
                    info[key] = data[key]
            if "version" in data:
                info["doc_version"] = data["version"]
            notes = data.get("notifications", [])
            info["messages"] = dict(Counter(
                f"{n['Stage']} {n['Type']}: {normalize(n['Message'])}"
                for n in notes).most_common(40))
            log = [f"{n['Stage']} {n['Type']}: {n['Message']}" for n in notes]
        else:
            log = []
    else:
        bin_dir = Path(ctx["tools"]) / "libredwg" / "bin"
        if source == "dwg":
            cmd = [str(bin_dir / "dwgrewrite"), "-o", str(dst), str(src)]
        else:
            cmd = [str(bin_dir / "dxf2dwg"), "-y", "--as", f"r{ver}", "-o", str(dst), str(src)]
        res = run(cmd)
        lines = [normalize(x) for x in (res["stderr"] + res["stdout"]).splitlines()
                 if re.search(r"(?i)error|warn|re-read", x)]
        info["messages"] = dict(Counter(lines).most_common(40))
        log = []
    info["exit"] = res["code"]
    info["ms"] = res["ms"]
    log += ["--- stderr", res["stderr"][-20000:], "--- stdout", res["stdout"][-20000:]]
    if dst.exists() and dst.stat().st_size == 0:
        dst.unlink()
    if dst.exists():
        info["bytes"] = dst.stat().st_size
        info["sha256"] = sha256(dst)
        with open(dst, "rb") as f:
            info["magic"] = f.read(6).decode("ascii", errors="replace")
    shutil.rmtree(work, ignore_errors=True)
    info = json.loads(clean(json.dumps(info, ensure_ascii=False)))
    lines = clean("\n".join(log)).splitlines()
    if len(lines) > LOG_LINES:
        lines = lines[:LOG_LINES] + [f"... {len(lines) - LOG_LINES} more lines"]
    return info, "\n".join(lines) + "\n"


def not_in_source(summary, details, base, cand, source):
    """From a DXF source, the objects that AutoCAD wrote only in the DWG (or
    only in the DXF, with other handles) cannot survive the rewrite: they are
    counted as 'not_in_source' instead of lost, and the objects the source
    DXF brought are not counted as extra."""
    for handle, (status, _keys) in details.items():
        if status == "missing" and handle not in source.objects:
            otype = base.objects[handle][0]
            row = summary["by_type"][otype]
            row["missing"] -= 1
            row["not_in_source"] = row.get("not_in_source", 0) + 1
            summary["totals"]["missing"] -= 1
            summary["totals"]["not_in_source"] = summary["totals"].get("not_in_source", 0) + 1
    from_source = [h for h in cand.objects
                   if h not in base.objects and h in source.objects]
    summary["totals"]["extra"] -= len(from_source)
    summary["totals"]["from_source"] = len(from_source)


def reread_task(ctx, key, reader, dwg: Path, base_dxf, source_dxf=None):
    work = Path(tempfile.mkdtemp(prefix=f"r-{reader}-", dir=ctx["work"]))
    dxfcmp.TOLERANCE = ctx["tolerance"]
    result = {"reader": reader}
    try:
        global TIMEOUT
        TIMEOUT = REREAD_TIMEOUT
        out_dxf, info, objects, _log = READERS[reader](ctx, dwg, work)
        result["run"] = {k: v for k, v in info.items()
                         if k not in ("notifications", "messages")}
        msgs = info.get("notifications") or info.get("messages") or {}
        result["messages"] = dict(list(msgs.items())[:10])
        if objects is not None:
            result["objects"] = len(objects)
        if base_dxf is None:
            result["compare"] = None
            result["note"] = "no baseline"
        elif out_dxf.exists() and out_dxf.stat().st_size > 0:
            base = dxfcmp.Dxf(base_dxf)
            cand = dxfcmp.Dxf(out_dxf)
            summary, details = dxfcmp.compare(base, cand)
            if source_dxf is not None:
                not_in_source(summary, details, base, cand, dxfcmp.Dxf(source_dxf))
            result["compare"] = {k: summary[k] for k in
                                 ("totals", "by_type", "extra_by_type", "header")}
        else:
            result["compare"] = None
    except Exception as ex:  # noqa: BLE001
        result["bench_error"] = f"{type(ex).__name__}: {ex}"[:500]
    shutil.rmtree(work, ignore_errors=True)
    clean = Cleaner(dati=ctx["data"], lavoro=ctx["work"], strumenti=ctx["tools"],
                    risultati=ctx["out"])
    return key, json.loads(clean(json.dumps(result, ensure_ascii=False)))


def stage_write(ctx, out: Path, jobs: int, only: str | None):
    cases = [c for c in discover(Path(ctx["data"])) if c[1] in TARGET_VERSIONS]
    if only:
        cases = [c for c in cases if re.search(only, c[0])]
    cases.sort(key=lambda c: -c[2])
    target = out / "scrittura"
    shutil.rmtree(target, ignore_errors=True)
    target.mkdir(parents=True)

    bases = {}
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for fut in as_completed([pool.submit(base_task, ctx, lib, case, ver)
                                 for case, ver, _ in cases for lib in LIBRARIES]):
            reader, case, ver, path = fut.result()
            bases[(reader, case, ver)] = path

    writes = []
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        futures = []
        for case, ver, _ in cases:
            for writer in LIBRARIES:
                for source in ("dwg", "dxf"):
                    dst = target / "dwg" / writer / f"da-{source}" / f"{case}-{ver}.dwg"
                    futures.append(pool.submit(write_task, ctx, writer, source,
                                               case, ver, dst))
        for fut in as_completed(futures):
            info, log = fut.result()
            print(f"write {info['writer']:9} da-{info['source']} {info['case']}-"
                  f"{info['version']}: exit {info['exit']}, {info.get('bytes')} bytes",
                  flush=True)
            info["path"] = (f"scrittura/dwg/{info['writer']}/da-{info['source']}/"
                            f"{info['case']}-{info['version']}.dwg")
            writes.append(info)
            logf = (target / "log" / f"{info['writer']}-da-{info['source']}"
                    / f"{info['case']}-{info['version']}.txt")
            logf.parent.mkdir(parents=True, exist_ok=True)
            logf.write_text(log, encoding="utf-8")

    rereads = {}
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        futures = []
        for w in writes:
            dwg = Path(ctx["out"]) / w["path"]
            if not dwg.exists():
                continue
            for reader in LIBRARIES:
                key = (w["writer"], w["source"], w["case"], w["version"], reader)
                source_dxf = (Path(ctx["data"]) / f"{w['case']}-{w['version']}.dxf"
                              if w["source"] == "dxf" else None)
                futures.append(pool.submit(reread_task, ctx, key, reader, dwg,
                                           bases.get((reader, w["case"], w["version"])),
                                           source_dxf))
        for fut in as_completed(futures):
            key, res = fut.result()
            rereads[key] = res
            print(f"reread {key}: {(res.get('compare') or {}).get('totals')}", flush=True)

    writes.sort(key=lambda w: (w["case"], w["version"], w["writer"], w["source"]))
    for w in writes:
        w["reread"] = {r: rereads.get((w["writer"], w["source"], w["case"], w["version"], r))
                       for r in LIBRARIES}
        details = (target / "dettagli" / f"{w['writer']}-da-{w['source']}"
                   / f"{w['case']}-{w['version']}.json")
        details.parent.mkdir(parents=True, exist_ok=True)
        details.write_text(json.dumps(w, ensure_ascii=False, indent=1) + "\n",
                           encoding="utf-8")
    report.write_write(target, writes, LIBRARIES)
    errors = [r for r in rereads.values() if r.get("bench_error")]
    for r in errors:
        print(f"::error::reread: {r['bench_error']}")
    return not errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tools", required=True)
    parser.add_argument("--data", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--jobs", type=int, default=os.cpu_count() or 2)
    parser.add_argument("--only", help="regular expression on the case names")
    parser.add_argument("stage", choices=["read", "write"])
    args = parser.parse_args()

    versions = load_versions(Path(__file__).resolve().parent / "versions.env")
    work = Path(os.environ.get("RUNNER_TEMP", tempfile.gettempdir())) / "dwg-bench-work"
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    ctx = {"tools": str(Path(args.tools).resolve()),
           "data": str(Path(args.data).resolve()),
           "work": str(work),
           "out": str(Path(args.out).resolve()),
           "tolerance": float(versions.get("TOLERANCE", "1e-9"))}
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    stage = stage_read if args.stage == "read" else stage_write
    ok = stage(ctx, out, args.jobs, args.only)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
