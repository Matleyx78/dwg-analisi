# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
"""Markdown tables of the bench results (in Italian, like the documents)."""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

NAMES = {"acadsharp": "ACadSharp", "libredwg": "LibreDWG"}
KINDS = {"missing": "manca", "extra": "in più", "different": "diverso",
         "close": "quasi", "count": "numero", "type": "tipo"}


def _cell(text) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def _table(head, rows):
    out = ["| " + " | ".join(head) + " |",
           "|" + "|".join("---" for _ in head) + "|"]
    out += ["| " + " | ".join(_cell(c) for c in row) + " |" for row in rows]
    return "\n".join(out) + "\n"


def _codes(counter: Counter, n=4) -> str:
    parts = []
    for key, count in counter.most_common(n):
        code, kind = key.split(":")
        parts.append(f"{code} {KINDS.get(kind, kind)} ×{count}")
    return ", ".join(parts)


def _outcome(r) -> str:
    if r.get("bench_error"):
        return "errore del banco"
    run = r.get("run", {})
    for key in ("read_exception", "dxf_exception"):
        if key in run:
            return ("eccezione in lettura" if key == "read_exception"
                    else "eccezione nel DXF")
    if run.get("exit") not in (0, None):
        return f"uscita {run.get('exit')}"
    if not r.get("compare"):
        return "nessun DXF"
    return "ok"


def _coverage_cell(r) -> str:
    cov = (r.get("coverage") or {}).get("totals")
    if not cov:
        return "—"
    part = f" (+{cov['partial']} parz.)" if cov.get("partial") else ""
    return (f"{cov.get('decoded', 0)}{part} / {cov.get('unknown', 0)} / "
            f"{cov.get('absent', 0)} / {cov.get('not_in_dwg', 0)}")


def _compare_cell(r) -> str:
    t = (r.get("compare") or {}).get("totals")
    if not t:
        return "—"
    return (f"{t.get('equal', 0)} / {t.get('close', 0)} / {t.get('superset', 0)} / "
            f"{t.get('different', 0) + t.get('type', 0)} / {t.get('missing', 0)} / "
            f"{t.get('extra', 0)}")


def _control_cell(r) -> str:
    t = (r.get("control") or {}).get("totals")
    if not t:
        return "—"
    return (f"{t.get('equal', 0)} / {t.get('close', 0)} / {t.get('superset', 0)} / "
            f"{t.get('different', 0) + t.get('type', 0)} / {t.get('missing', 0)}")


def _dwg_cell(r) -> str:
    t = (r.get("dwg") or {}).get("totals")
    if not t:
        return "—"
    return (f"{t.get('ok', 0)} / {t.get('extra', 0)} / {t.get('dwg', 0)} / "
            f"{t.get('unknown', 0)} / {t.get('missing', 0)}")


def _header_cell(r) -> str:
    h = (r.get("compare") or {}).get("header")
    if not h:
        return "—"
    return (f"{h['equal']} / "
            f"{len(h['close']) + len(h['superset']) + len(h['different'])} / "
            f"{len(h['missing'])}")


def _ezdxf_cell(r) -> str:
    e = r.get("ezdxf")
    if not e:
        return "—"
    if not e.get("ok"):
        return "non si apre"
    return f"{e['errors']} err., {e['fixes']} corr."


