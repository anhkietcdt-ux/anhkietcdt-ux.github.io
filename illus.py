"""Hình minh họa SVG tự vẽ cho bản đồ quy trình và trang Vòng đời chip.

xsec(layers, hl=None, label=None)  -> mặt cắt một unit qua từng công đoạn back-end
life_art(kind, labels=False)       -> hình cho từng chặng vòng đời (labels=True: có chú thích)
"""
import itertools
import math

_uid = itertools.count(1)
FONT = 'font-family="Be Vietnam Pro,Segoe UI,Roboto,Arial,sans-serif"'

# bảng màu
INK, MUTE = "#1c2530", "#66727f"
ORG, BLUE, GREEN = "#e8731a", "#0b6e99", "#2f7d4f"


def _defs(p):
    """Gradient dùng chung, id có tiền tố riêng cho từng hình để không đụng nhau."""
    return f"""<defs>
<linearGradient id="{p}bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7fafc"/><stop offset="1" stop-color="#e8f0f5"/></linearGradient>
<linearGradient id="{p}si" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b7c8e"/><stop offset=".5" stop-color="#4b5b6c"/><stop offset="1" stop-color="#36434f"/></linearGradient>
<linearGradient id="{p}sub" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f9c72"/><stop offset="1" stop-color="#2b6a48"/></linearGradient>
<linearGradient id="{p}cu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6b072"/><stop offset="1" stop-color="#c8702c"/></linearGradient>
<radialGradient id="{p}ball" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#ffffff"/><stop offset=".35" stop-color="#d5dbe1"/><stop offset="1" stop-color="#8996a3"/></radialGradient>
<linearGradient id="{p}paste" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c4ccd3"/><stop offset="1" stop-color="#8d99a5"/></linearGradient>
<linearGradient id="{p}uf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7c789"/><stop offset="1" stop-color="#e39a4c"/></linearGradient>
<linearGradient id="{p}emc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d4651"/><stop offset=".08" stop-color="#2a3139"/><stop offset="1" stop-color="#1b2027"/></linearGradient>
<linearGradient id="{p}glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9f0fb"/><stop offset="1" stop-color="#a9d6ee"/></linearGradient>
<linearGradient id="{p}metal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8e9aa6"/><stop offset=".45" stop-color="#e4e9ee"/><stop offset="1" stop-color="#7d8995"/></linearGradient>
<linearGradient id="{p}wafer" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e9eef3"/><stop offset=".5" stop-color="#b7c3cf"/><stop offset="1" stop-color="#dfe6ec"/></linearGradient>
<filter id="{p}sh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#1c2530" flood-opacity=".18"/></filter>
<filter id="{p}glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>"""


def _txt(x, y, s, size=10, color=INK, anchor="middle", weight=600):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}" {FONT} '
            f'stroke="#fff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">{s}</text>')


def _callout(x, y, tx, ty, s, color=ORG, size=10.5, W=320):
    """Nhãn có đường dẫn: chấm tại (x,y), chữ tại (tx,ty). Tự dịch chữ để không tràn khỏi khung rộng W."""
    tw = len(s) * size * 0.56
    anchor = "start" if tx > x + 4 else ("end" if tx < x - 4 else "middle")
    if anchor == "start" and tx + 3 + tw > W - 6:
        anchor, tx = "end", W - 9
    elif anchor == "end" and tx - 3 - tw < 6:
        anchor, tx = "start", 9
    elif anchor == "middle":
        tx = min(max(tx, 6 + tw / 2), W - 6 - tw / 2)
    off = 3 if anchor == "start" else -3 if anchor == "end" else 0
    a, b = {"start": (tx + off, tx + off + tw), "end": (tx + off - tw, tx + off), "middle": (tx - tw / 2, tx + tw / 2)}[anchor]
    lx = min(max(x, a), b)  # điểm nối gần chấm nhất trên chiều ngang của chữ
    ly = ty + 3 if y > ty else ty - size - 1
    return (f'<path d="M{x} {y} L{lx:.1f} {ly}" stroke="{color}" stroke-width="1.2" fill="none"/>'
            f'<circle cx="{x}" cy="{y}" r="2.4" fill="{color}" stroke="#fff" stroke-width="1"/>'
            + _txt(tx + off, ty, s, size, color, anchor, 700))


def _svg(w, h, p, body, bg=True):
    back = f'<rect width="{w}" height="{h}" rx="14" fill="url(#{p}bg)"/>' if bg else ""
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-hidden="true">{_defs(p)}{back}{body}</svg>'


