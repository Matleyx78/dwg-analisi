# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 The Tecnigrafo authors
"""The R2004 container of the DWG 2010, 2013 and 2018 files, read-only.

Only what the method of the holes (tecnigrafo#1075) needs: the sections, the
handle map and the raw bytes of one object. The layout follows the Open
Design Specification for .dwg files, chapter 4 (R2004 file format); no code
of ACadSharp or LibreDWG is copied.
"""

import struct

VERSIONS = ('AC1024', 'AC1027', 'AC1032')


def _header_mask(n):
    """Bytes XORed with the encrypted file header at 0x80 (LCG, seed 1)."""
    seed = 1
    out = bytearray(n)
    for i in range(n):
        seed = (seed * 0x343FD + 0x269EC3) & 0xFFFFFFFF
        out[i] = (seed >> 16) & 0xFF
    return bytes(out)


def decompress(src, pos):
    """LZ77 variant of the R2004 sections, from src[pos] to the 0x11 opcode."""
    dst = bytearray()

    def byte():
        nonlocal pos
        value = src[pos]
        pos += 1
        return value

    def long_count(value, bits):
        # a zero in the low bits means "count the zero bytes that follow"
        count = value & bits
        if count == 0:
            b = byte()
            while b == 0:
                count += 0xFF
                b = byte()
            count += b + bits
        return count

    def literal(count):
        nonlocal pos
        dst.extend(src[pos:pos + count])
        pos += count
        return byte()

    op1 = byte()
    if op1 > 0x11:
        op1 = literal(op1 - 17)
    if op1 & 0xF0 == 0:
        op1 = literal(long_count(op1, 0x0F) + 3)
    while op1 != 0x11:
        if op1 < 0x10 or op1 >= 0x40:
            count = (op1 >> 4) - 1
            op2 = byte()
            offset = ((op1 >> 2) & 3 | (op2 << 2)) + 1
        elif op1 < 0x20:
            count = long_count(op1, 0x07) + 2
            first = byte()
            offset = ((op1 & 8) << 11 | first >> 2 | byte() << 6) + 0x4000
            op1 = first
        else:
            count = long_count(op1, 0x1F) + 2
            first = byte()
            offset = (first >> 2 | byte() << 6) + 1
            op1 = first
        start = len(dst) - offset
        for i in range(count):
            dst.append(dst[start + i])
        count = op1 & 3
        if count == 0:
            op1 = byte()
            if op1 & 0xF0 == 0:
                count = long_count(op1, 0x0F) + 3
        if count:
            op1 = literal(count)
    return bytes(dst)


def modular_char(buf, pos, signed=False):
    value, shift = 0, 0
    while True:
        b = buf[pos]
        pos += 1
        if b & 0x80:
            value |= (b & 0x7F) << shift
            shift += 7
            continue
        if signed:
            value |= (b & 0x3F) << shift
            if b & 0x40:
                value = -value
        else:
            value |= b << shift
        return value, pos


def modular_short(buf, pos):
    value, shift = 0, 0
    while True:
        word = buf[pos] | buf[pos + 1] << 8
        pos += 2
        if word & 0x8000:
            value |= (word & 0x7FFF) << shift
            shift += 15
            continue
        return value | word << shift, pos


class DwgFile:
    def __init__(self, data):
        self.data = data
        self.version = data[0:6].decode('ascii', 'replace')
        if self.version not in VERSIONS:
            raise ValueError(f'version {self.version} is not 2010, 2013 or 2018')
        header = bytes(a ^ b for a, b in zip(data[0x80:0x80 + 0x6C],
                                             _header_mask(0x6C)))
        if header[0:11] != b'AcFssFcAJMB':
            raise ValueError('the file header is not an R2004 header')
        page_map = struct.unpack_from('<Q', header, 0x54)[0] + 0x100
        section_map_id = struct.unpack_from('<I', header, 0x5C)[0]
        self._pages = self._page_map(page_map)
        self._sections = self._section_map(self._pages[section_map_id])
        self._handles = None
        self._objects = None

    def _system_page(self, address):
        size = struct.unpack_from('<I', self.data, address + 4)[0]
        return decompress(self.data, address + 20)[:size]

    def _page_map(self, address):
        buf = self._system_page(address)
        pages, pos, offset = {}, 0, 0x100
        while pos + 8 <= len(buf):
            number, size = struct.unpack_from('<ii', buf, pos)
            pos += 8
            if number >= 0:
                pages[number] = offset
            else:
                pos += 16  # a gap: parent, left, right, 0
            offset += size
        return pages

    def _section_map(self, address):
        buf = self._system_page(address)
        count = struct.unpack_from('<i', buf, 0)[0]
        pos, sections = 20, {}
        for _ in range(count):
            size, npages, max_size, _unknown, compressed = struct.unpack_from(
                '<Qiiii', buf, pos)
            pos += 32
            name = buf[pos:pos + 64].split(b'\0')[0].decode('ascii', 'replace')
            pos += 64
            pages = []
            for _ in range(npages):
                pages.append(struct.unpack_from('<iiQ', buf, pos))
                pos += 16
            sections[name] = (size, max_size, compressed, pages)
        return sections

    def section_names(self):
        return [n for n in self._sections if n]

    def section(self, name):
        size, max_size, compressed, pages = self._sections[name]
        out = bytearray(size)
        for number, data_size, offset in pages:
            address = self._pages[number]
            if compressed == 2:
                chunk = decompress(self.data, address + 32)
            else:
                chunk = self.data[address + 32:address + 32 + data_size]
            chunk = chunk[:max_size]
            out[offset:offset + len(chunk)] = chunk
        return bytes(out)

    def handles(self):
        """Handle -> offset of the object in AcDb:AcDbObjects."""
        if self._handles is None:
            buf = self.section('AcDb:Handles')
            result, pos = {}, 0
            while True:
                size = buf[pos] << 8 | buf[pos + 1]
                if size <= 2:
                    break
                end, pos = pos + size, pos + 2
                handle, offset = 0, 0
                while pos < end:
                    delta, pos = modular_char(buf, pos)
                    shift, pos = modular_char(buf, pos, signed=True)
                    handle += delta
                    offset += shift
                    result[handle] = offset
                pos = end + 2  # CRC
            self._handles = result
        return self._handles

    def raw_object(self, handle):
        """(bytes of the object, size of its handle stream in bits)."""
        if self._objects is None:
            self._objects = self.section('AcDb:AcDbObjects')
        size, pos = modular_short(self._objects, self.handles()[handle])
        handle_bits, pos = modular_char(self._objects, pos)
        return self._objects[pos:pos + size], handle_bits
