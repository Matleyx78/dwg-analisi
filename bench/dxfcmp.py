# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
"""Compare two DXF files object by object, keyed by handle.

The reference is the DXF twin that AutoCAD saved in the same session as the
DWG; the candidate is the DXF that a library wrote after reading the DWG.

Tags are loaded with ezdxf's low-level loader. Inside an object the tags are
compared code by code: the values of each group code, in order. Floats are
equal within the absolute tolerance of tecnigrafo ADR 0018, point 6 (1e-9),
"close" within 1e-6 relative; integers and handles are compared as numbers,
strings exactly. The order of different codes and the subclass markers are
not judged separately (a missing marker shows as a missing 100 value): two
writers differ in order far more often than in content.
"""

from __future__ import annotations

import math
from collections import Counter, defaultdict

try:  # ezdxf is the tag loader of the bench; the fallback keeps it robust.
    from ezdxf.lldxf.tagger import ascii_tags_loader
except ImportError:  # pragma: no cover
    ascii_tags_loader = None

TOLERANCE = 1e-9  # replaced by run.py with the value of versions.env
CLOSE = 1e-6
MAX_EXAMPLES = 5
MAX_VALUE = 80


def _ranges(*pairs):
    out = set()
    for lo, hi in pairs:
        out.update(range(lo, hi + 1))
    return frozenset(out)


FLOAT_CODES = _ranges((10, 59), (110, 149), (210, 239), (460, 469), (1010, 1059))
INT_CODES = _ranges((60, 99), (160, 179), (270, 299), (370, 389), (400, 409),
                    (420, 429), (440, 459), (1060, 1071))
HANDLE_CODES = _ranges((5, 5), (105, 105), (320, 369), (390, 399), (480, 481),
                       (1005, 1005))
BINARY_CODES = _ranges((310, 319), (1004, 1004))


def _own_loader(stream):
    while True:
        code = stream.readline()
        if not code:
            return
        value = stream.readline()
        try:
            yield int(code.strip()), value.rstrip("\r\n")
        except ValueError:
            return


def load_tags(path):
    """Return the list of (code, value string) of an ASCII DXF file."""
    with open(path, "r", encoding="utf-8", errors="surrogateescape") as stream:
        if ascii_tags_loader is not None:
            try:
                return [(t.code, str(t.value).rstrip("\r\n"))
                        for t in ascii_tags_loader(stream)], "ezdxf"
            except Exception:  # noqa: BLE001 - malformed output, read it again
                stream.seek(0)
        return list(_own_loader(stream)), "fallback"


class Dxf:
    """A DXF file split into header variables, classes and handled objects."""

    def __init__(self, path):
        tags, self.loader = load_tags(path)
        self.header = {}        # $NAME -> list of (code, value)
        self.classes = set()    # dxf names
        self.objects = {}       # handle -> (type, section, list of (code, value))
        self.no_handle = Counter()
        self.duplicates = 0
        section = None
        current = None
        i = 0
        n = len(tags)
        while i < n:
            code, value = tags[i]
            if code == 0 and value == "SECTION" and i + 1 < n:
                section = tags[i + 1][1]
                i += 2
                continue
            if code == 0 and value in ("ENDSEC", "EOF"):
                section = None
                i += 1
                continue
            if section == "HEADER":
                if code == 9:
                    current = self.header.setdefault(value, [])
                elif current is not None:
                    current.append((code, value))
                i += 1
                continue
            if code != 0:
                i += 1
                continue
            j = i + 1
            while j < n and tags[j][0] != 0:
                j += 1
            body = tags[i + 1:j]
            if section == "CLASSES":
                for c, v in body:
                    if c == 1:
                        self.classes.add(v)
                        break
            elif section is not None:
                handle = None
                for c, v in body:
                    if c in (5, 105):
                        handle = norm_handle(v)
                        break
                if handle is None:
                    self.no_handle[value] += 1
                elif handle in self.objects:
                    self.duplicates += 1
                else:
                    rest = [(c, v) for c, v in body if c not in (5, 105)]
                    self.objects[handle] = (value, section, rest)
            i = j

    def types(self):
        return Counter(t for t, _, _ in self.objects.values())


