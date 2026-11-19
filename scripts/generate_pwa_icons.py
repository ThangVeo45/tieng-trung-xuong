# -*- coding: utf-8 -*-
"""
Tạo bộ icon PWA đẹp mắt, chuẩn tỉ lệ và độ phân giải cho Tiếng Trung Xưởng.
"""

import os
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "web", "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

def create_factory_icon(size):
    # Tạo ảnh RGBA
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 1. Vẽ nền bo góc tròn hiện đại (Squircle / Rounded Rect)
    pad = int(size * 0.04)
    radius = int(size * 0.22)
    bg_box = [pad, pad, size - pad, size - pad]

    # Gradient giả lập nhiều lớp cho nền tối sâu thẳm
    draw.rounded_rectangle(bg_box, radius=radius, fill="#0f172a", outline="#334155", width=max(1, int(size * 0.015)))

    # 2. Vẽ huy hiệu trung tâm hình ngũ giác / khiên / hình tròn ánh cam vàng
    inner_pad = int(size * 0.12)
    inner_radius = int(size * 0.18)
    inner_box = [inner_pad, inner_pad, size - inner_pad, size - inner_pad]
    draw.rounded_rectangle(inner_box, radius=inner_radius, fill="#ea580c")

    # Điểm nhấn gradient ánh vàng kim ở nửa trên
    highlight_box = [inner_pad, inner_pad, size - inner_pad, int(size * 0.52)]
    draw.rounded_rectangle(highlight_box, radius=inner_radius, fill="#f59e0b")

    # 3. Vẽ chữ "工" (Gōng - Công xưởng) chuẩn tỉ lệ
    # Do font hệ thống có thể khác nhau, ta vẽ hình chữ "工" bằng các hình khối vector hình học chính xác:
    # Chữ 工 gồm:
    # - Nét ngang trên: horizontal top bar
    # - Nét sổ đứng giữa: vertical stem
    # - Nét ngang dưới (dài hơn chút): horizontal bottom bar
    center_x = size // 2
    center_y = size // 2

    # Tỉ lệ chữ
    char_w = int(size * 0.46)
    char_h = int(size * 0.44)
    stroke = max(4, int(size * 0.075))

    top_y = center_y - char_h // 2
    bot_y = center_y + char_h // 2 - stroke
    mid_x1 = center_x - stroke // 2
    mid_x2 = mid_x1 + stroke

    # Nét ngang trên (trắng ánh sáng)
    draw.rounded_rectangle([center_x - char_w // 2, top_y, center_x + char_w // 2, top_y + stroke], radius=stroke//3, fill="#ffffff")
    
    # Nét sổ giữa
    draw.rounded_rectangle([mid_x1, top_y + stroke//2, mid_x2, bot_y + stroke//2], radius=stroke//4, fill="#ffffff")

    # Nét ngang dưới (hơi rộng hơn một chút cho vững chãi)
    bot_w = int(char_w * 1.1)
    draw.rounded_rectangle([center_x - bot_w // 2, bot_y, center_x + bot_w // 2, bot_y + stroke], radius=stroke//3, fill="#ffffff")

    # 4. Tia sáng nhỏ góc trên bên phải (Accent Sparkle)
    sparkle_x = int(size * 0.72)
    sparkle_y = int(size * 0.22)
    sp_size = max(3, int(size * 0.035))
    draw.ellipse([sparkle_x - sp_size, sparkle_y - sp_size, sparkle_x + sp_size, sparkle_y + sp_size], fill="#fef08a")

    return img

def main():
    sizes = {
        "icon-192.png": 192,
        "icon-512.png": 512,
        "apple-touch-icon.png": 180,
        "favicon.png": 64
    }

    for filename, sz in sizes.items():
        out_path = os.path.join(ASSETS_DIR, filename)
        icon_img = create_factory_icon(sz)
        icon_img.save(out_path, "PNG")
        print(f"[OK] Đã tạo icon {filename} ({sz}x{sz}) -> {out_path}")

if __name__ == "__main__":
    main()
