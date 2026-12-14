#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
"""The method of the holes (tecnigrafo#1075) on TABLESTYLE.

For every DWG of the dwg-stile-tabella group (the base in 2010, 2013 and 2018
and the variants with one parameter each, in 2018) it reads the raw bits of
each TABLESTYLE, decodes them field by field with the layout of
tablestyle.py, and writes:

- whether the layout reads every bit of the three streams of the object;
- which fields change from the base to each variant, with stream and bit;
- whether the translation of the fields to the DXF (legacy codes of
  TABLESTYLE and the CELLSTYLEMAP object) gives the DXF twin of AutoCAD.

It also reads the TABLESTYLE of the DWG files that the two libraries
rewrote (risultati/aggiunte-<n>/scrittura/dwg/) and compares the DXF files
that AutoCAD saved from the rewritten DWG files with those it saved from the
originals (risultati/autocad-aggiunte-<n>/dxf/), object by object: AutoCAD
accepts a wrong value when it is encoded well, and only this comparison
finds it.

    bench/holes/run.py --data <dxf-test-file>/dwg --out risultati/buchi \
        [--rewritten risultati/aggiunte-2/scrittura/dwg] \
        [--autocad risultati/autocad-aggiunte-2/dxf]
"""

import argparse
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dwgfile import DwgFile  # noqa: E402
import tablestyle as ts  # noqa: E402

GROUP = 'dwg-stile-tabella'
TOLERANCE = 1e-9


# DXF twin ------------------------------------------------------------------

def read_dxf(path):
    """Handle -> (type, [(code, value)]) of the objects of a DXF."""
    with open(path, encoding='utf-8', errors='replace') as f:
        lines = f.read().split('\n')
    objects, current = {}, None
    for i in range(0, len(lines) - 1, 2):
        code, value = lines[i].strip(), lines[i + 1].rstrip('\r')
        if code == '0':
            current = {'type': value.strip(), 'pairs': [], 'handle': None}
            continue
        if current is None:
            continue
        # the HEADER section has handles too ($HANDSEED and others): only
        # the objects of the other sections count
        if (current['handle'] is None and code in ('5', '105')
                and current['type'] != 'SECTION'):
            current['handle'] = value.strip().upper()
            objects[current['handle']] = current
            continue
        current['pairs'].append((int(code), value))
    return objects


def after_marker(pairs, marker):
    for i, (code, value) in enumerate(pairs):
        if code == 100 and value.strip() == marker:
            return pairs[i + 1:]
    return []


def same(code, expected, actual):
    if isinstance(expected, float):
        try:
            return abs(float(actual) - expected) <= TOLERANCE
        except ValueError:
            return False
    if isinstance(expected, int):
        try:
            return int(actual) == expected
        except ValueError:
            return False
    if code == 340:
        return actual.strip().upper() == str(expected).upper()
    return actual == expected


def compare(expected, actual):
    issues = []
    for k in range(max(len(expected), len(actual))):
        e = expected[k] if k < len(expected) else None
        a = actual[k] if k < len(actual) else None
        if e is None or a is None or e[0] != a[0] or not same(e[0], e[1], a[1]):
            issues.append({'pos': k, 'atteso': e, 'gemello': a})
    return issues


# one file ------------------------------------------------------------------

