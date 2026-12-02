# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
"""Count the lines of the DWG code of ACadSharp and LibreDWG, part by part.

The sources are the checkouts that bench/build.sh makes at the commits of
bench/versions.env. Nothing is copied: the result is a table of counts and
of file and line ranges.

Parts:
- types: reading and writing of the objects, entities, tables and header;
- container: file header, sections and pages, compression, checksums,
  classes, handle map;
- bits: the bit stream (the DWG primitives);
- old: parts that only serve versions before 2010 (R2007 and older);
- shared: what the DWG code shares with the DXF code (document model,
  document builder).

ACadSharp is split by file (reader and writer are separate classes);
LibreDWG by function inside decode.c and encode.c, and by file elsewhere:
its types are described once in the .spec files and expanded by macros
into decoder, encoder, printer, JSON and so on.
"""

from __future__ import annotations

import re
from pathlib import Path


def count(lines) -> tuple[int, int]:
    """Total lines and lines of code (not blank, not only comment)."""
    total = code = 0
    in_block = False
    for line in lines:
        total += 1
        s = line.strip()
        if in_block:
            if "*/" in s:
                in_block = False
                s = s.split("*/", 1)[1].strip()
            else:
                continue
        if s.startswith("/*"):
            if "*/" not in s:
                in_block = True
                continue
            s = s.split("*/", 1)[1].strip()
        if not s or s.startswith("//") or s.startswith("*"):
            continue
        code += 1
    return total, code


def read_lines(path: Path):
    return path.read_text(encoding="utf-8", errors="replace").splitlines()


# --- ACadSharp ---------------------------------------------------------

def acadsharp_part(rel: str) -> str | None:
    """Part of a file of src/ACadSharp/, or None when not DWG related."""
    name = rel.rsplit("/", 1)[-1]
    if not rel.startswith("IO/"):
        return "shared-model"
    if rel.startswith("IO/Templates/") or name == "CadDocumentBuilder.cs":
        return "shared-builder"
    if not (rel.startswith("IO/DWG/") or name.startswith("Dwg")):
        return None
    if re.search(r"AC1[25]|AC14|AC21", name) or "/AC21/" in rel or name == "ReedSolomon.cs":
        return "old"
    if re.match(r"I?Dwg(Stream|Merged)(Reader|StreamWriter|Writer)", name):
        part = "bits"
    elif re.match(r"Dwg(ObjectReader|ObjectWriter|HeaderReader|HeaderWriter|"
                  r"HeaderHandlesCollection|DocumentBuilder|AppInfo|AuxHeader|"
                  r"SummaryInfo|Preview|Prototype1b)", name):
        part = "types"
    else:
        part = "container"
    if "DwgStreamReaders/" in rel or "FileHeaders/" in rel or name.startswith("DwgReader"):
        return part + "-read"
    if "DwgStreamWriters/" in rel or name.startswith("DwgWriter") or name == "DwgCheckSumCalculator.cs":
        return part + "-write"
    return part + "-both"


def method_span(lines, signature: re.Pattern):
    """1-based (start, end) of every C# method whose header matches."""
    spans = []
    for i, line in enumerate(lines):
        if signature.search(line):
            depth = 0
            started = False
            for j in range(i, len(lines)):
                depth += lines[j].count("{") - lines[j].count("}")
                if "{" in lines[j]:
                    started = True
                if started and depth == 0:
                    spans.append((i + 1, j + 1))
                    break
    return spans


def acadsharp(root: Path):
    base = root / "src" / "ACadSharp"
    parts = {}
    for path in sorted(base.rglob("*.cs")):
        rel = path.relative_to(base).as_posix()
        if "/obj/" in "/" + rel or "/bin/" in "/" + rel:
            continue
        part = acadsharp_part(rel)
        if part is None:
            continue
        t, c = count(read_lines(path))
        row = parts.setdefault(part, {"files": 0, "lines": 0, "code": 0, "list": []})
        row["files"] += 1
        row["lines"] += t
        row["code"] += c
        row["list"].append([f"src/ACadSharp/{rel}", t])
    examples = {}
    reader = base / "IO/DWG/DwgStreamReaders/DwgObjectReader.cs"
    writer = base / "IO/DWG/DwgStreamWriters/DwgObjectWriter.Entities.cs"
    for typ, rd, wr, model in (
            ("LINE", r"CadTemplate readLine\(\)", r"void writeLine\(Line ", "Entities/Line.cs"),
            ("MTEXT", r"CadTemplate readMText\(", r"void writeMText\(MText ", "Entities/MText.cs")):
        ex = {}
        for key, path, pat in (("read", reader, rd), ("write", writer, wr)):
            lines = read_lines(path)
            spans = method_span(lines, re.compile(pat))
            ex[key] = [{"file": f"src/ACadSharp/{path.relative_to(base).as_posix()}",
                        "lines": [a, b], "count": count(lines[a - 1:b])} for a, b in spans]
        mpath = base / model
        ex["model"] = [{"file": f"src/ACadSharp/{model}",
                        "lines": [1, len(read_lines(mpath))],
                        "count": count(read_lines(mpath))}]
        examples[typ] = ex
    return parts, examples


# --- LibreDWG ----------------------------------------------------------

def c_functions(lines):
    """(name, start, end) of the top-level functions of a GNU-style C file:
    the name at column 0 followed by " (", the body between "{" and "}"
    at column 0. The return type line above is counted with the body."""
    funcs = []
    i = 0
    n = len(lines)
    while i < n:
        m = re.match(r"^([a-zA-Z_][a-zA-Z0-9_]*) \(", lines[i])
        if m and m.group(1) not in ("if", "while", "for", "switch", "return") \
                and not m.group(1).isupper():
            j = i
            while j < n and lines[j] != "{" and not lines[j].rstrip().endswith(";"):
                j += 1
            if j < n and lines[j] == "{":
                k = j + 1
                while k < n and lines[k] != "}":
                    k += 1
                start = i
                if i > 0 and lines[i - 1].strip() and not lines[i - 1].startswith(("#", "/", " ", "}")):
                    start = i - 1
                funcs.append((m.group(1), start + 1, k + 1))
                i = k + 1
                continue
        i += 1
    return funcs


