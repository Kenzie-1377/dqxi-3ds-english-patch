import struct
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from game_exheader import read_exheader, merge_override


class ExheaderTests(unittest.TestCase):
    def fixture(self):
        original=bytearray(0x800)
        struct.pack_into('<I',original,0x18,0x62403c)
        original[0x400:]=b'A'*0x400
        replacement=bytearray(original[:0x400])
        struct.pack_into('<I',replacement,0x18,0x625000)
        return original,replacement

    def test_preserves_access_descriptor_and_rejects_other_changes(self):
        original,replacement=self.fixture()
        result=merge_override(original,replacement)
        self.assertEqual(result[:0x400],replacement)
        self.assertEqual(result[0x400:],original[0x400:])
        self.assertEqual(struct.unpack_from('<I',original,0x18)[0],0x62403c)
        replacement[0x30]=1
        with self.assertRaises(ValueError):merge_override(original,replacement)

    def test_rejects_bad_sizes_and_already_patched_header(self):
        original,replacement=self.fixture()
        for bad in [b'', original[:24], original+b'x']:
            with self.assertRaises(ValueError):merge_override(bad,replacement)
        with self.assertRaises(ValueError):merge_override(replacement,replacement)

    def test_reads_ncch_and_ncsd_and_rejects_wrong_title(self):
        original,_=self.fixture()
        h=bytearray(512);h[0x100:0x104]=b'NCCH'
        struct.pack_into('<Q',h,0x118,0x0004000000199200)
        struct.pack_into('<I',h,0x180,0x400)
        ncsd=bytearray(512);ncsd[0x100:0x104]=b'NCSD'
        struct.pack_into('<I',ncsd,0x120,1)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'game.bin'
            for prefix in [b'',ncsd]:
                p.write_bytes(prefix+h+original)
                self.assertEqual(read_exheader(p),original[:0x400])
            h[0x118]=1;p.write_bytes(h+original)
            with self.assertRaises(ValueError):read_exheader(p)
            p.write_bytes(h[:100])
            with self.assertRaises(ValueError):read_exheader(p)