def study(dwg_path, dxf_path):
    dwg = DwgFile(open(dwg_path, 'rb').read())
    dxf = read_dxf(dxf_path)
    names = {h: o for h, o in dxf.items()}
    style_names = {h: next((v for c, v in o['pairs'] if c == 2), '?')
                   for h, o in dxf.items() if o['type'] == 'STYLE'}
    dict_names = {}
    for o in dxf.values():
        if o['type'] != 'DICTIONARY':
            continue
        pairs = o['pairs']
        for k in range(len(pairs) - 1):
            if pairs[k][0] == 3 and pairs[k + 1][0] in (350, 360):
                dict_names[pairs[k + 1][1].strip().upper()] = pairs[k][1]
    result = {'versione': dwg.version, 'stili': {}}
    for handle, obj in sorted(names.items(), key=lambda x: int(x[0], 16)):
        if obj['type'] != 'TABLESTYLE':
            continue
        raw, handle_bits = dwg.raw_object(int(handle, 16))
        dec = ts.TableStyle(raw, handle_bits, dwg.version, int(handle, 16)).decode()
        entry = {
            'nome': dict_names.get(handle, '?'), 'byte': len(raw),
            'bit_handle': handle_bits,
            'bit_testi': (dec.s.end - dec.s.start) if dec.s else 0,
            'avanzati': dec.leftover(), 'errore': dec.error, 'campi': dec.log,
        }
        if dec.error is None:
            legacy = ts.legacy_codes(dec.obj, style_names)
            twin = after_marker(obj['pairs'], 'AcDbTableStyle')
            entry['dxf_tablestyle'] = {'codici': len(legacy),
                                       'diversi': compare(legacy, twin)}
            xdic = next((v.strip().upper() for c, v in obj['pairs'] if c == 360), None)
            csm = None
            if xdic in dxf:
                pairs = dxf[xdic]['pairs']
                for k in range(len(pairs) - 1):
                    if pairs[k][1] == 'ACAD_ROUNDTRIP_2008_TABLESTYLE_CELLSTYLEMAP':
                        csm = pairs[k + 1][1].strip().upper()
            if csm in dxf:
                mapped = ts.cellstylemap_codes(dec.obj)
                twin = after_marker(dxf[csm]['pairs'], 'AcDbCellStyleMap')
                entry['dxf_cellstylemap'] = {'handle': csm, 'codici': len(mapped),
                                             'diversi': compare(mapped, twin)}
        result['stili'][handle] = entry
    return result


def fields(entry):
    return {r['field']: r for r in entry['campi']}


def field_diff(a, b):
    fa, fb = fields(a), fields(b)
    out = []
    for name in dict.fromkeys(list(fa) + list(fb)):
        ra, rb = fa.get(name), fb.get(name)
        va = ra['value'] if ra else None
        vb = rb['value'] if rb else None
        if va != vb:
            where = rb or ra
            out.append({'campo': name, 'base': va, 'variante': vb,
                        'flusso': where['stream'], 'bit': where['bit'],
                        'bit_lunghezza': where['bits'], 'tipo': where['type']})
    return out


def rewritten_tablestyles(rewritten_dir, originals):
    """Fields of TABLESTYLE that each library changes when it rewrites."""
    out = {}
    for path in sorted(glob.glob(os.path.join(rewritten_dir, '*', '*', f'{GROUP}-*.dwg'))):
        writer = os.path.relpath(os.path.dirname(path), rewritten_dir)
        name = os.path.basename(path)[:-4]
        if name not in originals:
            continue
        dwg = DwgFile(open(path, 'rb').read())
        entry = {}
        for handle, orig in originals[name]['stili'].items():
            try:
                raw, bits = dwg.raw_object(int(handle, 16))
            except KeyError:
                entry[handle] = {'errore': 'oggetto assente'}
                continue
            dec = ts.TableStyle(raw, bits, dwg.version, int(handle, 16)).decode()
            entry[handle] = {'errore': dec.error, 'avanzati': dec.leftover(),
                             'diversi': field_diff(orig, {'campi': dec.log})}
        out.setdefault(writer, {})[name] = entry
    return out


def _norm(pairs):
    out = []
    for code, value in pairs:
        value = value.strip()
        try:
            value = float(value)
        except ValueError:
            pass
        out.append((code, value))
    return out


def _equal_pairs(a, b):
    if len(a) != len(b):
        return False
    for (ca, va), (cb, vb) in zip(a, b):
        if ca != cb:
            return False
        if isinstance(va, float) and isinstance(vb, float):
            if abs(va - vb) > TOLERANCE:
                return False
        elif va != vb:
            return False
    return True