def norm_handle(value):
    value = value.strip().upper().lstrip("0")
    return value or "0"


def _num(value, kind):
    try:
        return kind(value.strip())
    except ValueError:
        return None


def compare_value(code, a, b):
    """Return None when equal, 'close' or 'different'."""
    if code in FLOAT_CODES:
        x, y = _num(a, float), _num(b, float)
        if x is None or y is None:
            return None if a.strip() == b.strip() else "different"
        if x == y or abs(x - y) <= TOLERANCE:
            return None
        if math.isfinite(x) and math.isfinite(y) and \
                abs(x - y) <= CLOSE * max(1.0, abs(x), abs(y)):
            return "close"
        return "different"
    if code in INT_CODES:
        x, y = _num(a, int), _num(b, int)
        if x is not None and x == y:
            return None
        return None if a.strip() == b.strip() else "different"
    if code in HANDLE_CODES:
        return None if norm_handle(a) == norm_handle(b) else "different"
    if code in BINARY_CODES:
        return None if a.strip().upper() == b.strip().upper() else "different"
    return None if a == b else "different"



def _by_code(tags):
    out = defaultdict(list)
    for code, value in tags:
        out[code].append(value)
    return out


def _short(value):
    return value if len(value) <= MAX_VALUE else value[:MAX_VALUE] + "…"


def compare_tags(ref, cand):
    """Compare two tag lists code by code.

    Returns (status, issues) where status is 'equal', 'close' (numbers
    within 1e-6 only), 'superset' (the candidate only adds codes, as writers
    do with optional values that AutoCAD leaves out) or 'different', and issues is a list of (code, kind, reference, candidate)."""
    a, b = _by_code(ref), _by_code(cand)
    issues = []
    for code in sorted(set(a) | set(b)):
        va, vb = a.get(code, []), b.get(code, [])
        if not vb:
            issues.append((code, "missing", _short(va[0]), None))
            continue
        if not va:
            issues.append((code, "extra", None, _short(vb[0])))
            continue
        for x, y in zip(va, vb):
            kind = compare_value(code, x, y)
            if kind:
                issues.append((code, kind, _short(x), _short(y)))
                break
        if len(va) != len(vb):
            issues.append((code, "count", str(len(va)), str(len(vb))))
    if not issues:
        return "equal", issues
    kinds = {kind for _, kind, _, _ in issues}
    if kinds == {"close"}:
        return "close", issues
    if kinds <= {"close", "extra"}:
        return "superset", issues
    return "different", issues


