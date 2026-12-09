"""入口頁 App 圖示重製：四個工具圖示放大、外框與間距縮小，順序改為 車行路線、道路表／勤務申請、會勘紀錄。
用法：python3 tools/make_app_icon.py（直接覆寫 assets/ 的 app-*.png、apple-touch-icon.png、favicon-64.png）
來源：assets/icon-*.png（192px，入口頁磚塊用的同一組圖）。"""
import sys
from PIL import Image, ImageDraw, ImageFilter

import os
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets') + '/'
OUT = sys.argv[1] if len(sys.argv) > 1 else A
BG = (23, 58, 61, 255)
ORDER = ['guard', 'road', 'duty', 'survey']
INSET = float(sys.argv[2]) if len(sys.argv) > 2 else 0.09   # 每邊裁掉的比例：把圖案放大

def rounded_mask(size, r, ss=4):
    m = Image.new('L', (size * ss, size * ss), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, size * ss - 1, size * ss - 1], r * ss, fill=255)
    return m.resize((size, size), Image.LANCZOS)

def tile(name, size):
    src = Image.open(A + f'icon-{name}.png').convert('RGBA')
    w = src.width; c = round(w * INSET)
    im = src.crop((c, c, w - c, w - c)).resize((size, size), Image.LANCZOS)
    if size > w - 2 * c:   # 放大時稍微銳利化
        im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
    im.putalpha(rounded_mask(size, round(size * 0.22)))
    return im

def icon(canvas, span, gap, outer_r=None, transparent_corners=False):
    """span：2x2 方陣的總邊長（像素，以 canvas 為準）"""
    ss = 2   # 先畫大一倍再縮小，邊緣較平滑
    C, S, G = canvas * ss, round(span * ss), round(gap * ss)
    t = (S - G) // 2
    img = Image.new('RGBA', (C, C), (0, 0, 0, 0))
    bg = Image.new('RGBA', (C, C), BG)
    if transparent_corners:
        img.paste(bg, (0, 0), rounded_mask(C, round(outer_r * ss)))
    else:
        img = bg
    o = (C - (2 * t + G)) // 2
    for i, n in enumerate(ORDER):
        x = o + (i % 2) * (t + G); y = o + (i // 2) * (t + G)
        tl = tile(n, t)
        img.alpha_composite(tl, (x, y))
    return img.resize((canvas, canvas), Image.LANCZOS)

# 一般圖示（透明圓角外框）：原本方陣約 400px，改 446px
for s in (512, 192):
    k = s / 512
    icon(s, 446 * k, 12 * k, outer_r=112 * k, transparent_corners=True).save(OUT + f'app-{s}.png', optimize=True)
# maskable：系統會再裁成圓形或圓角，重要內容要在中央 80% 的圓內；原本維持約 316px（圖示本身已放大）
for s in (512, 192):
    k = s / 512
    icon(s, 316 * k, 10 * k).save(OUT + f'app-maskable-{s}.png', optimize=True)
# iPhone 主畫面：系統自己加圓角，滿版底色，方陣可以更大
icon(180, 180 * 0.88, 180 * 0.025).convert('RGB').save(OUT + 'apple-touch-icon.png', optimize=True)
# 分頁小圖示
icon(64, 64 * 0.94, 64 * 0.03, outer_r=64 * 0.2, transparent_corners=True).save(OUT + 'favicon-64.png', optimize=True)
print('ok', OUT)