def _codes_diff(a, b):
    """Group codes whose values differ between two objects (multiset view)."""
    ca = [(c, v) for c, v in a]
    cb = [(c, v) for c, v in b]
    codes = set()
    for code in {c for c, _ in ca} | {c for c, _ in cb}:
        va = [v for c, v in ca if c == code]
        vb = [v for c, v in cb if c == code]
        if len(va) != len(vb) or not _equal_pairs([(code, x) for x in va],
                                                  [(code, x) for x in vb]):
            codes.add(code)
    return sorted(codes)


def autocad_compare(autocad_dir):
    """DXF of AutoCAD from each rewritten DWG against that from the original."""
    out = {}
    for path in sorted(glob.glob(os.path.join(autocad_dir, 'riscritti', '*', '*', '*.dxf'))):
        writer = os.path.relpath(os.path.dirname(path),
                                 os.path.join(autocad_dir, 'riscritti'))
        name = os.path.basename(path)
        original = os.path.join(autocad_dir, 'originali', name)
        if not os.path.exists(original):
            continue
        a, b = read_dxf(original), read_dxf(path)
        by_type = {}
        for handle, obj in a.items():
            t = by_type.setdefault(obj['type'], {'uguali': 0, 'diversi': 0,
                                                 'persi': 0, 'in_piu': 0,
                                                 'esempi': {}})
            if handle not in b:
                t['persi'] += 1
                continue
            pa, pb = _norm(obj['pairs']), _norm(b[handle]['pairs'])
            if _equal_pairs(pa, pb):
                t['uguali'] += 1
            else:
                t['diversi'] += 1
                if len(t['esempi']) < 6:
                    t['esempi'][handle] = _codes_diff(pa, pb)
        for handle, obj in b.items():
            if handle not in a:
                by_type.setdefault(obj['type'], {'uguali': 0, 'diversi': 0,
                                                 'persi': 0, 'in_piu': 0,
                                                 'esempi': {}})['in_piu'] += 1
        out.setdefault(writer, {})[name[:-4]] = by_type
    return out


# report --------------------------------------------------------------------

def fmt(value):
    if isinstance(value, float):
        return repr(value)
    if isinstance(value, int) and (value > 0xFFFF or value < -0xFFFF):
        return f'{value} (0x{value & 0xFFFFFFFF:08X})'
    return '' if value is None else str(value)


def code_of(field):
    name = re.sub(r'\[\d+\]', '', field)
    for prefix in ('table.', 'style.'):
        if name.startswith(prefix):
            name = name[len(prefix):]
    name = re.sub(r'^border\.', 'border.', name)
    if name.startswith('margin.'):
        name = 'margin'
    for suffix in ('.index', '.rgb', '.flag', '.name', '.book'):
        if name.endswith(suffix) and name[:-len(suffix)] in ts.CELL_CODES:
            return f'{ts.CELL_CODES[name[:-len(suffix)]]} ({suffix[1:]})'
    code = ts.CELL_CODES.get(name)
    return '' if code is None else str(code)