# ---------------------------------------------------------------- mặt cắt back-end
X_BUMP = (84, 102, 120, 138, 156)
LABELS = {"sub": "substrate", "paste": "kem hàn", "die": "die úp ngược", "joint": "mối hàn", "flux": "cặn flux",
          "uf": "underfill", "mold": "EMC", "balls": "bi hàn", "mark": "mã khắc laser", "tape": "tape + ring frame",
          "cut": "đường cắt", "done": "thành phẩm", "clean": "đã sạch flux"}


def xsec(layers, hl=None, label=None, w=240, h=140, bg=True):
    """Mặt cắt minh họa. hl = lớp được tô nổi + gắn nhãn (mặc định không có)."""
    p = f"x{next(_uid)}_"
    L = set(layers)
    unit = "done" in L or "unit" in L
    x0, x1 = (34, 206) if unit else (6, 234)
    g = []
    gl = lambda k: f' filter="url(#{p}glow)"' if hl == k else ""
    # tape + frame
    if "tape" in L:
        g.append(f'<rect x="4" y="117" width="232" height="6" rx="2" fill="#9fcbe8"{gl("tape")}/>'
                 f'<rect x="2" y="108" width="10" height="22" rx="2" fill="url(#{p}metal)"/><rect x="228" y="108" width="10" height="22" rx="2" fill="url(#{p}metal)"/>')
    # substrate: lõi + các lớp đồng + via
    g.append(f'<g{gl("sub")}><rect x="{x0}" y="78" width="{x1 - x0}" height="18" rx="2" fill="url(#{p}sub)"/>')
    for yy in (82.5, 87, 91.5):
        g.append(f'<path d="M{x0 + 3} {yy}H{x1 - 3}" stroke="#d88a45" stroke-width="1" opacity=".55" stroke-dasharray="14 4"/>')
    for vx in range(x0 + 14, x1 - 6, 24):
        g.append(f'<rect x="{vx}" y="80" width="2.4" height="14" fill="#d88a45" opacity=".6"/>')
    g.append("</g>")
    g += [f'<rect x="{x - 7}" y="75" width="14" height="3" rx="1" fill="url(#{p}cu)"/>' for x in X_BUMP]
    # bi hàn mặt dưới
    if "balls" in L:
        xs = (52, 86, 120, 154, 188) if unit else (18, 52, 86, 120, 154, 188, 222)
        g.append(f'<g{gl("balls")}>' + "".join(
            f'<rect x="{x - 7}" y="96" width="14" height="2.5" fill="url(#{p}cu)"/><circle cx="{x}" cy="106" r="8.5" fill="url(#{p}ball)"/>' for x in xs) + "</g>")
    # EMC
    if "mold" in L:
        g.append(f'<rect x="{x0}" y="24" width="{x1 - x0}" height="54" rx="2" fill="url(#{p}emc)"{gl("mold")}/>'
                 f'<path d="M{x0 + 2} 25.5H{x1 - 2}" stroke="#56606b" stroke-width="1"/>')
    if "paste" in L:
        g.append(f'<g{gl("paste")}>' + "".join(f'<rect x="{x - 6.5}" y="66" width="13" height="9" rx="3" fill="url(#{p}paste)"/>'
                                                 f'<circle cx="{x - 2}" cy="69" r=".9" fill="#eef1f4"/><circle cx="{x + 2.5}" cy="71.5" r=".9" fill="#eef1f4"/>'
                                                 for x in X_BUMP) + "</g>")
    if "die" in L:
        joint = "joint" in L
        dy = 46 if joint else 40
        if "uf" in L:
            g.append(f'<path d="M58 78 C64 77 66 70 70 {dy + 18} H170 C174 70 176 77 182 78 Z" fill="url(#{p}uf)"{gl("uf")}/>')
        if joint:
            g.append(f'<g{gl("joint")}>' + "".join(f'<path d="M{x - 5} 64 C{x - 9} 68 {x - 9} 72 {x - 6.5} 75 H{x + 6.5} C{x + 9} 72 {x + 9} 68 {x + 5} 64 Z" fill="url(#{p}ball)"/>'
                                                     for x in X_BUMP) + "</g>")
        else:
            g += [f'<rect x="{x - 3}" y="{dy + 18}" width="6" height="3" fill="url(#{p}cu)"/><circle cx="{x}" cy="{dy + 25}" r="4.6" fill="url(#{p}ball)"/>' for x in X_BUMP]
        if "flux" in L:
            g.append(f'<g{gl("flux")}>' + "".join(f'<ellipse cx="{x}" cy="73" rx="10" ry="3.4" fill="#f5d37a" opacity=".8"/>' for x in X_BUMP) + "</g>")
        op = ' opacity=".92"' if "mold" in L else ""
        g.append(f'<g{gl("die")}{op}><rect x="70" y="{dy}" width="100" height="18" rx="2" fill="url(#{p}si)"/>'
                 f'<rect x="70" y="{dy + 14}" width="100" height="4" fill="#7d8fa2" opacity=".7"/>'
                 f'<path d="M74 {dy + 4}h92" stroke="#8fa1b4" stroke-width=".8" opacity=".7"/></g>')
    if "mark" in L:
        g.append(f'<text x="174" y="38" font-size="9" font-family="monospace" font-weight="700" fill="#f6a65f"{gl("mark")}>A1B2</text>')
    if "cut" in L:
        for x in (34, 206):
            g.append(f'<rect x="{x - 2.5}" y="22" width="5" height="{95 if not unit else 76}" fill="url(#{p}bg)"/>')
        if not unit:
            g.append(f'<circle cx="34" cy="8" r="13" fill="url(#{p}metal)" stroke="#66727f" stroke-width=".8"/><circle cx="34" cy="8" r="3" fill="#66727f"/>')
    if "done" in L:
        g.append(f'<g filter="url(#{p}sh)"><circle cx="222" cy="18" r="11" fill="{GREEN}"/><path d="M216.5 18l4 4 7-8" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round"/></g>')
    # nhãn lớp mới
    if hl:
        txt = label or LABELS.get(hl, hl)
        pos = {"sub": (60, 90, 40, 134), "paste": (102, 70, 70, 20), "die": (150, 46, 186, 20), "joint": (138, 70, 196, 52),
               "flux": (156, 74, 200, 56), "uf": (176, 74, 206, 52), "mold": (196, 40, 214, 16), "balls": (154, 112, 190, 134),
               "mark": (186, 35, 214, 14), "tape": (110, 120, 110, 136), "cut": (206, 60, 226, 14), "clean": (138, 72, 196, 50)}
        if hl in pos:
            x, y, tx, ty = pos[hl]
            g.append(_callout(x, y, tx, ty, txt, size=13, W=w))
    return _svg(w, h, p, "".join(g), bg)


