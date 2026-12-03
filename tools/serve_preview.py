#!/usr/bin/env python3
"""Local documentation preview with single-byte-range support for video seeking.
Not a production server. Bind to loopback by default; no external dependencies.
"""
import argparse
import re
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class RangeHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Accept-Ranges', 'bytes')
        super().end_headers()

    def send_head(self):
        self._remaining = None
        value = self.headers.get('Range')
        path = Path(self.translate_path(self.path))
        if not value or not path.is_file() or self.headers.get('If-Range'):
            return super().send_head()
        match = re.fullmatch(r'bytes=(\d*)-(\d*)', value.strip())
        handle = path.open('rb')
        size = path.stat().st_size
        valid = bool(match and size)
        start, end = 0, size - 1
        if match:
            left, right = match.groups()
            if left:
                start = int(left)
                end = min(int(right), size - 1) if right else size - 1
            elif right and int(right) > 0:
                start = max(0, size - int(right))
            else:
                valid = False
        if not valid or start > end or start >= size:
            handle.close()
            self.send_response(416)
            self.send_header('Content-Range', f'bytes */{size}')
            self.send_header('Content-Length', '0')
            self.end_headers()
            return None
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(str(path)))
        self.send_header('Content-Length', str(end - start + 1))
        self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        self.send_header('Last-Modified', self.date_time_string(path.stat().st_mtime))
        self.end_headers()
        handle.seek(start)
        self._remaining = end - start + 1
        return handle

    def copyfile(self, source, outputfile):
        try:
            if self._remaining is None:
                return super().copyfile(source, outputfile)
            while self._remaining:
                data = source.read(min(65536, self._remaining))
                if not data:
                    break
                outputfile.write(data)
                self._remaining -= len(data)
        except (BrokenPipeError, ConnectionResetError):
            # Seeking or navigating away normally cancels an in-flight response.
            pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path, default=Path(__file__).resolve().parents[1] / 'site')
    parser.add_argument('--bind', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=8000)
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error('Build the documentation before starting its preview')
    server = ThreadingHTTPServer((args.bind, args.port), partial(RangeHandler, directory=str(args.directory.resolve())))
    print(f'Serving {args.directory.resolve()} at http://{args.bind}:{args.port}/ (byte ranges enabled)', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == '__main__':
    main()