def compare(ref: Dxf, cand: Dxf):
    """Compare a library DXF with the AutoCAD twin.

    Returns a JSON-ready summary and, for every reference handle, its status
    and the set of (code, kind) of its issues."""
    details = {}
    by_type = defaultdict(lambda: {
        "autocad": 0, "equal": 0, "close": 0, "superset": 0, "different": 0,
        "missing": 0, "type": 0, "codes": Counter(), "examples": []})
    for handle, (otype, _section, tags) in ref.objects.items():
        row = by_type[otype]
        row["autocad"] += 1
        other = cand.objects.get(handle)
        if other is None:
            status, issues = "missing", [(0, "missing", otype, None)]
        elif other[0] != otype:
            status, issues = "type", [(0, "type", otype, other[0])]
        else:
            status, issues = compare_tags(tags, other[2])
        details[handle] = (status, frozenset((c, k) for c, k, _, _ in issues))
        row[status] += 1
        if status == "missing":
            continue
        for code, kind, _, _ in issues:
            row["codes"][f"{code}:{kind}"] += 1
        if issues and len(row["examples"]) < MAX_EXAMPLES:
            row["examples"].append({
                "handle": handle,
                "issues": [list(x) for x in issues[:12]],
            })

    extra = Counter(cand.objects[h][0] for h in cand.objects
                    if h not in ref.objects)

    header = {"equal": 0, "close": [], "superset": [], "different": [],
              "missing": [], "extra": sorted(set(cand.header) - set(ref.header))}
    header_examples = {}
    for name, tags in ref.header.items():
        if name not in cand.header:
            header["missing"].append(name)
            continue
        status, issues = compare_tags(tags, cand.header[name])
        if status == "equal":
            header["equal"] += 1
        else:
            header[status].append(name)
            header_examples[name] = [list(x) for x in issues[:4]]

    totals = Counter()
    for row in by_type.values():
        for key in ("autocad", "equal", "close", "superset", "different",
                    "missing", "type"):
            totals[key] += row[key]
    totals["extra"] = sum(extra.values())

    summary = {
        "loader": [ref.loader, cand.loader],
        "totals": dict(totals),
        "by_type": {t: {**{k: v for k, v in row.items() if k != "codes"},
                        "codes": dict(row["codes"].most_common(8))}
                    for t, row in sorted(by_type.items())},
        "extra_by_type": dict(extra),
        "header": header,
        "header_examples": header_examples,
        "classes": {"missing": sorted(ref.classes - cand.classes),
                    "extra": sorted(cand.classes - ref.classes)},
        "no_handle": dict(cand.no_handle),
        "duplicates": cand.duplicates,
    }
    return summary, details


def attribute(ref: Dxf, cand: Dxf, main: dict, control: dict | None):
    """Separate the issues that come from reading the DWG.

    main: details of the library DXF written from the DWG; control: details
    of the DXF the same library wrote from the AutoCAD twin (DXF -> DXF), or
    None when the control failed. An issue (code, kind) of an object is
    "from the DWG" when the control does not show it for the same object:
    what both paths show belongs to the DXF writer (or the DXF reader), not to
    the DWG reader.

    Returns a JSON-ready summary and the verdict of every handle: 'ok' (no
    issue from the DWG), 'extra' (from the DWG only codes that AutoCAD does
    not write, or numbers within 1e-6), 'dwg' (other issues) or 'missing'
    (only the DWG path lost the object)."""
    verdicts = {}
    by_type = defaultdict(lambda: {"autocad": 0, "ok": 0, "extra": 0, "dwg": 0,
                                   "missing": 0, "codes": Counter(),
                                   "examples": []})
    for handle, (otype, _section, tags) in ref.objects.items():
        row = by_type[otype]
        row["autocad"] += 1
        status, keys = main[handle]
        cstatus, ckeys = (control or {}).get(handle, ("missing", frozenset()))
        if control is None:
            own = keys
        elif status == "missing":
            own = frozenset() if cstatus == "missing" else keys
        else:
            own = keys - ckeys
        if not own:
            verdict = "ok"
        elif status == "missing":
            verdict = "missing"
        elif all(kind in ("extra", "close") for _, kind in own):
            verdict = "extra"
        else:
            verdict = "dwg"
        verdicts[handle] = verdict
        row[verdict] += 1
        if verdict not in ("dwg", "extra"):
            continue
        for code, kind in own:
            row["codes"][f"{code}:{kind}"] += 1
        if len(row["examples"]) < MAX_EXAMPLES:
            other = cand.objects.get(handle)
            if other is not None and other[0] == otype:
                _, issues = compare_tags(tags, other[2])
                issues = [list(x) for x in issues if (x[0], x[1]) in own]
            else:
                issues = [[c, k, None, None] for c, k in sorted(own)]
            row["examples"].append({"handle": handle, "issues": issues[:12]})
    totals = Counter()
    for row in by_type.values():
        for key in ("autocad", "ok", "extra", "dwg", "missing"):
            totals[key] += row[key]
    summary = {
        "control": control is not None,
        "totals": dict(totals),
        "by_type": {t: {**{k: v for k, v in row.items() if k != "codes"},
                        "codes": dict(row["codes"].most_common(8))}
                    for t, row in sorted(by_type.items())},
    }
    return summary, verdicts