# ---------------------------------------------------------------- vòng đời
def life_art(kind, labels=False):
    p = f"l{next(_uid)}_"
    W, H = 320, 200
    c = (lambda *a, **k: _callout(*a, **k)) if labels else (lambda *a, **k: "")
    f = globals().get(f"_art_{kind}")
    body = f(p, c) if f else ""
    return _svg(W, H, p, body)


def _art_spec(p, c):
    g = [f'<g filter="url(#{p}sh)"><rect x="78" y="14" width="164" height="172" rx="10" fill="#fff"/></g>',
         f'<rect x="78" y="14" width="164" height="26" rx="10" fill="{BLUE}"/><rect x="78" y="30" width="164" height="10" fill="{BLUE}"/>',
         _txt(160, 32, "SoC · Spec v1.0", 11, "#fff", weight=700).replace('stroke="#fff"', 'stroke="none"')]
    # sơ đồ khối
    blocks = (("CPU", 92, 52, 60, 34, BLUE), ("GPU", 160, 52, 34, 34, GREEN), ("NPU", 202, 52, 28, 34, "#8e5bb5"),
              ("Modem 5G", 92, 94, 70, 26, ORG), ("ISP", 170, 94, 26, 26, "#c98a3b"), ("I/O", 204, 94, 26, 26, "#6f86a0"))
    for (n, x, y, w, h, col) in blocks:
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{col}"/>'
                 f'<text x="{x + w / 2}" y="{y + h / 2 + 3.5}" font-size="9.5" font-weight="700" fill="#fff" text-anchor="middle" {FONT}>{n}</text>')
    g.append(f'<rect x="92" y="124" width="138" height="6" rx="3" fill="#c3ccd5"/>' + _txt(161, 129.5, "bus / NoC", 7, MUTE).replace('stroke-width="3"', 'stroke-width="0"'))
    g.append('<g font-size="9" fill="#3d4a57" ' + FONT + '><text x="92" y="148">Node: 4 nm · Package: FC-CSP</text>'
             '<text x="92" y="161">Công suất: &lt; 5 W · Giá mục tiêu</text></g>')
    g.append('<path d="M92 172h96" stroke="#dde3e8" stroke-width="5" stroke-linecap="round"/>')
    g.append(f'<g transform="rotate(8 268 60)"><rect x="244" y="40" width="54" height="44" rx="3" fill="#ffe7a3" filter="url(#{p}sh)"/>'
             f'<text x="271" y="60" font-size="9" font-weight="700" fill="#7a5a00" text-anchor="middle" {FONT}>mua IP</text>'
             f'<text x="271" y="72" font-size="9" font-weight="700" fill="#7a5a00" text-anchor="middle" {FONT}>hay tự làm?</text></g>')
    g.append(c(92, 69, 40, 60, "kiến trúc") + c(90, 152, 20, 166, "thông số đích"))
    return "".join(g)


