# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
"""Bit streams of one R2010+ object, recording every field that is read.

The primitive codes (B, BS, BL, BD, RC, H, T...) are those of the Open Design
Specification for .dwg files, chapter 2; the three streams of an object
(data, strings, handles) are those of R2007 and later.
"""

import struct


class Stream:
    def __init__(self, data, start, end, name, log):
        self.data = data
        self.start = start
        self.pos = start
        self.end = end
        self.name = name
        self.log = log

    def _bit(self):
        if self.pos >= self.end:
            raise EOFError(f'stream {self.name}: read past its end '
                           f'(bit {self.pos - self.start})')
        value = self.data[self.pos >> 3] >> (7 - (self.pos & 7)) & 1
        self.pos += 1
        return value

    def _bits(self, n):
        value = 0
        for _ in range(n):
            value = value << 1 | self._bit()
        return value

    def _bytes(self, n):
        return bytes(self._bits(8) for _ in range(n))

    def _short(self):
        code = self._bits(2)
        if code == 0:
            return struct.unpack('<H', self._bytes(2))[0]
        if code == 1:
            return self._bits(8)
        return 0 if code == 2 else 256

    def _record(self, start, kind, field, value):
        self.log.append({'stream': self.name, 'bit': start - self.start,
                         'bits': self.pos - start, 'type': kind,
                         'field': field, 'value': value})
        return value

    def skip(self, field, nbytes):
        start = self.pos
        return self._record(start, 'RC*', field, self._bytes(nbytes).hex())

    def B(self, field):
        start = self.pos
        return self._record(start, 'B', field, self._bit())

    def RC(self, field):
        start = self.pos
        return self._record(start, 'RC', field, self._bits(8))

    def BS(self, field):
        start = self.pos
        value = self._short()
        if value >= 0x8000:
            value -= 0x10000
        return self._record(start, 'BS', field, value)

    def BL(self, field):
        start = self.pos
        code = self._bits(2)
        if code == 0:
            value = struct.unpack('<i', self._bytes(4))[0]
        elif code == 1:
            value = self._bits(8)
        elif code == 2:
            value = 0
        else:
            raise ValueError(f'stream {self.name}: BL with code 3 '
                             f'(bit {start - self.start})')
        return self._record(start, 'BL', field, value)

    def BD(self, field):
        start = self.pos
        code = self._bits(2)
        if code == 0:
            value = struct.unpack('<d', self._bytes(8))[0]
        elif code == 1:
            value = 1.0
        elif code == 2:
            value = 0.0
        else:
            raise ValueError(f'stream {self.name}: BD with code 3 '
                             f'(bit {start - self.start})')
        return self._record(start, 'BD', field, value)

    def OT(self, field):
        start = self.pos
        code = self._bits(2)
        if code == 0:
            value = self._bits(8)
        elif code == 1:
            value = self._bits(8) + 0x1F0
        else:
            value = struct.unpack('<H', self._bytes(2))[0]
        return self._record(start, 'OT', field, value)

    def H(self, field, owner=None):
        """A handle reference: 'code.handle', resolved when it is relative."""
        start = self.pos
        code = self._bits(4)
        count = self._bits(4)
        value = 0
        for _ in range(count):
            value = value << 8 | self._bits(8)
        if owner is not None:
            value = {6: owner + 1, 8: owner - 1, 0xA: owner + value,
                     0xC: owner - value}.get(code, value)
        return self._record(start, 'H', field, f'{code}.{value:X}')

    def T(self, field):
        """TU of R2007+: BS length, then UTF-16LE units."""
        start = self.pos
        n = self._short()
        units = [struct.unpack('<H', self._bytes(2))[0] for _ in range(n)]
        text = ''.join(chr(u) for u in units).rstrip('\0')
        return self._record(start, 'T', field, text)


def object_streams(raw, handle_bits, log):
    """Data, string (None if absent) and handle streams of an R2010+ object."""
    total = len(raw) * 8
    end = total - handle_bits
    data = Stream(raw, 0, end, 'dati', log)
    handles = Stream(raw, end, total, 'handle', log)
    flag = end - 1  # last bit of the data part: "has a string stream"
    data.end = flag
    if not raw[flag >> 3] >> (7 - (flag & 7)) & 1:
        return data, None, handles
    pos = flag - 16
    size = _short_at(raw, pos)
    if size & 0x8000:
        pos -= 16
        size = size & 0x7FFF | _short_at(raw, pos) << 15
    strings = Stream(raw, pos - size, pos, 'testi', log)
    data.end = pos - size
    return data, strings, handles


def _short_at(raw, bitpos):
    probe = Stream(raw, bitpos, bitpos + 16, '', [])
    return struct.unpack('<H', probe._bytes(2))[0]