def libredwg_function_part(name: str) -> str:
    if re.search(r"preR13|r11|R11|R13_R2000|R2007|2007|downgrade|thumbnail", name):
        return "old"
    if re.search(r"header_var|header_handles", name):
        return "types"
    if re.search(r"R2004|2004|section|compress|bfr_|literal|two_byte|page|cfb_|ole2|"
                 r"_private$|xor_|decrypt|classes|objects_handles|secondheader|"
                 r"2ndheader|auxheader|template|objfreespace|filedeplist|security|"
                 r"^dwg_decode$|^dwg_encode$|encode_check_num|write_length|"
                 r"store_R|copy_R|pad_R|is_section|summary|appinfo|revhistory|"
                 r"signature|vbaproject|acds|preview|offset|compress_", name):
        return "container"
    return "types"


LIBREDWG_FILES = {
    # file: (part, direction)
    "src/dwg.spec": ("types", "both"),
    "src/dwg2.spec": ("types", "both"),
    "src/header_variables.spec": ("types", "both"),
    "src/common_entity_data.spec": ("types", "both"),
    "src/common_entity_handle_data.spec": ("types", "both"),
    "src/common_object_handle_data.spec": ("types", "both"),
    "src/insert.spec": ("types", "both"),
    "src/header.spec": ("container", "both"),
    "src/r2004_file_header.spec": ("container", "both"),
    "src/auxheader.spec": ("container", "both"),
    "src/2ndheader.spec": ("old", "both"),
    "src/summaryinfo.spec": ("container", "both"),
    "src/appinfo.spec": ("container", "both"),
    "src/filedeplist.spec": ("container", "both"),
    "src/security.spec": ("container", "both"),
    "src/revhistory.spec": ("container", "both"),
    "src/vbaproject.spec": ("container", "both"),
    "src/objfreespace.spec": ("container", "both"),
    "src/template.spec": ("container", "both"),
    "src/acds.spec": ("container", "both"),
    "src/header_variables_r11.spec": ("old", "both"),
    "src/spec.h": ("types", "both"),
    "src/dwg_spec_shared.h": ("types", "both"),
    "src/dec_macros.h": ("types", "read"),
    "src/enc_macros.h": ("types", "write"),
    "src/bits.c": ("bits", "both"),
    "src/bits.h": ("bits", "both"),
    "src/decode_r2007.c": ("old", "read"),
    "src/decode_r11.c": ("old", "read"),
    "src/encode_r2007.c": ("old", "write"),
    "src/encode_acds.c": ("container", "write"),
    "src/acds.c": ("container", "read"),
    "src/reedsolomon.c": ("old", "both"),
    "src/classes.c": ("container", "both"),
    "src/classes.inc": ("container", "both"),
    "include/dwg.h": ("shared-model", "both"),
}


def libredwg(root: Path):
    parts = {}

    def add(part, direction, rel, t, c):
        key = part if part in ("old", "shared-model") else f"{part}-{direction}"
        row = parts.setdefault(key, {"files": 0, "lines": 0, "code": 0, "list": []})
        row["lines"] += t
        row["code"] += c
        row["list"].append([rel, t])
        row["files"] = len({x[0].split(":")[0] for x in row["list"]})

    for rel, (part, direction) in LIBREDWG_FILES.items():
        path = root / rel
        if path.exists():
            t, c = count(read_lines(path))
            add(part, direction, rel, t, c)
    for rel, direction in (("src/decode.c", "read"), ("src/encode.c", "write")):
        lines = read_lines(root / rel)
        inside = set()
        for name, a, b in c_functions(lines):
            part = libredwg_function_part(name)
            t, c = count(lines[a - 1:b])
            add(part, direction, f"{rel}:{a}-{b} {name}", t, c)
            inside.update(range(a, b + 1))
        rest = [lines[i] for i in range(len(lines)) if i + 1 not in inside]
        t, c = count(rest)
        add("types", direction, f"{rel} (macro e dichiarazioni fuori dalle funzioni)", t, c)
    other = {}
    for rel in ("src/in_dxf.c", "src/out_dxf.c", "src/dynapi.c", "src/print.c",
                "src/free.c", "src/out_json.c", "src/in_json.c"):
        path = root / rel
        if path.exists():
            other[rel] = count(read_lines(path))

    examples = {}
    spec = read_lines(root / "src/dwg.spec")
    header = read_lines(root / "include/dwg.h")
    for typ in ("LINE", "MTEXT"):
        ex = {}
        start = next(i for i, l in enumerate(spec) if l.startswith(f"DWG_ENTITY ({typ})"))
        end = next(i for i in range(start, len(spec)) if spec[i].startswith("DWG_ENTITY_END"))
        ex["spec"] = [{"file": "src/dwg.spec", "lines": [start + 1, end + 1],
                       "count": count(spec[start:end + 1])}]
        s = next(i for i, l in enumerate(header)
                 if re.match(rf"typedef struct _dwg_entity_{typ}\b", l))
        e = next(i for i in range(s, len(header))
                 if re.match(rf"}}\s*Dwg_Entity_{typ}\s*;", header[i]))
        ex["model"] = [{"file": "include/dwg.h", "lines": [s + 1, e + 1],
                        "count": count(header[s:e + 1])}]
        examples[typ] = ex
    return parts, examples, other