def _art_design(p, c):
    g = [f'<g filter="url(#{p}sh)"><rect x="96" y="14" width="210" height="140" rx="10" fill="#1f2731"/></g>',
         '<rect x="104" y="22" width="194" height="124" rx="4" fill="#0f1620"/>']
    # layout chip trên màn hình
    g.append('<rect x="150" y="30" width="108" height="108" fill="#2a3644" stroke="#4d6175"/>')
    for (x, y, w, h, col) in ((156, 36, 44, 40, BLUE), (204, 36, 48, 22, GREEN), (204, 62, 48, 40, ORG),
                              (156, 80, 44, 22, "#c98a3b"), (156, 106, 96, 26, "#8e5bb5")):
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" opacity=".75"/>')
        for k in range(int(w // 6)):
            g.append(f'<path d="M{x + 3 + k * 6} {y + 2}v{h - 4}" stroke="#ffffff" stroke-width=".4" opacity=".35"/>')
    g.append('<path d="M200 56h4M180 76v4M228 58v4M200 92h4M204 102v4" stroke="#f2f7fa" stroke-width="1.6"/>')
    g.append(f'<path d="M174 154h54l8 16h-70z" fill="#3a4552"/><rect x="150" y="168" width="102" height="6" rx="3" fill="#2a333d"/>')
    # cửa sổ code
    g.append(f'<g filter="url(#{p}sh)"><rect x="12" y="40" width="112" height="98" rx="8" fill="#fff"/></g>'
             '<circle cx="24" cy="50" r="2.6" fill="#ef6b5e"/><circle cx="33" cy="50" r="2.6" fill="#f5be4f"/><circle cx="42" cy="50" r="2.6" fill="#5fc455"/>'
             '<g font-family="monospace" font-size="8.5"><text x="20" y="70" fill="#8e5bb5">always</text><text x="54" y="70" fill="#1c2530">@(posedge clk)</text>'
             '<text x="26" y="84" fill="#1c2530">q &lt;= d;</text><text x="20" y="98" fill="#8e5bb5">assign</text><text x="54" y="98" fill="#1c2530">y = a&amp;b;</text>'
             '<text x="20" y="112" fill="#2f7d4f">// verify ✓</text><text x="20" y="126" fill="#0b6e99">DFT: scan</text></g>')
    g.append(c(16, 130, 20, 170, "RTL", BLUE) + c(230, 82, 290, 182, "layout (GDSII)"))
    return "".join(g)


def _art_mask(p, c):
    g = [f'<g filter="url(#{p}sh)"><rect x="70" y="16" width="168" height="168" rx="6" fill="url(#{p}glass)"/></g>',
         '<rect x="70" y="16" width="168" height="168" rx="6" fill="none" stroke="#7fb6d6"/>',
         '<rect x="94" y="40" width="120" height="120" fill="#1f2933"/>']
    for i in range(2):
        for j in range(2):
            x, y = 100 + i * 58, 46 + j * 58
            g.append(f'<rect x="{x}" y="{y}" width="50" height="50" fill="#2b3742"/>')
            for k in range(5):
                g.append(f'<rect x="{x + 5 + k * 9}" y="{y + 6}" width="4" height="{18 + (k % 3) * 7}" fill="#cfe8f6"/>')
            g.append(f'<rect x="{x + 5}" y="{y + 40}" width="40" height="3" fill="#cfe8f6"/>')
    g.append(f'<rect x="86" y="32" width="136" height="136" fill="none" stroke="{ORG}" stroke-width="2" stroke-dasharray="6 4"/>')
    g += [f'<rect x="{x}" y="{y}" width="8" height="8" fill="#1f2933"/>' for (x, y) in ((76, 22), (224, 22), (76, 170), (224, 170))]
    g.append(c(214, 150, 280, 186, "lớp chrome") + c(80, 100, 30, 70, "thạch anh", BLUE) + c(222, 60, 284, 40, "pellicle") + c(150, 100, 30, 150, "4 die / shot", BLUE))
    return "".join(g)


def _art_material(p, c):
    g = [f'<g filter="url(#{p}sh)"><rect x="24" y="44" width="64" height="122" fill="url(#{p}metal)"/>'
         f'<ellipse cx="56" cy="44" rx="32" ry="10" fill="#e9eef3" stroke="#9aa7b2"/><ellipse cx="56" cy="166" rx="32" ry="10" fill="#8e9aa6"/></g>',
         '<path d="M56 14v22" stroke="#66727f" stroke-width="3"/><path d="M50 14h12" stroke="#66727f" stroke-width="3"/>',
         '<path d="M56 166 L50 180 L62 180 Z" fill="#8e9aa6"/>']
    for i in range(4):
        y = 150 - i * 15
        g.append(f'<ellipse cx="158" cy="{y + 3}" rx="48" ry="14" fill="#7d8995"/><ellipse cx="158" cy="{y}" rx="48" ry="14" fill="url(#{p}wafer)" stroke="#9aa7b2" stroke-width=".8"/>')
    g.append('<path d="M150 101 h16" stroke="#fff" stroke-width="2.5" opacity=".8"/>')
    g.append(f'<g filter="url(#{p}sh)"><rect x="232" y="64" width="34" height="112" rx="15" fill="{BLUE}"/></g>'
             '<rect x="242" y="48" width="14" height="18" rx="3" fill="#66727f"/><rect x="238" y="44" width="22" height="6" rx="2" fill="#4a5560"/>'
             '<text x="249" y="124" font-size="11" font-weight="700" fill="#fff" text-anchor="middle" ' + FONT + '>N₂</text>')
    g.append(f'<g filter="url(#{p}sh)"><path d="M278 104 h26 v66 a6 6 0 0 1 -6 6 h-14 a6 6 0 0 1 -6 -6z" fill="#fff" stroke="#9aa7b2"/></g>'
             '<rect x="284" y="92" width="14" height="12" rx="2" fill="#c98a3b"/><rect x="280" y="128" width="22" height="24" fill="#ffe7a3"/>'
             '<text x="291" y="144" font-size="9" font-weight="800" fill="#7a5a00" text-anchor="middle" ' + FONT + '>PR</text>')
    g.append(c(70, 100, 100, 20, "phôi Si", BLUE) + c(180, 112, 180, 190, "wafer") + c(249, 90, 210, 40, "khí") + c(291, 150, 300, 194, "hóa chất"))
    return "".join(g)


def _art_fab(p, c):
    g = [f'<defs><clipPath id="{p}wc"><circle cx="108" cy="100" r="80"/></clipPath></defs>',
         f'<g filter="url(#{p}sh)"><circle cx="108" cy="100" r="82" fill="url(#{p}wafer)"/></g>', f'<g clip-path="url(#{p}wc)">']
    cols = ("#5d7894", "#6a86a3", "#557089")
    bad_xy = None
    for i in range(14):
        for j in range(14):
            x, y = 24 + i * 12, 16 + j * 12
            if (x + 5 - 108) ** 2 + (y + 5 - 100) ** 2 > 76 ** 2:
                continue
            bad = (i * 7 + j * 5) % 23 == 0
            if bad and bad_xy is None and x < 110:
                bad_xy = (x + 5.5, y + 5.5)
            g.append(f'<rect x="{x}" y="{y}" width="11" height="11" rx="1" fill="{"#d9534f" if bad else cols[(i + j) % 3]}"/>')
    g.append('</g><path d="M100 181 a8 8 0 0 0 16 0" fill="url(#' + p + 'bg)"/>')
    g.append('<path d="M40 60 a80 80 0 0 1 60 -38" stroke="#fff" stroke-width="5" opacity=".35" fill="none" stroke-linecap="round"/>')
    # phóng to: mặt cắt transistor + dây kim loại
    g.append(f'<path d="M156 52 L214 30 M156 76 L214 150" stroke="#9aa7b2" stroke-dasharray="3 3"/>'
             f'<g filter="url(#{p}sh)"><rect x="214" y="22" width="96" height="136" rx="10" fill="#fff"/></g>')
    g.append('<rect x="222" y="120" width="80" height="28" fill="#b9c2cb"/>')
    for k, yy in enumerate((40, 56, 72, 88)):
        g.append(f'<rect x="222" y="{yy}" width="80" height="12" fill="#e8eef3"/>')
        for xx in range(226 + (k % 2) * 6, 298, 14):
            g.append(f'<rect x="{xx}" y="{yy + 3}" width="8" height="6" fill="url(#{p}cu)"/>')
    g.append('<rect x="222" y="104" width="80" height="16" fill="#dfe6ec"/>')
    for xx in (236, 262, 288):
        g.append(f'<rect x="{xx - 7}" y="106" width="14" height="6" rx="1" fill="{BLUE}"/><rect x="{xx - 2}" y="98" width="4" height="8" fill="#9aa7b2"/>'
                 f'<rect x="{xx - 11}" y="120" width="6" height="5" fill="#8e5bb5"/><rect x="{xx + 5}" y="120" width="6" height="5" fill="#8e5bb5"/>')
    g.append(_txt(262, 34, "phóng to", 8.5, MUTE))
    g.append(c(*(bad_xy or (70, 100)), 14, 16, "die lỗi (wafer sort)", "#d9534f") + c(296, 60, 262, 182, "BEOL: dây đồng") + c(236, 108, 180, 196, "FEOL: transistor", BLUE))
    return "".join(g)


def _art_substrate(p, c):
    g = [f'<g filter="url(#{p}sh)"><rect x="20" y="64" width="280" height="76" rx="4" fill="url(#{p}sub)"/></g>']
    for k, yy in enumerate((72, 86, 100, 114, 128)):
        g.append(f'<rect x="24" y="{yy}" width="272" height="4" fill="url(#{p}cu)" opacity="{.95 if k in (0, 4) else .7}"/>')
    g.append('<rect x="100" y="90" width="120" height="20" fill="#3c7d5a" opacity=".6"/>')
    for x in (60, 100, 140, 180, 220, 260):
        g.append(f'<rect x="{x - 2}" y="72" width="4" height="60" fill="#e8a363"/>')
    g += [f'<rect x="{x - 9}" y="58" width="18" height="6" rx="1.5" fill="url(#{p}cu)"/>' for x in (100, 140, 180, 220)]
    g += [f'<rect x="{x - 12}" y="140" width="24" height="5" rx="1.5" fill="url(#{p}cu)"/>' for x in (40, 100, 160, 220, 280)]
    g.append('<path d="M20 40 h280" stroke="#9aa7b2" stroke-dasharray="2 3"/>' + _txt(28, 34, "die sẽ gắn ở đây", 9, MUTE, "start", 500))
    g.append(c(140, 61, 200, 20, "pad nhỏ (nối bump)") + c(220, 142, 250, 190, "pad lớn (nối bi)") + c(60, 100, 20, 190, "via đồng", BLUE) + c(160, 100, 110, 190, "lõi", GREEN))
    return "".join(g)


def _art_package(p, c):
    s = xsec(["sub", "joint", "uf", "die", "mold", "balls", "mark", "unit"], w=240, h=140, bg=False)
    inner = s[s.index(">", s.index("<svg")) + 1: s.rindex("</svg>")]
    g = [f'<g transform="translate(20 16) scale(1.17)">{inner}</g>']
    g.append(c(160, 74, 130, 12, "die") + c(220, 106, 290, 96, "underfill") + c(110, 44, 40, 24, "EMC") + c(230, 58, 250, 12, "mã laser")
             + c(212, 140, 290, 186, "bi hàn") + c(84, 125, 40, 190, "substrate", GREEN) + c(160, 98, 170, 194, "bump"))
    return "".join(g)


def _art_test(p, c):
    g = [f'<g filter="url(#{p}sh)"><rect x="20" y="20" width="150" height="42" rx="8" fill="#3a4552"/></g>',
         '<rect x="30" y="30" width="60" height="22" rx="4" fill="#0f1620"/><path d="M34 44 l8 -6 8 8 8 -10 8 6 8 -4 8 4" stroke="#5fc455" stroke-width="1.6" fill="none"/>',
         '<circle cx="150" cy="41" r="6" fill="#5fc455"/>' + _txt(122, 44, "PASS", 9, "#5fc455", weight=800).replace('stroke="#fff"', 'stroke="#3a4552"'),
         '<rect x="84" y="62" width="22" height="32" fill="#66727f"/>',
         f'<g filter="url(#{p}sh)"><rect x="40" y="94" width="110" height="80" rx="8" fill="#d9822b"/></g>',
         '<rect x="58" y="108" width="74" height="54" rx="4" fill="#b86a1f"/>',
         f'<rect x="66" y="114" width="58" height="42" rx="3" fill="url(#{p}emc)"/>',
         '<text x="95" y="139" font-size="10" font-family="monospace" font-weight="700" fill="#f6a65f" text-anchor="middle">A1B2</text>']
    g += [f'<rect x="{x}" y="160" width="3" height="5" fill="#e8eef3"/>' for x in range(68, 124, 8)]
    # cuộn tape & reel
    g.append(f'<g filter="url(#{p}sh)"><circle cx="246" cy="104" r="58" fill="#dfe9f0" stroke="#9aa7b2"/></g>'
             '<circle cx="246" cy="104" r="44" fill="none" stroke="#c3ccd5" stroke-width="12"/>'
             '<circle cx="246" cy="104" r="18" fill="#9aa7b2"/><circle cx="246" cy="104" r="6" fill="#dfe9f0"/>')
    for k in range(10):
        a = math.radians(k * 36)
        g.append(f'<rect x="{246 + 44 * math.cos(a) - 3}" y="{104 + 44 * math.sin(a) - 3}" width="6" height="6" fill="#2a3139" transform="rotate({k * 36} {246 + 44 * math.cos(a)} {104 + 44 * math.sin(a)})"/>')
    g.append('<path d="M188 112 h-28" stroke="#9aa7b2" stroke-width="10"/>')
    g.append(c(60, 41, 50, 192, "ATE", BLUE) + c(150, 120, 180, 190, "socket trên handler") + c(290, 70, 300, 18, "tape & reel"))
    return "".join(g)


def _art_pcba(p, c):
    g = [f'<g filter="url(#{p}sh)"><rect x="14" y="22" width="292" height="156" rx="12" fill="url(#{p}sub)"/></g>']
    for (d) in ("M40 60 H110 V80", "M40 70 H100", "M200 50 H270", "M210 150 H280 V120", "M120 160 V140", "M160 40 V60", "M70 150 H110 V130"):
        g.append(f'<path d="{d}" stroke="#7cc39a" stroke-width="1.6" fill="none" opacity=".75"/>')
    g.append(f'<g filter="url(#{p}sh)"><rect x="112" y="64" width="72" height="72" rx="4" fill="url(#{p}emc)"/></g>'
             f'<text x="148" y="104" font-size="12" font-weight="800" fill="#f6a65f" text-anchor="middle" {FONT}>SoC</text>')
    g.append(f'<rect x="196" y="66" width="44" height="30" rx="3" fill="#36434f"/><text x="218" y="85" font-size="8.5" font-weight="700" fill="#cfd8e0" text-anchor="middle" {FONT}>RAM</text>')
    g.append(f'<rect x="196" y="104" width="30" height="30" rx="3" fill="#36434f"/><text x="211" y="122" font-size="7.5" font-weight="700" fill="#cfd8e0" text-anchor="middle" {FONT}>PMIC</text>')
    g.append(f'<rect x="250" y="40" width="40" height="22" rx="3" fill="url(#{p}metal)"/><rect x="40" y="94" width="46" height="34" rx="3" fill="url(#{p}metal)"/>'
             f'<text x="63" y="114" font-size="7.5" font-weight="700" fill="#3d4a57" text-anchor="middle" {FONT}>RF</text>')
    for (x, y) in ((36, 40), (48, 40), (60, 40), (36, 140), (48, 140), (92, 150), (240, 150), (252, 150), (264, 150), (250, 110), (262, 110), (274, 110), (98, 50)):
        g.append(f'<rect x="{x}" y="{y}" width="8" height="4" rx=".8" fill="#c98a3b"/><rect x="{x}" y="{y}" width="2" height="4" fill="#e4e9ee"/><rect x="{x + 6}" y="{y}" width="2" height="4" fill="#e4e9ee"/>')
    g.append('<rect x="282" y="80" width="18" height="40" rx="3" fill="#2a333d"/>')
    g.append(c(148, 70, 148, 14, "chip của chúng ta") + c(218, 70, 270, 194, "RAM", BLUE) + c(40, 42, 30, 194, "tụ, trở", GREEN) + c(290, 100, 312, 16, "connector"))
    return "".join(g)


def _art_phone(p, c):
    g = []
    layers = (("vỏ sau", "#c3ccd5", 0), ("pin", "#2f7d4f", 1), ("bo mạch", "#2b6a48", 2), ("khung", "url(#" + p + "metal)", 3), ("màn hình", "#1c2530", 4))
    for name, col, k in layers:
        x, y = 30 + k * 46, 60 - k * 8
        g.append(f'<g transform="translate({x} {y}) skewY(-12)" filter="url(#{p}sh)"><rect width="70" height="118" rx="12" fill="{col}"/>')
        if name == "màn hình":
            g.append(f'<rect x="5" y="8" width="60" height="102" rx="8" fill="url(#{p}glass)"/><rect x="28" y="3" width="14" height="3" rx="1.5" fill="#55606c"/>'
                     '<rect x="12" y="20" width="12" height="12" rx="3" fill="#0b6e99"/><rect x="29" y="20" width="12" height="12" rx="3" fill="#e8731a"/><rect x="46" y="20" width="12" height="12" rx="3" fill="#2f7d4f"/>')
        if name == "bo mạch":
            g.append('<rect x="8" y="10" width="54" height="40" rx="4" fill="#3f8a62"/><rect x="22" y="18" width="20" height="20" rx="2" fill="#1f252c"/>'
                     '<text x="32" y="31" font-size="6.5" font-weight="800" fill="#f6a65f" text-anchor="middle">SoC</text>')
        if name == "pin":
            g.append('<rect x="8" y="30" width="54" height="74" rx="6" fill="#3a9a66"/><path d="M33 52 l-6 14 h8 l-4 14 l12 -18 h-8 l4 -10z" fill="#fff"/>')
        if name == "vỏ sau":
            g.append('<circle cx="18" cy="18" r="7" fill="#1c2530"/><circle cx="18" cy="35" r="7" fill="#1c2530"/>')
        g.append("</g>")
    g.append(c(70, 150, 40, 194, "vỏ sau", MUTE) + c(116, 140, 100, 194, "pin", GREEN) + c(178, 80, 150, 14, "bo mạch + SoC")
             + c(214, 150, 210, 194, "khung", MUTE) + c(270, 110, 300, 194, "màn hình", BLUE))
    return "".join(g)


def _art_user(p, c):
    g = [f'<g filter="url(#{p}sh)"><path d="M28 78 h88 l-10 98 h-68z" fill="{ORG}"/></g>',
         '<path d="M50 78 c0 -34 44 -34 44 0" fill="none" stroke="#b85a14" stroke-width="5" stroke-linecap="round"/>',
         _txt(72, 132, "SHOP", 11, "#fff", weight=800).replace('stroke="#fff"', 'stroke="none"'),
         f'<g filter="url(#{p}sh)"><rect x="140" y="18" width="88" height="164" rx="16" fill="#1c2530"/></g>',
         f'<rect x="146" y="28" width="76" height="146" rx="10" fill="url(#{p}glass)"/><rect x="172" y="22" width="24" height="4" rx="2" fill="#55606c"/>']
    for i in range(3):
        for j in range(4):
            col = (BLUE, ORG, GREEN, "#8e5bb5", "#d9534f", "#c98a3b")[(i + j * 2) % 6]
            g.append(f'<rect x="{154 + i * 22}" y="{40 + j * 22}" width="16" height="16" rx="4" fill="{col}"/>')
    g.append(f'<g filter="url(#{p}sh)"><rect x="236" y="58" width="74" height="40" rx="10" fill="#fff"/></g>'
             f'<text x="273" y="76" font-size="9" font-weight="700" fill="{GREEN}" text-anchor="middle" {FONT}>Cập nhật</text>'
             f'<text x="273" y="89" font-size="9" font-weight="700" fill="{GREEN}" text-anchor="middle" {FONT}>phần mềm ✓</text>')
    g.append(f'<g filter="url(#{p}sh)"><rect x="236" y="112" width="74" height="40" rx="10" fill="#fff"/></g>'
             f'<text x="273" y="130" font-size="9" font-weight="700" fill="{BLUE}" text-anchor="middle" {FONT}>Bảo hành</text>'
             f'<text x="273" y="143" font-size="9" font-weight="700" fill="{BLUE}" text-anchor="middle" {FONT}>sửa chữa</text>')
    g.append('<path d="M184 166 c-10 -8 -15 -13 -15 -19 a7 7 0 0 1 15 -3.5 a7 7 0 0 1 15 3.5 c0 6 -5 11 -15 19z" fill="#d9534f"/>')
    return "".join(g)


def _art_recycle(p, c):
    g = ['<circle cx="160" cy="100" r="66" fill="none" stroke="' + GREEN + '" stroke-width="10" stroke-dasharray="110 28.2" stroke-linecap="round"/>']
    for i in range(3):
        q = math.radians(i * 120 + 92)
        x, y = 160 + 66 * math.cos(q), 100 + 66 * math.sin(q)
        tx, ty, nx, ny = -math.sin(q), math.cos(q), math.cos(q), math.sin(q)
        pts = [(x + 14 * tx, y + 14 * ty), (x + 12 * nx, y + 12 * ny), (x - 12 * nx, y - 12 * ny)]
        g.append('<path d="M' + " L".join(f"{u:.1f} {v:.1f}" for u, v in pts) + f'z" fill="{GREEN}"/>')
    g.append(f'<g filter="url(#{p}sh)"><rect x="126" y="74" width="68" height="52" rx="6" fill="url(#{p}sub)"/></g>'
             f'<rect x="146" y="88" width="26" height="24" rx="2" fill="url(#{p}emc)"/>')
    items = ((40, 40, "#c8702c", "Cu"), (40, 160, "#e5b53c", "Au"), (280, 40, "#c3ccd5", "Ag"), (280, 160, "#2f7d4f", "pin"))
    for x, y, col, s in items:
        g.append(f'<g filter="url(#{p}sh)"><circle cx="{x}" cy="{y}" r="20" fill="{col}"/></g>'
                 f'<text x="{x}" y="{y + 4.5}" font-size="12" font-weight="800" fill="#fff" text-anchor="middle" {FONT}>{s}</text>')
        g.append(f'<path d="M{x + (22 if x < 160 else -22)} {y} L{160 + (-58 if x < 160 else 58)} {y + (20 if y < 100 else -20)}" stroke="#9aa7b2" stroke-dasharray="3 3"/>')
    g.append(c(160, 126, 160, 194, "bo mạch cũ", MUTE))
    return "".join(g)
