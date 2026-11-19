# -*- coding: utf-8 -*-
"""
Khởi chạy máy chủ Web nội bộ hỗ trợ cài đặt PWA và truy cập từ điện thoại di động.
"""

import http.server
import socket
import socketserver
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB_DIR = os.path.join(BASE_DIR, "web")
PORT = 8088

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip

def run_server():
    os.chdir(WEB_DIR)
    local_ip = get_local_ip()

    print("=" * 64)
    print("  ỨNG DỤNG TIẾNG TRUNG CÔNG XƯỞNG - MÁY CHỦ PWA DI ĐỘNG")
    print("=" * 64)
    print(f"  • Mở trên máy tính này:     http://localhost:{PORT}")
    print(f"  • Mở trên điện thoại (Wi-Fi): http://{local_ip}:{PORT}")
    print("-" * 64)
    print("  HƯỚNG DẪN CÀI ĐẶT RA MÀN HÌNH CHÍNH ĐIỆN THOẠI (PWA):")
    print("  1. Dùng điện thoại kết nối chung mạng Wi-Fi với máy tính.")
    print(f"  2. Mở trình duyệt (Safari / Chrome) gõ: http://{local_ip}:{PORT}")
    print("  3. Nhấn nút 'Cài App' trên góc phải hoặc chọn:")
    print("     - iPhone (Safari): Bấm nút 'Chia sẻ' -> 'Thêm vào MH chính'")
    print("     - Android (Chrome): Bấm 3 chấm -> 'Cài đặt ứng dụng'")
    print("  4. Ứng dụng sẽ chạy mượt như App thật và hoạt động Offline 100%!")
    print("=" * 64)
    print("  [Nhấn Ctrl + C để dừng máy chủ]")
    print()

    Handler = http.server.SimpleHTTPRequestHandler
    # Cấu hình MIME type chuẩn cho manifest và service worker
    Handler.extensions_map.update({
        ".json": "application/json",
        ".webmanifest": "application/manifest+json",
        ".js": "application/javascript"
    })

    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nĐã dừng máy chủ.")

if __name__ == "__main__":
    run_server()
