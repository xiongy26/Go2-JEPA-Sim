#!/usr/bin/env python3
"""Go2 JEPA 仿真 v4 文件夹版启动器：本地静态服务器 + 打开浏览器。

只绑 127.0.0.1，不对外提供服务。端口被占用时自动换下一个。
用法：python3 start.py [--port 8765] [--no-browser]
"""
import argparse
import functools
import http.server
import os
import socketserver
import threading
import webbrowser

ROOT = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()
    handler = functools.partial(Handler, directory=ROOT)
    httpd = None
    port = args.port
    for _ in range(50):
        try:
            httpd = socketserver.ThreadingTCPServer(("127.0.0.1", port), handler)
            break
        except OSError:
            port += 1
    if httpd is None:
        raise SystemExit("端口 %d 起连续 50 个都被占用，无法启动本地服务器" % args.port)
    url = "http://127.0.0.1:%d/index.html" % port
    print("Go2 JEPA 仿真 v4 已启动：%s" % url, flush=True)
    print("关闭此窗口或按 Ctrl+C 停止。", flush=True)
    if not args.no_browser:
        threading.Timer(0.5, webbrowser.open, args=(url,)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
