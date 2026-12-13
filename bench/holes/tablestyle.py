# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
"""TABLESTYLE of R2010+: the field layout and its translation to the DXF.

The layout is the one ACadSharp (DwgObjectReader.readTableStyle and
readCellStyle) and LibreDWG (dwg2.spec, DWG_OBJECT (TABLESTYLE) and
CellStyle_fields) agree on; it is written here from the field lists, not
copied. The translation to the DXF (the legacy codes of TABLESTYLE and the
CELLSTYLEMAP object, which AutoCAD writes only in the DXF) is what the method
of the holes checks against the DXF twins of AutoCAD.
"""

from bitstream import object_streams

# DXF codes of the fields of a cell style, as AutoCAD writes them in the
# CELLSTYLEMAP (and LibreDWG in its DXF).
CELL_CODES = {
    'type': 90, 'data': 170, 'override': 91, 'merge': 92, 'fill': 62,
    'layout': 93, 'content.override': 90, 'content.flags': 91,
    'content.data_type': 92, 'content.unit_type': 93, 'content.format': 300,
    'content.rotation': 40, 'content.block_scale': 140,
    'content.alignment': 94, 'content.color': 62, 'content.text_style': 340,
    'content.text_height': 144, 'margins': 171, 'margin': 40, 'borders': 94,
    'edge': 95, 'border.override': 90, 'border.type': 91, 'border.color': 62,
    'border.lineweight': 92, 'border.linetype': 340, 'border.invisible': 93,
    'border.double_spacing': 40, 'id': 90, 'class': 91, 'name': 300,
}

MARGINS = ('vertical', 'horizontal', 'bottom', 'right', 'horizontal_spacing',
           'vertical_spacing')

# Edge masks of the borders, in the order of the legacy codes 274-279,
# 284-289 and 64-69: top, inside horizontal, bottom, left, inside vertical,
# right.
EDGES = (1, 2, 4, 8, 16, 32)


class TableStyle:
    def __init__(self, raw, handle_bits, version, handle):
        self.log = []
        self.d, self.s, self.h = object_streams(raw, handle_bits, self.log)
        self.version = version
        self.handle = handle
        self.error = None
        self.obj = {}

    # helpers -------------------------------------------------------------
    def _text(self, field):
        if self.s is None:
            raise ValueError(f'{field}: text without a string stream')
        return self.s.T(field)

    def _color(self, p):
        d = self.d
        color = {'index': d.BS(p + '.index'), 'rgb': d.BL(p + '.rgb') & 0xFFFFFFFF,
                 'flag': d.RC(p + '.flag')}
        if color['flag'] & 1:
            color['name'] = self._text(p + '.name')
        if color['flag'] & 2:
            color['book'] = self._text(p + '.book')
        return color

    def _cell_style(self, p):
        d, h = self.d, self.h
        cell = {'type': d.BL(p + '.type'), 'data': d.BS(p + '.data')}
        if not cell['data']:
            return cell
        cell['override'] = d.BL(p + '.override')
        cell['merge'] = d.BL(p + '.merge')
        cell['fill'] = self._color(p + '.fill')
        cell['layout'] = d.BL(p + '.layout')
        c = p + '.content'
        cell['content'] = {
            'override': d.BL(c + '.override'), 'flags': d.BL(c + '.flags'),
            'data_type': d.BL(c + '.data_type'),
            'unit_type': d.BL(c + '.unit_type'), 'format': self._text(c + '.format'),
            'rotation': d.BD(c + '.rotation'), 'block_scale': d.BD(c + '.block_scale'),
            'alignment': d.BL(c + '.alignment'), 'color': self._color(c + '.color'),
            'text_style': h.H(c + '.text_style', self.handle),
            'text_height': d.BD(c + '.text_height')}
        cell['margins'] = d.BS(p + '.margins')
        if cell['margins']:
            cell['margin'] = {m: d.BD(f'{p}.margin.{m}') for m in MARGINS}
        cell['borders'] = []
        for i in range(d.BL(p + '.borders')):
            q = f'{p}.border[{i}]'
            border = {'edge': d.BL(q + '.edge')}
            if border['edge']:
                border.update({
                    'override': d.BL(q + '.override'), 'type': d.BL(q + '.type'),
                    'color': self._color(q + '.color'),
                    'lineweight': d.BL(q + '.lineweight'),
                    'linetype': h.H(q + '.linetype', self.handle),
                    'invisible': d.BL(q + '.invisible'),
                    'double_spacing': d.BD(q + '.double_spacing')})
            cell['borders'].append(border)
        return cell

    def decode(self):
        d, h, o = self.d, self.h, self.obj
        try:
            o['type'] = d.OT('type')
            o['handle'] = d.H('handle')
            while True:
                size = d.BS('eed.size')
                if not size:
                    break
                d.H('eed.application')
                d.skip('eed.data', size)
            reactors = d.BL('reactors')
            xdic_missing = d.B('xdic_missing')
            if self.version >= 'AC1027':
                d.B('has_ds_data')
            o['owner'] = h.H('owner', self.handle)
            for i in range(reactors):
                h.H(f'reactor[{i}]', self.handle)
            if not xdic_missing:
                o['xdic'] = h.H('xdic', self.handle)
            o['unknown_rc'] = d.RC('unknown_rc')
            o['description'] = self._text('description')
            o['unknown_bl1'] = d.BL('unknown_bl1')
            o['unknown_bl2'] = d.BL('unknown_bl2')
            o['table_handle'] = h.H('table_handle', self.handle)
            table = self._cell_style('table')
            table['id'] = d.BL('table.id')
            table['class'] = d.BL('table.class')
            table['name'] = self._text('table.name')
            o['table'] = table
            o['styles'] = []
            for i in range(d.BL('styles')):
                p = f'style[{i}]'
                index = d.BL(p + '.index')
                style = self._cell_style(p)
                style.update({'index': index, 'id': d.BL(p + '.id'),
                              'class': d.BL(p + '.class'),
                              'name': self._text(p + '.name')})
                o['styles'].append(style)
        except (EOFError, ValueError) as e:
            self.error = str(e)
        return self

    def leftover(self):
        """Bits of each stream that the layout did not read."""
        return {st.name: st.end - st.pos for st in (self.d, self.s, self.h)
                if st is not None}


