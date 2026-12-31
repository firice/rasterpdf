from __future__ import annotations

import functools
import argparse
import http.server
import sys
import threading
import webbrowser
from pathlib import Path
from typing import Optional, Tuple

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / 'rasterpdf.html'
HOST = '127.0.0.1'
PORTS = range(8765, 8791)


class LocalHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        super().end_headers()

    def log_message(self, format: str, *args: object) -> None:
        return

def create_server(preferred: Optional[int] = None) -> Tuple[http.server.ThreadingHTTPServer, int]:
    candidates = [preferred] if preferred else list(PORTS)
    last_error: Optional[OSError] = None
    for port in candidates:
        if port is None or not 0 < port < 65536:
            continue
        try:
            handler = functools.partial(LocalHandler, directory=str(ROOT))
            server = http.server.ThreadingHTTPServer((HOST, port), handler)
            server.daemon_threads = True
            return server, int(server.server_address[1])
        except OSError as error:
            last_error = error
    detail = f'（{last_error}）' if last_error else ''
    raise RuntimeError('没有找到可用的本地端口，请关闭占用 8765-8790 的程序，或使用 --port 指定端口。' + detail)

def main() -> None:
    parser = argparse.ArgumentParser(description='启动 RasterPDF 本地页面')
    parser.add_argument('--port', type=int, help='指定本地端口；默认自动选择 8765-8790')
    parser.add_argument('--no-browser', action='store_true', help='只启动本地服务，不自动打开浏览器')
    args = parser.parse_args()
    if not PAGE.is_file():
        raise FileNotFoundError(f'找不到 {PAGE.name}')
    server, port = create_server(args.port)
    url = f'http://127.0.0.1:{port}/{PAGE.name}'
    print(f'RasterPDF 已启动：{url}', flush=True)
    print('关闭此窗口或按 Ctrl+C 即可停止本地服务。', flush=True)
    if not args.no_browser:
        def open_browser() -> None:
            try:
                opened = webbrowser.open(url, new=2)
                if not opened:
                    print(f'浏览器未能自动打开，请手动访问：{url}', flush=True)
            except Exception as error:
                print(f'浏览器未能自动打开：{error}\n请手动访问：{url}', flush=True)
        threading.Timer(0.2, open_browser).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('已停止 RasterPDF。', flush=True)
    except (FileNotFoundError, RuntimeError, OSError) as error:
        print(f'启动失败：{error}', file=sys.stderr, flush=True)
        raise SystemExit(1)
