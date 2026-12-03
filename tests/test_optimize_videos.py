import importlib.util
import struct
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('optimize_videos', Path(__file__).resolve().parents[1] / 'tools/optimize_videos.py')
assert spec and spec.loader
module = importlib.util.module_from_spec(spec)


class VideoOptimizerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec.loader.exec_module(module)

    def test_faststart_checks_atom_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'test.mp4'
            atom = lambda kind: struct.pack('>I4s', 8, kind)
            path.write_bytes(atom(b'ftyp') + atom(b'moov') + atom(b'mdat'))
            self.assertTrue(module.faststart(path))
            path.write_bytes(atom(b'ftyp') + atom(b'mdat') + atom(b'moov'))
            self.assertFalse(module.faststart(path))

    def test_extended_atom_size(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'test.mp4'
            path.write_bytes(struct.pack('>I4sQ', 1, b'ftyp', 16) + struct.pack('>I4s', 8, b'moov') + struct.pack('>I4s', 8, b'mdat'))
            self.assertTrue(module.faststart(path))

    def test_already_lean_video_is_not_reencoded(self):
        self.assertFalse(module.should_encode({'path':'docs/en/assets/demo.mp4','bytes':8_000_000,'video':{'bit_rate':'300000'}}))

    def test_high_bitrate_archive_is_candidate(self):
        self.assertTrue(module.should_encode({'path':'docs/en/notion/assets/demo.mp4','bytes':5_000_000,'video':{'bit_rate':'2000000'}}))

    def test_quality_gate_preserves_dimensions_frames_timing(self):
        source = {'width':1920,'height':1080,'frames':100,'video_duration':4.0,'audio':1}
        self.assertEqual([],module.integrity_errors(source,dict(source)))
        bad=dict(source,frames=99,width=1280,audio=0)
        self.assertEqual(3,len(module.integrity_errors(source,bad)))

    def test_size_increase_is_not_accepted(self):
        self.assertFalse(module.worth_encoding(1000,1050))
        self.assertTrue(module.worth_encoding(1000,700))


if __name__ == '__main__':
    unittest.main()