# translation to the DXF ----------------------------------------------------

def _method(color):
    return color['rgb'] >> 24


def legacy_aci(color):
    """Color of the legacy codes 62-69 of TABLESTYLE."""
    method = _method(color)
    if method == 0xC0:
        return 256
    if method == 0xC1:
        return 0
    if method == 0xC3:
        return color['rgb'] & 0xFF
    raise ValueError(f'color method {method:X} not seen in the twins')


def map_aci(color):
    """Color of the code 62 of CELLSTYLEMAP."""
    if _method(color) == 0xC8:
        return 257
    return legacy_aci(color)


def _handle(h):
    return h.split('.')[1] if h.split('.')[1] != '0' else '0'


def legacy_codes(obj, style_names):
    """Legacy group codes of TABLESTYLE after the subclass marker."""
    table = obj['table']
    by_id = {s['id']: s for s in obj['styles']}
    out = [(280, 0), (3, obj['description']),
           (70, table['merge'] >> 16 & 1),  # flow direction: bit 0x10000
           (71, 0),
           (40, table['margin']['horizontal']),
           (41, table['margin']['vertical']),
           (280, 0), (281, 0)]  # suppressed title and header: not in the DWG
    for cid in (3, 1, 2):  # data, title, header
        s = by_id[cid]
        c = s['content']
        filled = _method(s['fill']) != 0xC8
        out += [(7, style_names.get(_handle(c['text_style']), '?')),
                (140, c['text_height']), (170, c['alignment']),
                (62, legacy_aci(c['color'])),
                (63, legacy_aci(s['fill']) if filled else 7),
                (283, 1 if filled else 0),
                (90, c['data_type']), (91, c['unit_type']), (1, c['format'])]
        borders = {b['edge']: b for b in s['borders']}
        for k, edge in enumerate(EDGES):
            b = borders[edge]
            out += [(274 + k, b['lineweight']), (284 + k, 1 - b['invisible']),
                    (64 + k, legacy_aci(b['color']))]
    return out


def cellstylemap_codes(obj):
    """Group codes of the CELLSTYLEMAP that AutoCAD derives from the style."""
    out = [(90, len(obj['styles']))]
    for s in obj['styles']:
        c = s['content']
        out += [(300, 'CELLSTYLE'), (1, 'TABLEFORMAT_BEGIN'), (90, s['type']),
                (170, s['data']), (91, s['override']), (92, s['merge']),
                (62, map_aci(s['fill'])), (93, s['layout']),
                (300, 'CONTENTFORMAT'), (1, 'CONTENTFORMAT_BEGIN'),
                (90, c['override']), (91, c['flags']), (92, c['data_type']),
                (93, c['unit_type']), (300, c['format']), (40, c['rotation']),
                (140, c['block_scale']), (94, c['alignment']),
                (62, map_aci(c['color'])), (340, _handle(c['text_style'])),
                (144, c['text_height']), (309, 'CONTENTFORMAT_END'),
                (171, s['margins'])]
        if s['margins']:
            out += [(301, 'MARGIN'), (1, 'CELLMARGIN_BEGIN')]
            out += [(40, s['margin'][m]) for m in MARGINS]
            out += [(309, 'CELLMARGIN_END')]
        out += [(94, len(s['borders']))]
        for b in s['borders']:
            out += [(95, b['edge']), (302, 'GRIDFORMAT'), (1, 'GRIDFORMAT_BEGIN'),
                    (90, b['override']), (91, b['type']),
                    (62, map_aci(b['color'])), (92, b['lineweight']),
                    (340, _handle(b['linetype'])), (93, b['invisible']),
                    (40, b['double_spacing']), (309, 'GRIDFORMAT_END')]
        out += [(309, 'TABLEFORMAT_END'), (1, 'CELLSTYLE_BEGIN'), (90, s['id']),
                (91, s['class']), (300, s['name']), (309, 'CELLSTYLE_END')]
    return out
