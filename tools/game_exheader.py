"""Read the user's original extended header and merge a verified Luma override."""
import struct
from pathlib import Path


def read_exheader(rom):
    with Path(rom).open('rb') as stream:
        header = stream.read(0x200)
        if len(header) != 0x200:
            raise ValueError('Truncated game header')
        offset = 0
        if header[0x100:0x104] == b'NCSD':
            offset = struct.unpack_from('<I', header, 0x120)[0] * 0x200
            if offset < 0x200:
                raise ValueError('Invalid main partition offset')
            stream.seek(offset)
            header = stream.read(0x200)
        if len(header) != 0x200 or header[0x100:0x104] != b'NCCH':
            raise ValueError('Expected a decrypted cartridge or main NCCH')
        if struct.unpack_from('<Q', header, 0x118)[0] != 0x0004000000199200:
            raise ValueError('Wrong game title ID')
        if struct.unpack_from('<I', header, 0x180)[0] != 0x400:
            raise ValueError('Unexpected extended header size')
        stream.seek(offset + 0x200)
        result = stream.read(0x400)
        if len(result) != 0x400:
            raise ValueError('Truncated extended header')
        return result


def merge_override(original, override):
    if len(original) not in (0x400, 0x800) or len(override) != 0x400:
        raise ValueError('Invalid extended header length')
    if original[:0x18] != override[:0x18] or original[0x1c:0x400] != override[0x1c:]:
        raise ValueError('Extended header does not match the source game')
    if struct.unpack_from('<I', original, 0x18)[0] != 0x62403c or struct.unpack_from('<I', override, 0x18)[0] != 0x625000:
        raise ValueError('Unexpected code reservation')
    return bytearray(override + original[0x400:])
