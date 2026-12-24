"""Ảnh xem trước khi chia sẻ link (Open Graph / Twitter), 1200x630, tạo lúc build bằng Pillow.

Không có Pillow hoặc thiếu font thì available() trả False và build bỏ qua ảnh (vẫn có thẻ meta chữ).
Font: Be Vietnam Pro (SIL OFL, xem fonts/OFL.txt).
"""
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError:  # build vẫn chạy được khi chưa cài Pillow
    Image = None

W, H = 1200, 630
FONTS = Path(__file__).parent / "fonts"
ORG, BLUE, FG, MUTE = (232, 115, 26), (11, 110, 153), (28, 37, 48), (102, 114, 127)
_bg = None


def available():
    return Image is not None and (FONTS / "BeVietnamPro-Bold.ttf").exists() and (FONTS / "BeVietnamPro-Medium.ttf").exists()


def _font(weight, size):
    return ImageFont.truetype(str(FONTS / f"BeVietnamPro-{weight}.ttf"), size)


def _background():
    """Nền giống site: màu kem, ba đốm màu mờ (cam, xanh, lục), dải cam bên trái. Vẽ một lần rồi dùng lại."""
    global _bg
    if _bg is None:
        img = Image.new("RGB", (W, H), (251, 248, 244))
        blobs = Image.new("RGB", (W, H), (251, 248, 244))
        d = ImageDraw.Draw(blobs)
        d.ellipse((-260, -300, 420, 330), fill=(255, 214, 182))
        d.ellipse((860, 120, 1480, 760), fill=(200, 232, 246))
        d.ellipse((380, 470, 980, 1020), fill=(219, 241, 225))
        img = Image.blend(img, blobs.filter(ImageFilter.GaussianBlur(110)), 0.75)
        d = ImageDraw.Draw(img)
        d.rectangle((0, 0, 14, H), fill=ORG)
        _bg = img
    return _bg.copy()


def _wrap(draw, text, font, width):
    lines, cur = [], ""
    for word in text.split():
        t = f"{cur} {word}".strip()
        if cur and draw.textlength(t, font=font) > width:
            lines.append(cur)
            cur = word
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def make(path: Path, title: str, label: str, foot: str, domain: str):
    """Ghi ảnh JPEG vào path: nhãn (tên mục) trên cùng, tiêu đề lớn ở giữa, tên site + domain ở chân."""
    img = _background()
    d = ImageDraw.Draw(img)
    x, maxw = 84, W - 84 * 2

    # nhãn mục: viên thuốc cam chữ trắng
    lf = _font("Bold", 26)
    lw = d.textlength(label, font=lf)
    d.rounded_rectangle((x, 70, x + lw + 44, 70 + 50), radius=25, fill=ORG)
    d.text((x + 22, 70 + 25), label, font=lf, fill=(255, 255, 255), anchor="lm")

    # tiêu đề: thu cỡ chữ tới khi vừa 4 dòng
    for size in (68, 62, 56, 50, 46, 42):
        tf = _font("Bold", size)
        lines = _wrap(d, title, tf, maxw)
        if len(lines) <= 3 or (len(lines) <= 4 and size <= 56):  # 4 dòng thì chữ nhỏ lại cho thoáng
            break
    if len(lines) > 4:
        lines = lines[:4]
        while lines[3] and d.textlength(lines[3] + "…", font=tf) > maxw:
            lines[3] = lines[3].rsplit(" ", 1)[0] if " " in lines[3] else lines[3][:-1]
        lines[3] += "…"
    lh = round(size * 1.32)
    top, bottom = 150, 500
    y = top + (bottom - top - lh * len(lines)) // 2
    for ln in lines:
        d.text((x, y + lh // 2), ln, font=tf, fill=FG, anchor="lm")
        y += lh

    # chân: vạch xanh, tên site, domain
    d.rectangle((x, 534, x + 64, 539), fill=BLUE)
    d.text((x, 572), foot, font=_font("Bold", 28), fill=FG, anchor="lm")
    d.text((W - 84, 572), domain, font=_font("Medium", 24), fill=MUTE, anchor="rm")

    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, "JPEG", quality=86, optimize=True, progressive=True)