def write_report(out_dir, results, data_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'tablestyle.json'), 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=1, ensure_ascii=False)
    files = results['file']
    base_name = f'{GROUP}-base-2018'
    base = files[base_name]
    lines = [
        '# Il buco di `TABLESTYLE`: confronto dei bit',
        '',
        'Scritto dalla CI (`bench/holes/run.py`), con il metodo dei buchi della '
        '[tecnigrafo#1075](https://github.com/Matleyx78/tecnigrafo/issues/1075): '
        'per ogni DWG del gruppo `dwg-stile-tabella` di dxf-test-file '
        f'(commit `{results["commit"]}`) il banco legge i bit di ogni `TABLESTYLE`, '
        'li decodifica campo per campo con la disposizione su cui ACadSharp e '
        'LibreDWG concordano (`bench/holes/tablestyle.py`), e li confronta con la '
        'base e con il DXF gemello di AutoCAD.',
        '',
        '- **Bit avanzati:** i bit di ogni flusso dell\'oggetto (dati, testi, '
        'handle) che la disposizione non legge. 0 nei dati e nei testi vuol dire '
        'che la disposizione spiega tutto l\'oggetto; nel flusso degli handle '
        'restano i bit di riempimento fino al byte.',
        '- **DXF:** i campi tradotti nei codici di `TABLESTYLE` (quelli vecchi, che '
        'AutoCAD scrive nel DXF) e nell\'oggetto `CELLSTYLEMAP` (che AutoCAD '
        'scrive solo nel DXF), confrontati codice per codice con il gemello; '
        'numeri con tolleranza 1e-9.',
        '',
        '## Per file',
        '',
        '| File | Stile | Handle | Byte | Bit degli handle | Bit dei testi | '
        'Bit avanzati (dati/testi/handle) | DXF `TABLESTYLE`: codici diversi | '
        'DXF `CELLSTYLEMAP`: codici diversi |',
        '|---|---|---|---:|---:|---:|---|---|---|',
    ]
    for name, res in files.items():
        for handle, e in res['stili'].items():
            left = e['avanzati']
            leftover = '/'.join(str(left.get(k, '—')) for k in ('dati', 'testi', 'handle'))
            if e['errore']:
                leftover += f' (errore: {e["errore"]})'
            t = e.get('dxf_tablestyle')
            c = e.get('dxf_cellstylemap')
            tcell = f'{len(t["diversi"])} su {t["codici"]}' if t else '—'
            ccell = f'{len(c["diversi"])} su {c["codici"]}' if c else '—'
            lines.append(f'| `{name}` | {e["nome"]} | {handle} | {e["byte"]} | '
                         f'{e["bit_handle"]} | {e["bit_testi"]} | {leftover} | '
                         f'{tcell} | {ccell} |')
    lines += ['', '## Disposizione dei campi', '',
              f'`{base_name}`, stile `PROVA` (handle 8D): lo stile di cella '
              '`Table` (`table`) e il primo dei tre stili (`style[0]`, '
              '`_TITLE`) per intero; gli altri bordi e gli altri stili hanno la '
              'stessa disposizione. Il bit è contato dall\'inizio del suo flusso.',
              '', '| Campo | Tipo | Flusso | Bit | Lunghezza | Codice DXF | Valore |',
              '|---|---|---|---:|---:|---|---|']
    prova = base['stili']['8D']
    for r in prova['campi']:
        f = r['field']
        if re.match(r'style\[[12]\]', f) or re.search(r'border\[[1-5]\]', f):
            continue
        lines.append(f'| `{f}` | {r["type"]} | {r["stream"]} | {r["bit"]} | '
                     f'{r["bits"]} | {code_of(f)} | {fmt(r["value"])} |')
    lines += ['', '## Varianti contro la base 2018', '',
              'Per ogni variante, i campi di `PROVA` (8D) che hanno un valore '
              'diverso da quello della base. «Bit» è la posizione nella variante.',
              '']
    for name, diffs in results['varianti'].items():
        lines += [f'### `{name}`', '']
        if not diffs:
            lines += ['Nessun campo diverso: l\'oggetto ha gli stessi bit della base.', '']
            continue
        if len(diffs) > 40:
            lines += [f'{len(diffs)} campi diversi; i primi 40 (tutti in '
                      '`tablestyle.json`):', '']
        lines += ['| Campo | Codice DXF | Base | Variante | Flusso | Bit | Lunghezza |',
                  '|---|---|---|---|---|---:|---:|']
        for d in diffs[:40]:
            lines.append(f'| `{d["campo"]}` | {code_of(d["campo"])} | {fmt(d["base"])} | '
                         f'{fmt(d["variante"])} | {d["flusso"]} | {d["bit"]} | '
                         f'{d["bit_lunghezza"]} |')
        lines.append('')
    lines += ['## Versioni', '',
              'Lo stile `PROVA` della base 2010 e 2013 contro quello della base 2018.', '']
    for name, diffs in results['versioni'].items():
        desc = ', '.join(f'`{d["campo"]}` {fmt(d["base"])} → {fmt(d["variante"])}'
                         for d in diffs) or 'nessun campo diverso'
        lines.append(f'- `{name}`: {desc}.')
    lines += ['', '## `PROVA` contro `Standard`', '',
              f'Nella `{base_name}`, i campi di `Standard` (65) diversi da quelli di '
              '`PROVA` (8D):', '']
    for d in results['prova_standard']:
        lines.append(f'- `{d["campo"]}`: {fmt(d["base"])} in `PROVA`, '
                     f'{fmt(d["variante"])} in `Standard`.')
    lines += ['', '## Traduzione nel DXF: codici diversi dal gemello', '']
    any_issue = False
    for name, res in files.items():
        for handle, e in res['stili'].items():
            for key, label in (('dxf_tablestyle', 'TABLESTYLE'),
                               ('dxf_cellstylemap', 'CELLSTYLEMAP')):
                block = e.get(key)
                if not block or not block['diversi']:
                    continue
                any_issue = True
                items = '; '.join(
                    f'posizione {i["pos"]}: atteso {i["atteso"]}, gemello {i["gemello"]}'
                    for i in block['diversi'][:8])
                lines.append(f'- `{name}`, {e["nome"]} ({handle}), `{label}`: {items}.')
    if not any_issue:
        lines.append('Nessuno.')
    lines.append('')
    if 'riscritti' in results:
        lines += ['## Riscritti dalle librerie', '',
                  'Le `TABLESTYLE` dei DWG riscritti (`risultati/aggiunte-2/scrittura/dwg/`), '
                  'decodificate con la stessa disposizione e confrontate campo per campo con '
                  'quelle dell\'originale di AutoCAD. Per ogni scrittore: in quanti oggetti '
                  'cambia ogni campo (indici tolti), con un esempio. Gli handle che cambiano '
                  'solo perché lo scrittore rinumera gli oggetti (`owner`, `reactor`, `xdic`) '
                  'sono contati a parte.', '']
        for writer, by_file in results['riscritti'].items():
            counts, examples, objects, changed, errors = {}, {}, 0, 0, []
            leftover = set()
            for name, entry in by_file.items():
                for handle, e in entry.items():
                    objects += 1
                    if e.get('errore'):
                        errors.append(f'{name} {handle}: {e["errore"]}')
                        continue
                    left = e['avanzati']
                    leftover.add(f'{left.get("dati", 0)}/{left.get("testi", 0)}')
                    diffs = [d for d in e['diversi']
                             if not re.match(r'(owner|reactor|xdic)', d['campo'])]
                    if diffs:
                        changed += 1
                    for d in diffs:
                        key = re.sub(r'\[\d+\]', '[]', d['campo'])
                        counts[key] = counts.get(key, 0) + 1
                        examples.setdefault(key, f'{fmt(d["base"])} → {fmt(d["variante"])}')
            lines += [f'### `{writer}`', '',
                      f'{objects} oggetti, {changed} con campi diversi dall\'originale; '
                      'bit avanzati nei dati e nei testi: '
                      + ', '.join(sorted(leftover)) + '.', '']
            if errors:
                lines += ['Non decodificati: ' + '; '.join(errors) + '.', '']
            if counts:
                lines += ['| Campo | Oggetti | Esempio (originale → riscritto) |',
                          '|---|---:|---|']
                for key, n in sorted(counts.items(), key=lambda x: (-x[1], x[0])):
                    lines.append(f'| `{key}` | {n} | {examples[key]} |')
                lines.append('')
    with open(os.path.join(out_dir, 'tablestyle.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))


def write_autocad_report(out_dir, comparison, autocad_dir):
    with open(os.path.join(out_dir, 'autocad-lotto-2.json'), 'w', encoding='utf-8') as f:
        json.dump(comparison, f, indent=1, ensure_ascii=False)
    lines = [
        '# DXF di AutoCAD: riscritti contro originali, lotto 2',
        '',
        'Scritto dalla CI (`bench/holes/run.py`). Per ogni DWG riscritto del secondo '
        'lotto delle aggiunte che AutoCAD LT 2026 ha aperto nella voce 5 di '
        '`docs/da-fare.md`, il DXF 2018 che AutoCAD ne ha salvato '
        '(`risultati/autocad-aggiunte-2/dxf/riscritti/`) contro quello che ha salvato '
        'dall\'originale nella stessa seduta (`dxf/originali/`), oggetto per oggetto '
        'per handle (le variabili dell\'intestazione non contano): numeri con '
        'tolleranza 1e-9, stringhe senza gli spazi ai lati. '
        'Un file superato può avere valori diversi dall\'originale: AutoCAD non '
        'segnala un valore sbagliato se è codificato bene. Gli oggetti che AutoCAD '
        'rifà a ogni salvataggio con handle nuovi (`CELLSTYLEMAP`, dizionari e '
        '`XRECORD` di round-trip) compaiono fra i persi e quelli in più.',
        '',
    ]
    for writer, by_file in comparison.items():
        totals = {}
        for name, by_type in by_file.items():
            for typ, t in by_type.items():
                tt = totals.setdefault(typ, {'uguali': 0, 'diversi': 0, 'persi': 0,
                                             'in_piu': 0, 'esempi': []})
                for k in ('uguali', 'diversi', 'persi', 'in_piu'):
                    tt[k] += t[k]
                for h, codes in t['esempi'].items():
                    if len(tt['esempi']) < 4:
                        tt['esempi'].append(f'{name} {h}: {", ".join(map(str, codes))}')
        rows = [f'| `{typ}` | {t["uguali"]} | {t["diversi"]} | {t["persi"]} | '
                f'{t["in_piu"]} | {"; ".join(t["esempi"])} |'
                for typ, t in sorted(totals.items())
                if t['diversi'] or t['persi'] or t['in_piu']]
        lines += [f'## `{writer}` ({len(by_file)} file)', '']
        if rows:
            lines += ['| Tipo | Uguali | Diversi | Persi | In più | '
                      'Esempi (file, handle: codici diversi) |',
                      '|---|---:|---:|---:|---:|---|'] + rows
        else:
            lines.append('Nessun oggetto diverso, perso o in più.')
        same = sorted(t for t, v in totals.items()
                      if not (v['diversi'] or v['persi'] or v['in_piu']))
        lines += ['', 'Tutti uguali: ' + ', '.join(f'`{t}`' for t in same) + '.', '']
    with open(os.path.join(out_dir, 'autocad-lotto-2.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--data', required=True, help='dxf-test-file/dwg')
    parser.add_argument('--out', required=True)
    parser.add_argument('--commit', default='?')
    parser.add_argument('--rewritten', help='risultati/aggiunte-<n>/scrittura/dwg')
    parser.add_argument('--autocad', help='risultati/autocad-aggiunte-<n>/dxf')
    args = parser.parse_args()
    paths = sorted(glob.glob(os.path.join(args.data, f'{GROUP}-*-20??.dwg')))
    if not paths:
        print(f'no {GROUP} files in {args.data}', file=sys.stderr)
        return 1
    results = {'commit': args.commit, 'file': {}, 'varianti': {}, 'versioni': {}}
    for path in paths:
        name = os.path.basename(path)[:-4]
        results['file'][name] = study(path, path[:-4] + '.dxf')
        print(f'{name}: ' + ', '.join(
            f'{h} {e["nome"]} avanzati {e["avanzati"]}'
            for h, e in results['file'][name]['stili'].items()))
    base = results['file'][f'{GROUP}-base-2018']['stili']['8D']
    for name, res in results['file'].items():
        prova = res['stili'].get('8D')
        if prova is None or name == f'{GROUP}-base-2018':
            continue
        target = 'versioni' if name.startswith(f'{GROUP}-base-') else 'varianti'
        results[target][name] = field_diff(base, prova)
    results['prova_standard'] = field_diff(
        base, results['file'][f'{GROUP}-base-2018']['stili']['65'])
    if args.rewritten:
        originals = {n: r for n, r in results['file'].items()}
        results['riscritti'] = rewritten_tablestyles(args.rewritten, originals)
    write_report(args.out, results, args.data)
    if args.autocad:
        write_autocad_report(args.out, autocad_compare(args.autocad), args.autocad)
    errors = [n for n, r in results['file'].items()
              if any(e['errore'] for e in r['stili'].values())]
    if errors:
        print('decoding errors in: ' + ', '.join(errors), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