def write_read(target: Path, results, coherence, versions):
    target.mkdir(parents=True, exist_ok=True)
    _write_summary(target, results)
    _write_types(target, results, versions)
    _write_coherence(target, coherence, versions)
    _write_messages(target, results)
    compact = []
    for r in results:
        compact.append({
            "library": r["library"], "case": r["case"], "version": r["version"],
            "outcome": _outcome(r),
            "run": {k: v for k, v in (r.get("run") or {}).items()
                    if k not in ("notifications", "messages")},
            "autocad_objects": (r.get("autocad") or {}).get("objects"),
            "coverage": (r.get("coverage") or {}).get("totals"),
            "compare": (r.get("compare") or {}).get("totals"),
            "control": (r.get("control") or {}).get("totals"),
            "dwg": (r.get("dwg") or {}).get("totals"),
            "ezdxf": r.get("ezdxf"),
        })
    (target / "dati.json").write_text(
        json.dumps({"results": compact, "coherence": coherence},
                   ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def _write_summary(target, results):
    rows = []
    for r in results:
        run = r.get("run") or {}
        rows.append([
            r["case"], r["version"], (r.get("autocad") or {}).get("objects", "—"),
            NAMES[r["library"]], _outcome(r), run.get("ms", "—"),
            _coverage_cell(r), _compare_cell(r), _control_cell(r), _dwg_cell(r),
            _header_cell(r), _ezdxf_cell(r),
        ])
    text = [
        "# Lettura: riepilogo per file\n",
        "Scritto dalla CI (`bench/run.py read`). Per ogni DWG di prova e per "
        "ogni libreria:\n",
        "- **Letti / sconosciuti / persi / non nel DWG:** gli handle del DXF "
        "gemello di AutoCAD che la libreria ha decodificato, tenuto come "
        "oggetto sconosciuto o non ha nel documento letto (ACadSharp: oggetti "
        "del `CadDocument`; LibreDWG: `dwgread -O JSON`, «parz.» = decodificati "
        "con bit avanzati). «Non nel DWG» = nessuna delle due librerie trova "
        "l'handle nel DWG: AutoCAD scrive quegli oggetti solo nel DXF, o nel "
        "DWG con altri handle (gli «oggetti in più» del confronto).",
        "- **DXF:** il DXF scritto dalla libreria (ACadSharp `DxfWriter`, "
        "LibreDWG `dwg2dxf`) confrontato per handle con il gemello: uguali / "
        "quasi (solo numeri entro 1e-6) / con codici in più (la libreria "
        "aggiunge solo valori facoltativi che AutoCAD non scrive) / diversi / "
        "assenti / oggetti in più. "
        "Tolleranza 1e-9, ADR 0018 di Tecnigrafo, punto 6.",
        "- **Controllo DXF→DXF:** la stessa libreria legge il gemello di "
        "AutoCAD e lo riscrive in DXF (ACadSharp `DxfReader` + `DxfWriter`, "
        "LibreDWG `dxfwrite`); stesse colonne, senza gli oggetti in più.",
        "- **Dal DWG: ok / solo in più / con differenze / sconosciuti / "
        "persi:** per ogni oggetto del gemello, le differenze del DXF che il "
        "controllo non ha (codice di gruppo e genere): quelle sono della "
        "lettura del DWG, le altre della via DXF. «Solo in più» = dal DWG "
        "arrivano solo codici che AutoCAD non scrive (o numeri entro 1e-6); "
        "«sconosciuti» e «persi» = l'oggetto non è decodificato o non c'è nel "
        "documento letto (esclusi quelli non nel DWG).",
        "- **HEADER:** variabili uguali / diverse / assenti.",
        "- **ezdxf:** il DXF della libreria aperto con `ezdxf.recover`: errori "
        "e correzioni dell'auditor.\n",
        _table(["File", "Versione", "Oggetti AutoCAD", "Libreria", "Esito", "ms",
                "Letti / sconosciuti / persi / non nel DWG",
                "DXF: uguali / quasi / codici in più / diversi / assenti / oggetti in più",
                "Controllo DXF→DXF",
                "Dal DWG: ok / solo in più / con differenze / sconosciuti / persi",
                "HEADER", "ezdxf"], rows),
    ]
    (target / "riepilogo.md").write_text("\n".join(text), encoding="utf-8")


def _write_types(target, results, versions):
    agg = defaultdict(lambda: defaultdict(Counter))  # lib -> type -> counter
    codes = defaultdict(lambda: defaultdict(Counter))
    dwg_codes = defaultdict(lambda: defaultdict(Counter))
    header_bad = defaultdict(Counter)
    classes_missing = defaultdict(Counter)
    for r in results:
        if r["version"] not in versions:
            continue
        lib = r["library"]
        for otype, row in ((r.get("coverage") or {}).get("by_type") or {}).items():
            for k, v in row.items():
                agg[lib][otype]["cov_" + k] += v
        comp = r.get("compare") or {}
        for otype, row in (comp.get("by_type") or {}).items():
            for k in ("autocad", "equal", "close", "superset", "different",
                      "missing", "type"):
                agg[lib][otype][k] += row.get(k, 0)
            codes[lib][otype].update(row.get("codes", {}))
        dwg = r.get("dwg") or {}
        for otype, row in (dwg.get("by_type") or {}).items():
            for k in ("ok", "extra", "dwg", "unknown", "missing"):
                agg[lib][otype]["dwg_" + k] += row.get(k, 0)
            dwg_codes[lib][otype].update(row.get("codes", {}))
        h = comp.get("header") or {}
        for name in h.get("missing", []):
            header_bad[lib][f"{name} (manca)"] += 1
        for name in h.get("different", []):
            header_bad[lib][f"{name} (diversa)"] += 1
        for name in (comp.get("classes") or {}).get("missing", []):
            classes_missing[lib][name] += 1

    types = sorted({t for lib in agg for t in agg[lib]})
    text = [
        "# Lettura: tabella per tipo di oggetto\n",
        "Scritto dalla CI. Somme su tutti i DWG di prova nelle versioni "
        f"{', '.join(versions)}; i tipi sono quelli del DXF gemello di AutoCAD. "
        "Le colonne sono spiegate in [riepilogo.md](riepilogo.md); «codici» "
        "sono i codici di gruppo che più spesso non tornano, con il genere di "
        "differenza e il numero di oggetti.\n",
        "## Confronto\n",
    ]
    rows = []
    for t in types:
        a, l = agg["acadsharp"][t], agg["libredwg"][t]
        n = a["autocad"] or l["autocad"] or a["cov_autocad"] or l["cov_autocad"]
        rows.append([t, n,
                     f"{a['cov_decoded']}/{a['cov_unknown']}/{a['cov_absent']}",
                     f"{l['cov_decoded'] + l['cov_partial']}/{l['cov_unknown']}/{l['cov_absent']}",
                     a["cov_not_in_dwg"] or l["cov_not_in_dwg"],
                     f"{a['dwg_ok']}/{a['dwg_extra']}/{a['dwg_dwg']}",
                     f"{l['dwg_ok']}/{l['dwg_extra']}/{l['dwg_dwg']}"])
    text.append(_table(["Tipo", "AutoCAD", "ACadSharp letti/sconosc./persi",
                        "LibreDWG letti/sconosc./persi", "non nel DWG",
                        "ACadSharp dal DWG ok/in più/diff.",
                        "LibreDWG dal DWG ok/in più/diff."], rows))
    for lib in ("acadsharp", "libredwg"):
        text.append(f"## {NAMES[lib]}\n")
        rows = []
        for t in types:
            c = agg[lib][t]
            rows.append([t, c["autocad"] or c["cov_autocad"], c["cov_decoded"],
                         c["cov_partial"], c["cov_unknown"], c["cov_absent"],
                         c["cov_not_in_dwg"],
                         c["equal"], c["close"], c["superset"],
                         c["different"] + c["type"],
                         c["missing"], _codes(codes[lib][t]),
                         c["dwg_ok"], c["dwg_extra"], c["dwg_dwg"],
                         _codes(dwg_codes[lib][t])])
        text.append(_table(["Tipo", "AutoCAD", "letti", "parziali", "sconosciuti",
                            "persi", "non nel DWG", "DXF uguali", "quasi", "codici in più", "diversi",
                            "assenti", "codici", "dal DWG ok", "dal DWG solo in più",
                            "dal DWG diff.", "codici dal DWG"], rows))
        if header_bad[lib]:
            text.append(f"Variabili HEADER che più spesso non tornano "
                        f"(numero di file): "
                        + ", ".join(f"`{k}` ×{v}"
                                    for k, v in header_bad[lib].most_common(30))
                        + ".\n")
        if classes_missing[lib]:
            text.append("Classi del gemello assenti nel DXF: "
                        + ", ".join(f"`{k}` ×{v}"
                                    for k, v in classes_missing[lib].most_common())
                        + ".\n")
    (target / "per-tipo.md").write_text("\n".join(text), encoding="utf-8")


def _write_coherence(target, coherence, versions):
    text = [
        "# Lettura: coerenza fra le versioni\n",
        f"Scritto dalla CI. Per ogni disegno e libreria, gli handle presenti nei "
        f"gemelli {', '.join(versions)}: quanti hanno lo stesso esito nelle "
        "tre versioni e, per quelli che no, i primi esempi (handle ed esito in "
        "ogni versione). L'esito è quello della colonna «Dal DWG» di "
        "[riepilogo.md](riepilogo.md): `ok`, `extra` (dal DWG solo codici in "
        "più), `dwg` (altre differenze dalla lettura del DWG), `missing` "
        "(perso solo dalla via DWG) o `not_in_dwg`.\n",
    ]
    for lib in ("acadsharp", "libredwg"):
        text.append(f"## {NAMES[lib]}\n")
        rows = []
        for case, c in sorted((coherence.get(lib) or {}).items()):
            ex = "; ".join(f"{e[0]}: {'/'.join(e[1:])}" for e in c["examples"][:5])
            rows.append([case, c["common"], c["inconsistent"], ex])
        text.append(_table(["Disegno", "Handle comuni", "Esiti diversi", "Esempi"],
                           rows))
    (target / "coerenza.md").write_text("\n".join(text), encoding="utf-8")


def _write_messages(target, results):
    text = ["# Lettura: messaggi delle librerie\n",
            "Scritto dalla CI. Notifiche di ACadSharp e righe d'errore di "
            "`dwg2dxf`, con i numeri sostituiti da `#`, sommate su tutti i file. "
            "I log per file sono in `log/`.\n"]
    for lib, key in (("acadsharp", "notifications"), ("libredwg", "messages")):
        total = Counter()
        files = Counter()
        for r in results:
            if r["library"] != lib:
                continue
            msgs = (r.get("run") or {}).get(key) or {}
            total.update(msgs)
            files.update(msgs.keys())
        text.append(f"## {NAMES[lib]}\n")
        rows = [[m, n, files[m]] for m, n in total.most_common(60)]
        text.append(_table(["Messaggio", "Volte", "File"], rows))
    (target / "messaggi.md").write_text("\n".join(text), encoding="utf-8")


def _write_outcome(w) -> str:
    for key in ("read_exception", "write_exception"):
        if key in w:
            return ("eccezione in lettura" if key == "read_exception"
                    else "eccezione in scrittura")
    if w.get("exit") not in (0, None):
        return f"uscita {w.get('exit')}" + (" (file scritto)" if w.get("bytes") else "")
    if not w.get("bytes"):
        return "nessun file"
    return "ok"


def _reread_cell(res) -> str:
    if res is None:
        return "—"
    if res.get("bench_error"):
        return "errore del banco"
    run = res.get("run") or {}
    for key in ("read_exception", "dxf_exception"):
        if key in run:
            return "eccezione"
    if run.get("exit") not in (0, None):
        head = f"uscita {run.get('exit')}"
    else:
        head = "ok"
    t = (res.get("compare") or {}).get("totals")
    if not t:
        return head + ", nessun DXF"
    return (f"{head}: {t.get('equal', 0)} / {t.get('close', 0) + t.get('superset', 0)} / "
            f"{t.get('different', 0) + t.get('type', 0)} / {t.get('missing', 0)} / "
            f"{t.get('extra', 0)}")


def write_write(target: Path, writes, libraries):
    target.mkdir(parents=True, exist_ok=True)
    rows = []
    for w in writes:
        rows.append([w["case"], w["version"], NAMES[w["writer"]], w["source"].upper(),
                     _write_outcome(w), w.get("bytes", "—"), w.get("ms", "—")]
                    + [_reread_cell((w.get("reread") or {}).get(r)) for r in libraries])
    text = [
        "# Scrittura: riepilogo per file\n",
        "Scritto dalla CI (`bench/run.py write`). Ogni libreria riscrive ogni "
        "DWG di prova 2010, 2013 e 2018 nella stessa versione, partendo dal DWG "
        "(ACadSharp `DwgReader` + `DwgWriter`, LibreDWG `dwgrewrite`) e dal DXF "
        "gemello di AutoCAD (ACadSharp `DxfReader` + `DwgWriter`, LibreDWG "
        "`dxf2dwg`). I file scritti sono in [`dwg/`](dwg/), elencati con gli "
        "hash in [elenco.md](elenco.md).\n",
        "**Riletto da:** la libreria rilegge il DWG scritto e ne fa il DXF, "
        "confrontato per handle con il DXF che la stessa libreria fa dal DWG "
        "originale di AutoCAD: uguali / quasi o con codici in più / diversi / "
        "persi / in più. Dal DXF, gli oggetti che AutoCAD ha scritto solo nel "
        "DWG o solo nel DXF, con handle diversi (i dati di round-trip dei 2010 "
        "e 2013, § 2.4 di `docs/analisi.md`), non contano né fra i persi né "
        "fra quelli in più. Ciò che cambia l'ha cambiato lo scrittore (o, dal "
        "DXF, il lettore DXF). Un file che la libreria che l'ha scritto rilegge "
        "uguale ma l'altra no è un indizio, non una prova: il giudice è "
        "AutoCAD (passo 4).\n",
        _table(["File", "Versione", "Scrittore", "Da", "Esito", "Byte", "ms"]
               + [f"Riletto da {NAMES[r]}" for r in libraries], rows),
    ]
    (target / "riepilogo.md").write_text("\n".join(text), encoding="utf-8")

    # Per type, per writer and source, summed over the files.
    text = [
        "# Scrittura: tabella per tipo di oggetto\n",
        "Scritto dalla CI. Per ogni scrittore e fonte, la somma su tutti i file "
        "riscritti: per tipo, gli oggetti del DXF che il lettore fa dal DWG "
        "originale e come tornano dopo la riscrittura (uguali / quasi o con "
        "codici in più / diversi / persi), riletti con ciascuna libreria.\n",
    ]
    for writer in libraries:
        for source in ("dwg", "dxf"):
            agg = defaultdict(Counter)
            for w in writes:
                if w["writer"] != writer or w["source"] != source:
                    continue
                for reader in libraries:
                    res = (w.get("reread") or {}).get(reader) or {}
                    for t, row in ((res.get("compare") or {}).get("by_type") or {}).items():
                        for k in ("autocad", "equal", "close", "superset", "different",
                                  "missing", "type"):
                            agg[t][reader + k] += row.get(k, 0)
            text.append(f"## {NAMES[writer]}, da {source.upper()}\n")
            rows = []
            for t in sorted(agg):
                c = agg[t]
                row = [t]
                for r in libraries:
                    row.append(f"{c[r + 'autocad']}: {c[r + 'equal']} / "
                               f"{c[r + 'close'] + c[r + 'superset']} / "
                               f"{c[r + 'different'] + c[r + 'type']} / {c[r + 'missing']}")
                rows.append(row)
            text.append(_table(["Tipo"] + [f"Riletto da {NAMES[r]}: oggetti: uguali / "
                                           f"quasi / diversi / persi" for r in libraries],
                               rows))
    (target / "per-tipo.md").write_text("\n".join(text), encoding="utf-8")

    # Messages of the writers.
    text = ["# Scrittura: messaggi degli scrittori\n",
            "Scritto dalla CI. Notifiche di ACadSharp e righe di avviso o "
            "d'errore di `dwgrewrite` e `dxf2dwg`, con i numeri sostituiti da "
            "`#`, sommate sui file. I log per file sono in `log/`.\n"]
    for writer in libraries:
        for source in ("dwg", "dxf"):
            total, files = Counter(), Counter()
            for w in writes:
                if w["writer"] == writer and w["source"] == source:
                    total.update(w.get("messages") or {})
                    files.update((w.get("messages") or {}).keys())
            text.append(f"## {NAMES[writer]}, da {source.upper()}\n")
            text.append(_table(["Messaggio", "Volte", "File"],
                               [[m, n, files[m]] for m, n in total.most_common(40)]))
    (target / "messaggi.md").write_text("\n".join(text), encoding="utf-8")

    # The list for the session with AutoCAD.
    listed = [w for w in writes if w.get("bytes")]
    rows = [[w["path"], NAMES[w["writer"]], w["source"].upper(), w["case"], w["version"],
             w["bytes"], w["sha256"]] for w in listed]
    text = ["# Scrittura: elenco dei DWG riscritti\n",
            "Scritto dalla CI. I DWG da aprire con AutoCAD nel passo 4, con i "
            "percorsi dentro `risultati/` e lo SHA-256; lo stesso elenco, per gli "
            "script, è in [elenco.json](elenco.json).\n",
            _table(["File", "Scrittore", "Da", "Disegno", "Versione", "Byte", "SHA-256"],
                   rows)]
    (target / "elenco.md").write_text("\n".join(text), encoding="utf-8")
    (target / "elenco.json").write_text(json.dumps(
        [{"file": w["path"], "writer": w["writer"], "source": w["source"],
          "case": w["case"], "version": w["version"], "bytes": w["bytes"],
          "sha256": w["sha256"]} for w in listed], indent=1) + "\n", encoding="utf-8")
