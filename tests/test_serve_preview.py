import importlib.util
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path

spec = importlib.util.spec_from_file_location('serve_preview', Path(__file__).resolve().parents[1] / 'tools/serve_preview.py')
assert spec and spec.loader
module = importlib.util.module_from_spec(spec)


class RangeServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec.loader.exec_module(module)
        cls.temp = tempfile.TemporaryDirectory()
        Path(cls.temp.name, 'clip.mp4').write_bytes(b'0123456789')
        cls.server = ThreadingHTTPServer(('127.0.0.1',0), partial(module.RangeHandler,directory=cls.temp.name))
        cls.thread = threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()
        cls.url = 'http://127.0.0.1:%s/clip.mp4' % cls.server.server_port

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown();cls.server.server_close();cls.temp.cleanup()

    def get(self, value=None, method='GET'):
        request=urllib.request.Request(self.url,headers={'Range':value} if value else {},method=method)
        return urllib.request.urlopen(request)

    def test_normal_file(self):
        with self.get() as response:
            self.assertEqual(response.status,200)
            self.assertEqual(response.read(),b'0123456789')
            self.assertEqual(response.headers['Accept-Ranges'],'bytes')

    def test_single_range(self):
        with self.get('bytes=2-5') as response:
            self.assertEqual(response.status,206)
            self.assertEqual(response.headers['Content-Range'],'bytes 2-5/10')
            self.assertEqual(response.read(),b'2345')

    def test_suffix(self):
        with self.get('bytes=-3') as response:self.assertEqual(response.read(),b'789')

    def test_open_ended(self):
        with self.get('bytes=7-') as response:self.assertEqual(response.read(),b'789')

    def test_invalid_range(self):
        with self.assertRaises(urllib.error.HTTPError) as error:self.get('bytes=20-30')
        self.assertEqual(error.exception.code,416)
        error.exception.close()

    def test_head_range(self):
        with self.get('bytes=0-1','HEAD') as response:
            self.assertEqual(response.status,206)
            self.assertEqual(response.headers['Content-Length'],'2')
            self.assertEqual(response.read(),b'')


if __name__=='__main__':unittest.main()
