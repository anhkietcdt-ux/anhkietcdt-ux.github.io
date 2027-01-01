#!/usr/bin/env python3
"""Dựng website từ content/ ra site/.

  python build.py            # dựng
  python build.py --serve    # dựng rồi mở http://localhost:8000
"""
import datetime as dt, html, json, re, shutil, sys, unicodedata
from pathlib import Path
from urllib.parse import quote

import markdown
import yaml
from illus import xsec, life_art
import og

ROOT = Path(__file__).parent
CONTENT, OUT, ASSETS = ROOT / "content", ROOT / "site", ROOT / "assets"
CFG = yaml.safe_load((ROOT / "site.yaml").read_text(encoding="utf-8"))
BASE = "/"
MD_EXT = ["extra", "toc", "sane_lists", "admonition"]
OG_DEFAULT = None  # ảnh xem trước mặc định (đặt trong build() khi tạo được)


# ---------- đọc nội dung ----------
def read_md(path: Path, with_toc=False):
    text = path.read_text(encoding="utf-8")
    meta = {}
    if text.startswith("---"):
        _, fm, text = text.split("---", 2)
        meta = yaml.safe_load(fm) or {}
    md = markdown.Markdown(extensions=MD_EXT)
    body = md.convert(text)
    body = body.replace("<table>", '<div class="tbx"><div class="tbl"><table>').replace("</table>", "</table></div></div>")
    return (meta, body, md.toc_tokens) if with_toc else (meta, body)


def fold(s: str) -> str:
    """Bỏ dấu tiếng Việt, chữ thường — dùng cho slug và tìm kiếm."""
    s = unicodedata.normalize("NFD", str(s).replace("đ", "d").replace("Đ", "D"))
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower()


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", fold(s)).strip("-")


def to_date(v):
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    return dt.date.fromisoformat(str(v)) if v else None


def fix_relative(body: str) -> str:
    """Bài dạng 1 file (ten-bai.md) nằm sâu thêm 1 cấp khi xuất ra → sửa link ảnh tương đối."""
    return re.sub(r'(src|href)="(?!https?:|/|#|mailto:|data:|\.\./)([^"]+)"', r'\1="../\2"', body)


def plain(body_html: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body_html))).strip()


def sort_key(p):
    # bài có `order` xếp trước theo số thứ tự; còn lại theo ngày mới nhất
    return (0, p["order"], "") if p["order"] is not None else (1, 0, -(p["date"] or dt.date.min).toordinal())


def load_posts():
    posts = []
    for sec in CFG["sections"]:
        d = CONTENT / sec["dir"]
        if not d.exists():
            continue
        for f in sorted(d.rglob("*.md")):
            if f.name.startswith("_"):
                continue
            bundle = f.name == "index.md"
            slug = f.parent.name if bundle else f.stem
            meta, body, toc = read_md(f, with_toc=True)
            if meta.get("draft"):
                continue
            posts.append({
                "title": str(meta.get("title") or slug),
                "date": to_date(meta.get("date")),
                "order": meta.get("order"),
                "tags": [str(t) for t in (meta.get("tags") or [])],
                "summary": str(meta.get("summary") or ""),
                "section": sec,
                "url": f"{BASE}{sec['dir']}/{slug}/",
                "out": OUT / sec["dir"] / slug / "index.html",
                "body": body if bundle else fix_relative(body),
                "toc": toc,
                "slug": slug,
                "mins": max(1, round(len(plain(body).split()) / 220)),
            })
    return posts


# ---------- giao diện ----------
def e(s):
    return html.escape(str(s))


def fmt(d):
    return d.strftime("%d/%m/%Y") if d else ""


def nav(active):
    items = []
    items += [(f"{BASE}{s['dir']}/", s["name"], s["dir"]) for s in CFG["sections"]]
    if (CONTENT / "gioi-thieu.md").exists():
        items.append((f"{BASE}gioi-thieu/", "Giới thiệu", "gioi-thieu"))
    if (ROOT / "lifecycle.yaml").exists():
        items.append((f"{BASE}vong-doi/", "Vòng đời chip", "vong-doi"))
    if (ROOT / "travel.yaml").exists():
        items.append((f"{BASE}du-lich/", "Hành trình khám phá", "du-lich"))
    if (ROOT / "books.yaml").exists():
        items.append((f"{BASE}tu-sach/", "Tủ sách", "tu-sach"))
    if (ASSETS / "chanh-phap.js").exists():
        items.append((f"{BASE}chanh-phap/", "Chánh Pháp", "chanh-phap"))
    if (CONTENT / "cv.md").exists():
        items.append((f"{BASE}cv/", "Đôi nét về bản thân", "cv"))
    return "".join(f'<a href="{u}"{" class=on" if k == active else ""}>{e(n)}</a>' for u, n, k in items)


def social_meta(path: Path, title, desc, image=None, article=None):
    """Thẻ canonical, Open Graph và Twitter card cho một trang."""
    site = CFG.get("url", "").rstrip("/")
    rel = path.relative_to(OUT).as_posix()
    if not rel.endswith("index.html"):  # 404.html: không index, không canonical
        return '<meta name="robots" content="noindex">'
    url = site + BASE + rel[: -len("index.html")]
    img = image or OG_DEFAULT
    full_desc = desc
    if len(desc) > 200:  # Twitter cắt ở 200 ký tự; meta description giữ nguyên
        d0 = html.unescape(desc)
        desc = e(d0[:197].rsplit(" ", 1)[0].rstrip(",;:") + "…") if len(d0) > 200 else desc
    m = [f'<link rel="canonical" href="{e(url)}">',
         f'<meta property="og:type" content="{"article" if article else "website"}">',
         f'<meta property="og:site_name" content="{e(CFG["title"])}">', '<meta property="og:locale" content="vi_VN">',
         f'<meta property="og:title" content="{e(title)}">', f'<meta property="og:description" content="{desc}">',
         f'<meta property="og:url" content="{e(url)}">']
    if img:
        m += [f'<meta property="og:image" content="{e(site + img)}">', f'<meta property="og:image:width" content="{og.W}">',
              f'<meta property="og:image:height" content="{og.H}">', '<meta property="og:image:type" content="image/jpeg">',
              f'<meta property="og:image:alt" content="{e(title)}">', '<meta name="twitter:card" content="summary_large_image">',
              f'<meta name="twitter:image" content="{e(site + img)}">']
    else:
        m.append('<meta name="twitter:card" content="summary">')
    m += [f'<meta name="twitter:title" content="{e(title)}">', f'<meta name="twitter:description" content="{desc}">']
    if article:
        d, sec, tags = article
        if d:
            m.append(f'<meta property="article:published_time" content="{d.isoformat()}">')
        m.append(f'<meta property="article:section" content="{e(sec)}">')
        m += [f'<meta property="article:tag" content="{e(t)}">' for t in tags]
    m.append(json_ld(url, site, rel, title, html.unescape(full_desc), img, article))
    return "\n" + "".join(m)


def json_ld(url, site, rel, title, desc, img, article):
    """Dữ liệu có cấu trúc schema.org: WebSite ở trang chủ; BlogPosting + BreadcrumbList ở bài viết."""
    home = site + BASE
    author = {"@type": "Person", "name": CFG.get("author", ""), "url": home}
    if rel == "index.html":
        data = {"@context": "https://schema.org", "@type": "WebSite", "name": CFG["title"], "url": home,
                "description": desc, "inLanguage": "vi", "author": author}
    elif article:
        d, sec, tags = article
        post = {"@type": "BlogPosting", "headline": title, "description": desc, "url": url,
                "mainEntityOfPage": url, "inLanguage": "vi", "author": author, "articleSection": sec}
        if d:
            post["datePublished"] = d.isoformat()
        if img:
            post["image"] = site + img
        if tags:
            post["keywords"] = ", ".join(tags)
        crumbs = [("Trang chủ", home), (sec, home + rel.split("/")[0] + "/"), (title, url)]
        bc = {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}
        data = {"@context": "https://schema.org", "@graph": [post, bc]}
    else:
        return ""
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/ld+json">{js}</script>'


def card(path: Path, title, label):
    """Tạo ảnh xem trước 1200x630 tại path (trong site/), trả về URL; không tạo được thì None."""
    if not og.available():
        return None
    og.make(path, title, label, CFG["title"], CFG.get("url", "").split("//")[-1].rstrip("/"))
    return BASE + path.relative_to(OUT).as_posix()


# Nút sáng/tối: không áp cho các trang có giao diện riêng (du lịch, báo cáo ngày, chánh pháp, CV) — các trang đó theo hệ điều hành như cũ
NO_THEME = ("du-lich", "bao-cao-ngay", "chanh-phap", "cv")
THEME_HEAD = ("<script>try{var t=localStorage.getItem('chris-theme');"
              "if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t)}catch(e){}</script>")
THEME_BTN = ('<button class="thm" type="button" aria-label="Đổi nền sáng / tối" title="Đổi nền sáng / tối">'
             '<svg class="thm-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg>'
             '<svg class="thm-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/>'
             '<path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg></button>')


def theme_css(css: str) -> str:
    """Mỗi khối @media(prefers-color-scheme:dark) → (1) chỉ áp khi người xem chưa chọn nền sáng,
    (2) thêm bản sao áp khi người xem chọn nền tối (html[data-theme=dark]). Dùng :where() để giữ nguyên độ ưu tiên."""
    def split_top(s, ch=","):
        out, depth, cur = [], 0, ""
        for c in s:
            depth += c in "([" ; depth -= c in ")]"
            if c == ch and depth == 0:
                out.append(cur); cur = ""
            else:
                cur += c
        return out + [cur]

    def pre(sel, cond):
        sel = sel.strip()
        if not sel:
            return sel
        if sel.startswith(":root"):
            return f":root:where({cond})" + sel[5:]
        if re.match(r"html(?![\w-])", sel):
            return f"html:where({cond})" + sel[4:]
        return f":where(html{cond}) {sel}"

    def rules(block, cond):
        out, i = [], 0
        while i < len(block):
            j = block.find("{", i)
            if j < 0:
                break
            depth, k = 1, j + 1
            while depth:
                depth += (block[k] == "{") - (block[k] == "}"); k += 1
            sel, body = block[i:j], block[j:k]
            if sel.strip().startswith("@"):
                out.append(sel + "{" + rules(body[1:-1], cond) + "}")
            else:
                out.append(",".join(pre(s, cond) for s in split_top(sel)) + body)
            i = k
        return "".join(out)

    res, pos = [], 0
    for m in re.finditer(r"@media\s*\(\s*prefers-color-scheme\s*:\s*dark\s*\)\s*\{", css):
        if m.start() < pos:
            continue
        depth, k = 1, m.end()
        while depth:
            depth += (css[k] == "{") - (css[k] == "}"); k += 1
        inner = css[m.end():k - 1]
        res.append(css[pos:m.start()])
        res.append(m.group(0) + rules(inner, ":not([data-theme=light])") + "}" + rules(inner, "[data-theme=dark]"))
        pos = k
    res.append(css[pos:])
    return "".join(res) + "\n:root:where([data-theme=dark]){color-scheme:dark}:root:where([data-theme=light]){color-scheme:light}\n"


def write(path: Path, title, body, active, description=None, head="", image=None, article=None):
    full = f"{title} · {CFG['title']}" if title != CFG["title"] else title
    desc = e(description or CFG.get("description", ""))
    themed = active not in NO_THEME
    doc = f"""<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title><meta name="description" content="{desc}">{social_meta(path, title, desc, image, article)}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap">
{THEME_HEAD if themed else ""}<link rel="stylesheet" href="{BASE}assets/style.css">{head}</head><body>
<div class="bg-blobs" aria-hidden="true"><i></i><i></i><i></i></div>
<header><div class="wrap"><a class="brand" href="{BASE}">{e(CFG['title'])}</a>{THEME_BTN if themed else ""}
<div class="search"><input id="q" type="search" placeholder="Tìm bài…" autocomplete="off" aria-label="Tìm bài"><div id="results"></div></div>
<nav>{nav(active)}</nav></div></header>
<main><div class="wrap">{body}</div></main>
<footer><div class="wrap">© {dt.date.today().year} {e(CFG.get('author', ''))} · <a href="{BASE}tags/">Chủ đề</a> · <a href="{BASE}thuat-ngu/">Thuật ngữ</a> · <a href="{BASE}bao-cao-ngay/">Báo cáo ngày</a></div></footer>
<script src="{BASE}assets/search.js" defer></script><script src="{BASE}assets/fx.js" defer></script></body></html>"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(doc, encoding="utf-8")


def post_item(p, show_section=False):
    sec = f' · <span class="s">{e(p["section"]["name"])}</span>' if show_section else ""
    summ = f"<p>{e(p['summary'])}</p>" if p["summary"] else ""
    num = f'<span class="n">{e(p["order"])}</span>' if p["order"] is not None else ""
    return f'<li>{num}<a href="{p["url"]}">{e(p["title"])}</a><span class="d">{fmt(p["date"])}</span>{sec}{summ}</li>'


def thumb(p):
    imgs = re.findall(r'<img[^>]*src="([^"]+)"', p["body"])
    if not imgs:
        return ""
    src = imgs[1] if len(imgs) > 1 else imgs[0]
    if not src.startswith(("/", "http")):
        src = p["url"] + src.split("../")[-1]
    return src


def post_card(p, show_section=True):
    t = thumb(p)
    img = f'<span class="thumb"><img src="{t}" alt="" loading="lazy"></span>' if t else '<span class="thumb none">📘</span>'
    summ = p["summary"]
    summ = summ if len(summ) <= 140 else summ[:137].rsplit(" ", 1)[0] + "…"
    chip = f'<span class="chip">{e(p["section"]["name"])}</span>' if show_section else ""
    return (f'<a class="card reveal" href="{p["url"]}">{img}<span class="cb">{chip}'
            f'<b>{e(p["title"])}</b><span class="cs">{e(summ)}</span><span class="cd">{fmt(p["date"])}</span></span></a>')


def post_cards(ps, show_section=True, empty="Chưa có bài viết."):
    return f'<div class="cards">{"".join(post_card(p, show_section) for p in ps)}</div>' if ps else f'<p class="empty">{empty}</p>'


def _trip_places(t):
    if t.get("days"):
        out = []
        for d in t["days"]:
            for pl in (d.get("places") or []):
                q = dict(pl); q.setdefault("date", d.get("date", "")); out.append(q)
        return out
    return t.get("places") or []


def _photos(pl):
    ph = pl.get("photos") or ([pl["photo"]] if pl.get("photo") else [])
    return [str(x) for x in ph if x]


FOOD_EDIT = "https://github.com/anhkietcdt-ux/anhkietcdt-ux.github.io/edit/main/food.yaml"


def load_food():
    f = ROOT / "food.yaml"
    if not f.exists():
        return {}
    d = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
    return {k: [x for x in (v or []) if isinstance(x, dict) and x.get("name")] for k, v in d.items()}


def food_section(slug, items):
    edit = (f'<a class="food-edit edit-only" href="{FOOD_EDIT}" target="_blank" rel="noopener">✏️ Cập nhật quán</a>')
    if not items:
        return (f'<section class="food" id="am-thuc"><h2>Ẩm thực</h2><p class="food-sub">Quán đã ghé và món đã ăn trong chuyến đi.</p>'
                f'<p class="food-empty">Danh sách quán đang được cập nhật.</p>{edit}</section>')
    cards = []
    for x in items:
        q = f'{x["lat"]},{x["lon"]}' if x.get("lat") and x.get("lon") else f'{x["name"]} {x.get("area", "")}'.strip()
        maps = "https://www.google.com/maps/search/?api=1&query=" + quote(str(q))
        ph = f'<img src="{e(x["photo"])}" alt="{e(x["name"])}" loading="lazy">' if x.get("photo") else '<span class="food-ico" aria-hidden="true">🍜</span>'
        meta = " · ".join(e(str(v)) for v in (x.get("area"), x.get("price")) if v)
        cards.append(f'<li class="fcard">{ph}<div><h3>{e(x["name"])}</h3>'
                     + (f'<p class="fdish">{e(x["dish"])}</p>' if x.get("dish") else "")
                     + (f'<p class="fmeta">{meta}</p>' if meta else "")
                     + (f'<p class="fnote">{e(x["note"])}</p>' if x.get("note") else "")
                     + f'<a class="fmap" href="{e(maps)}" target="_blank" rel="noopener">Xem trên bản đồ</a></div></li>')
    return (f'<section class="food" id="am-thuc"><h2>Ẩm thực</h2><p class="food-sub">{len(items)} quán đã ghé trong chuyến đi.</p>'
            f'<ul class="flist">{"".join(cards)}</ul>{edit}</section>')


def travel_page():
    f = ROOT / "travel.yaml"
    if not f.exists():
        return None
    T = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
    trips = T.get("trips") or []
    data = []
    FOOD = load_food()
    for t in trips:
        places = [{"n": str(pl.get("name", "")), "lat": float(pl["lat"]), "lon": float(pl["lon"]),
                   "d": str(pl.get("date", "") or ""), "note": str(pl.get("note", "") or ""),
                   "img": (_photos(pl) or [""])[0]} for pl in _trip_places(t)]
        url = f'{BASE}du-lich/{t["slug"]}/' if t.get("slug") and t.get("days") else ""
        data.append({"name": str(t.get("name", "")), "color": str(t.get("color", "#e8731a")),
                     "emoji": str(t.get("emoji", "📍")), "date": str(t.get("date", "") or ""),
                     "note": str(t.get("note", "") or ""), "route": bool(t.get("route", True)), "places": places, "url": url,
                     "food": len(FOOD.get(t.get("slug"), []))})
    n_places = sum(len(t["places"]) for t in data)
    lst = "".join(
        f'<div class="tripw reveal"><button class="trip" data-i="{i}" style="--c:{e(t["color"])}"><span class="te">{e(t["emoji"])}</span>'
        f'<span><b>{e(t["name"])}</b><small>{(e(t["date"]) + " · ") if t["date"] else ""}{len(t["places"])} điểm</small></span></button>'
        + ((f'<span class="tripl"><a class="tripgo" style="--c:{e(t["color"])}" href="{t["url"]}">Xem nhật ký hành trình →</a>'
            f'<a class="tripfood" href="{t["url"]}#am-thuc">🍜 Ẩm thực' + (f' · {t["food"]} quán' if t["food"] else " · sắp cập nhật") + '</a></span>') if t["url"] else "") + "</div>"
        for i, t in enumerate(data)) or '<p class="empty">Chưa có chuyến đi nào — sắp cập nhật ✈️</p>'
    intro = markdown.markdown(T.get("intro", ""))
    body = (f'<section class="travel"><div class="th reveal"><h1>{e(T.get("title", "Hành trình"))} <span class="wave">🗺️</span></h1>'
            f'<div class="lead">{intro}</div>'
            f'<div class="stats"><span><b class="count" data-n="{len(data)}">0</b> chuyến đi</span>'
            f'<span><b class="count" data-n="{n_places}">0</b> địa điểm</span></div></div>'
            f'<div class="tgrid"><div id="map" class="reveal"></div><aside class="trips">{lst}'
            f'<button class="trip all" data-i="-1">🌏 <b>Xem tất cả</b></button></aside></div></section>'
            f'<script>window.TRAVEL={json.dumps(data, ensure_ascii=False)};</script>'
            f'<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js" defer></script>'
            f'<script src="{BASE}assets/travel.js" defer></script>')
    head = '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">'
    stories = [trip_story(t, FOOD.get(t["slug"], [])) for t in trips if t.get("slug") and t.get("days")]
    return body, head, stories


VN_NUM = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín", "mười", "mười một", "mười hai",
          "mười ba", "mười bốn", "mười lăm", "mười sáu", "mười bảy", "mười tám", "mười chín", "hai mươi"]
ZH_NUM = "〇一二三四五六七八九十"
TIME_LABEL = {"Sáng": "Buổi sáng", "Trưa": "Buổi trưa", "Chiều": "Buổi chiều", "Tối": "Buổi tối"}


def _vn(n):
    return VN_NUM[n] if 0 <= n < len(VN_NUM) else str(n)


def _airport(s):
    m = re.match(r"\s*(.*?)\s*\((\w+)\)", str(s))
    return (m.group(1), m.group(2)) if m else (str(s), "")


def _ribbon(rb, days):
    """Lộ trình vẽ tay: hai bản (ngang cho màn rộng, dọc cho điện thoại)."""
    if not rb:
        return ""
    H = [(70, 236), (330, 96), (560, 182), (770, 104), (970, 190), (1135, 246)]
    V = [(70, 40), (250, 150), (100, 300), (255, 430), (100, 560), (250, 680)]

    def one(P, w, h, cls, horiz):
        n = min(len(rb), len(P))
        pts = P[:n]
        g = [f'<svg class="rib {cls}" viewBox="0 0 {w} {h}" role="img" aria-label="Lộ trình: ' + ", ".join(e(r["vn"]) for r in rb) + '">']
        # bay đi, bay về: cung nét đứt vàng
        def arc(p1, p2, bend):
            mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
            return f"M{p1[0]} {p1[1]} Q{mx + bend[0]} {my + bend[1]} {p2[0]} {p2[1]}"
        f1 = arc(pts[0], pts[1], (-60, -70) if horiz else (60, -40))
        f2 = arc(pts[n - 2], pts[n - 1], (40, -80) if horiz else (60, 30))
        g.append(f'<path id="fl1{cls}" d="{f1}" class="rib-fly"/><path d="{f2}" class="rib-fly"/>')
        # dòng kênh giữa các thành phố
        canal = f"M{pts[1][0]} {pts[1][1]}"
        for i in range(2, n - 1):
            (x0, y0), (x1, y1) = pts[i - 1], pts[i]
            cx = (x0 + x1) / 2
            canal += (f" C{cx} {y0} {cx} {y1} {x1} {y1}" if horiz else f" C{x0} {(y0 + y1) / 2} {x1} {(y0 + y1) / 2} {x1} {y1}")
        g.append(f'<path d="{canal}" class="rib-water"/><path d="{canal}" class="rib-canal"/>')
        g.append(f'<text class="rib-plane"><textPath href="#fl1{cls}" startOffset="0%">✈<animate attributeName="startOffset" from="0%" to="100%" dur="5s" begin="indefinite" fill="freeze"/></textPath></text>')
        for i, (r, (x, y)) in enumerate(zip(rb, pts)):
            dcol = days[r["day"]].get("color", "#B8323C") if r.get("day") is not None and r["day"] < len(days) else "#B8955A"
            big = r.get("day") is not None
            href = f' href="#d{r["day"]}"' if big else ""
            g.append(f'<a class="rib-node{" big" if big else ""}"{href} style="--dc:{dcol}">'
                     f'<circle cx="{x}" cy="{y}" r="{11 if big else 6}"/>'
                     + (f'<text x="{x}" y="{y - 22}" class="rib-zh" lang="zh">{e(r.get("zh", ""))}</text>' if big and r.get("zh") else "")
                     + f'<text x="{x}" y="{y + (32 if big else 24)}" class="rib-vn">{e(r["vn"])}</text>'
                     f'<text x="{x}" y="{y + (50 if big else 42)}" class="rib-tag">{e(r.get("tag", ""))}</text></a>')
        g.append("</svg>")
        return "".join(g)
    return '<figure class="route">' + one(H, 1200, 300, "h", True) + one(V, 340, 740, "v", False) + "</figure>"


def trip_story(t, food=()):
    color = str(t.get("color", "#B8323C"))
    days = t["days"]
    flights = t.get("flights") or []
    places_n = sum(len(d.get("places") or []) for d in days)
    cities = t.get("cities") or []
    data = {"color": color, "days": [], "flights": flights}
    parts, k = [], 0

    def boarding(fl, i):
        c1, a1 = _airport(fl["from"]); c2, a2 = _airport(fl["to"])
        return (f'<div class="pass" data-fly="{i}"><div class="pass-main"><p class="pass-route">'
                f'<span>{e(a1)}</span><span class="pass-plane" aria-hidden="true">✈</span><span>{e(a2)}</span></p>'
                f'<p class="pass-cities">{e(c1)} đến {e(c2)}</p></div>'
                f'<dl class="pass-stub"><div><dt>Chuyến</dt><dd>{e(fl.get("code", ""))}</dd></div>'
                + (f'<div><dt>Ngày</dt><dd>{e(fl["date"])}</dd></div>' if fl.get("date") else "")
                + (f'<div><dt>Giờ</dt><dd>{e(fl["dep"])} – {e(fl.get("arr", ""))}</dd></div>' if fl.get("dep") else "") + '</dl></div>')

    def stop_html(pl, kk, dc, feature):
        ph = _photos(pl)
        zh = str(pl.get("zh", "") or "")
        if ph:
            media = (f'<button type="button" class="lb-open" data-photos="{e(json.dumps(ph))}" data-title="{e(pl["name"])}" aria-label="Xem ảnh lớn: {e(pl["name"])}">'
                     f'<img src="{e(ph[0])}" alt="{e(pl["name"])}" loading="lazy">'
                     + (f'<span class="more">{len(ph)} ảnh</span>' if len(ph) > 1 else "") + '</button>')
        else:
            txt = zh or pl["name"]
            media = f'<span class="scroll{" long" if len(txt) > 5 else ""}" lang="zh">{e(txt)}</span>'
        tm = TIME_LABEL.get(str(pl.get("time", "")), str(pl.get("time", "")))
        q = ""
        return (f'<div class="stop{" feature" if feature else ""}" data-k="{kk}"><figure class="sp{"" if ph else " noimg"}" style="--dc:{dc}">{media}</figure>'
                f'<div class="sb"><p class="tm"><span class="seal-n">{kk}</span>{e(tm)}</p><h3>{e(pl["name"])}'
                + (f' <span class="zh" lang="zh">{e(zh)}</span>' if zh else "") + f'</h3><p class="sn">{e(pl.get("note", ""))}</p>'
                f'<button class="where" type="button" data-k="{kk}">Xem vị trí</button></div></div>{q}')

    if flights:
        parts.append(f'<div class="band-in">{boarding(flights[0], 0)}</div>')
    for di, d in enumerate(days):
        dc = str(d.get("color", color))
        dd = {"color": dc, "places": [], "label": f"Ngày {di + 1}"}
        pls = d.get("places") or []
        items = []
        for j, pl in enumerate(pls):
            k += 1
            dd["places"].append({"n": str(pl["name"]), "lat": float(pl["lat"]), "lon": float(pl["lon"]), "k": k})
            items.append(stop_html(pl, k, dc, j == 0))
        data["days"].append(dd)
        zn = ZH_NUM[di + 1] if di + 1 < len(ZH_NUM) else str(di + 1)
        quotes = "".join(f'<blockquote class="pull">{e(pl["quote"])}</blockquote>' for pl in pls if pl.get("quote"))
        if items:
            body_d = items[0] + (f'<div class="collage">{"".join(items[1:])}</div>' if len(items) > 1 else "") + quotes
        else:
            body_d = (f'<div class="blank"><p>{e(d.get("note", ""))}</p><span class="blank-lines" aria-hidden="true"></span></div>')
        note = f'<p class="dnote">{e(d["note"])}</p>' if d.get("note") and items else ""
        parts.append(f'<section class="band" id="d{di}" style="--dc:{dc}"><div class="band-in">'
                     f'<div class="dh"><p class="dlabel">Ngày {_vn(di + 1)}{(", " + e(d["date"])) if d.get("date") else ""}</p><h2>{e(d.get("title", ""))}</h2></div>'
                     f'{note}{body_d}</div></section>')
    tail = []
    if len(flights) > 1:
        tail.append(boarding(flights[1], 1))
    if t.get("food"):
        tail.append(f'<section class="menu"><h2>Thực đơn của chuyến đi</h2><p class="menu-sub">{e(t.get("food_note", "Những bữa có trong chương trình tour"))}</p><ol>'
                    + "".join(f'<li><span>{e(x)}</span></li>' for x in t["food"]) + '</ol>'
                    + ('<div class="menu-ph">' + "".join(f'<img src="{e(u)}" alt="Món ăn trong chuyến đi" loading="lazy">' for u in t.get("food_photos", [])) + '</div>' if t.get("food_photos") else '')
                    + '</section>')
    tail.append(food_section(t["slug"], list(food)))
    chips = "".join(f'<button type="button" class="chip-d" data-day="{i}" style="--dc:{e(d.get("color", color))}">Ngày {i + 1}</button>'
                    for i, d in enumerate(days) if d.get("places"))
    tail.append(f'<section class="wholemap"><h2>Cả hành trình trên bản đồ</h2><div class="chips"><button type="button" class="chip-d on" data-day="-1">Tất cả</button>{chips}</div>'
                f'<div id="smap"></div></section>')
    parts.append(f'<div class="band-in">{"".join(tail)}</div>')
    zh_v = "".join(f'<span>{e(z)}</span>' for z in (t.get("zh") or []))
    seal = str(t.get("seal", "") or "")
    seal_html = (f'<div class="seal" lang="zh" aria-hidden="true">' + "".join(f"<i>{e(ch)}</i>" for ch in seal[:4]) + "</div>") if seal else ""
    facts = (f'{_vn(len(days)).capitalize()} ngày, {_vn(len(cities))} thành phố, {_vn(places_n)} điểm dừng'
             + (f', {_vn(len(flights))} chuyến bay.' if flights else "."))
    body = (f'<div class="jn">'
            f'<div class="jn-hero"><a class="jn-back" href="{BASE}du-lich/">Về bản đồ hành trình</a>'
            f'<div class="jn-cover"><div class="jn-title">' + (f'<p class="jn-date">{e(t.get("date_long") or t.get("date"))}</p>' if (t.get("date_long") or t.get("date")) else "") +
            f'<h1><span class="h-main">{e(t.get("headline", t["name"]))}</span><span class="h-sub">{e(t.get("subhead", ""))}</span></h1>'
            f'<p class="jn-lede">{e(t.get("tagline", ""))}</p><p class="jn-facts">{e(facts)}</p></div>'
            f'<div class="jn-vert" lang="zh" aria-hidden="true">{zh_v}{seal_html}</div></div></div>'
            + (f'<figure class="jn-coverphoto"><img src="{e(t["cover"]["photo"])}" alt="{e(t["cover"].get("caption", ""))}"><figcaption>{e(t["cover"].get("caption", ""))}</figcaption></figure>' if t.get("cover") else "")
            + f'{_ribbon(t.get("ribbon"), days)}'
            f'{"".join(parts)}'
            f'<dialog class="lightbox" aria-label="Ảnh"><button type="button" class="lb-x" aria-label="Đóng">✕</button><button type="button" class="lb-prev" aria-label="Ảnh trước">‹</button>'
            f'<figure><img alt=""><figcaption></figcaption></figure><button type="button" class="lb-next" aria-label="Ảnh sau">›</button></dialog>'
            f'<dialog class="mapdlg" aria-label="Vị trí trên bản đồ"><div class="dlg-top"><b class="dlg-t"></b><button type="button" class="dlg-x" aria-label="Đóng">✕</button></div><div id="dmap"></div></dialog>'
            f'</div>'
            f'<script>window.STORY={json.dumps(data, ensure_ascii=False)};</script>'
            f'<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js" defer></script>'
            f'<script src="{BASE}assets/travel-story.js" defer></script>')
    return t["slug"], str(t["name"]), body


STORY_HEAD = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Be+Vietnam+Pro:wght@300;400;600&display=swap">'
              '<style>body{background:#EEF2EF}.bg-blobs{display:none}@media(prefers-color-scheme:dark){body{background:#151A24}}</style>')


def post_list(ps, show_section=False, empty="Chưa có bài viết."):
    return f'<ul class="list">{"".join(post_item(p, show_section) for p in ps)}</ul>' if ps else f'<p class="empty">{empty}</p>'


def tag_links(tags):
    return "".join(f'<a class="tag" href="{BASE}tags/#{slugify(t)}">#{e(t)}</a>' for t in tags)


def toc_html(tokens):
    items = []
    for t in tokens:
        if t["level"] != 2:
            continue
        sub = "".join(f'<li><a href="#{c["id"]}">{c["name"]}</a></li>' for c in t.get("children", []) if c["level"] == 3)
        items.append(f'<li><a href="#{t["id"]}">{t["name"]}</a>' + (f"<ul>{sub}</ul>" if sub else "") + "</li>")
    return f'<nav class="toc"><b>Nội dung</b><ul>{"".join(items)}</ul></nav>' if items else ""


def mtoc_html(tokens):
    """Mục lục thu gọn đầu bài cho màn hình hẹp (cột mục lục bên phải bị ẩn dưới 1100px)."""
    h2 = [t for t in tokens if t["level"] == 2]
    if len(h2) < 3:
        return ""
    items = "".join(f'<li><a href="#{t["id"]}">{t["name"]}</a></li>' for t in h2)
    return (f'<details class="mtoc"><summary><span>Nội dung bài</span><small>{len(h2)} mục</small></summary>'
            f'<ul>{items}</ul></details>')



def err_jump(p, tokens):
    """Bài xu-ly-loi-*: hàng chip nhảy nhanh tới từng mục lỗi (nhóm tra nhanh 2.x, lỗi phân tích kỹ 3.x, phần còn lại)."""
    if not p["out"].parent.name.startswith("xu-ly-loi-"):
        return ""
    h2 = [t for t in tokens if t["level"] == 2]
    num = lambda t: re.match(r"\s*(\d+)\.", t["name"])
    grp = {n: t for t in h2 if (m := num(t)) and (n := m.group(1))}

    def chips(items, kind):
        out = []
        for c in items:
            m = re.match(r"\s*([\d.]+)\s+(.*)", c["name"])
            no, name = (m.group(1).rstrip("."), m.group(2)) if m else ("", c["name"])
            out.append(f'<a class="ejc {kind}" href="#{c["id"]}">' + (f"<b>{no}</b>" if no else "") + f"<span>{name}</span></a>")
        return "".join(out)

    rows = []
    for n, kind, label in (("2", "ej-q", "Tra nhanh"), ("3", "ej-d", "Lỗi phân tích kỹ")):
        t = grp.get(n)
        kids = [c for c in (t or {}).get("children", []) if c["level"] == 3]
        if kids:
            rows.append(f'<div class="ejr"><span class="ejl">{label}</span><div class="ejs">{chips(kids, kind)}</div></div>')
    rest = [grp[n] for n in ("4", "5", "6") if n in grp]
    if rest:
        rows.append(f'<div class="ejr"><span class="ejl">Tham chiếu</span><div class="ejs">{chips(rest, "ej-o")}</div></div>')
    if not rows:
        return ""
    return f'<nav class="ejump" aria-label="Nhảy nhanh tới mục lỗi">{"".join(rows)}</nav>'


def flow_strip(P):
    steps = P.get("flow") or []
    if not steps:
        return ""
    cards, prev = [], set()
    for i, s in enumerate(steps, 1):
        L = s.get("layers") or []
        new = [x for x in L if x not in prev]
        hl = s.get("hl") or (new[-1] if new else ("clean" if "flux" in prev - set(L) else None))
        prev = set(L)
        ins = "".join(f'<span class="in">＋ {e(x)}</span>' for x in (s.get("in") or []))
        chk = f'<span class="ck">🔍 {e(s["check"])}</span>' if s.get("check") else ""
        cards.append(f'<a class="fs reveal" href="#m-{e(s.get("mod", ""))}"><span class="fn">{i:02d}</span>'
                     f'<span class="fm">{e(s.get("mod", ""))}</span>{xsec(L, hl)}'
                     f'<b>{e(s["name"])}</b><small>{e(s.get("desc", ""))}</small>'
                     f'<span class="fi">{ins}{chk}</span></a>')
    return (f'<div class="flow"><h3>{e(P.get("flow_title", "Đường đi của sản phẩm"))}</h3>'
            f'{markdown.markdown(P.get("flow_intro", ""))}'
            f'<div class="ftrack">{"".join(cards)}</div></div>')


def process_map(published_urls):
    f = ROOT / "process.yaml"
    if not f.exists():
        return "", ""
    P = yaml.safe_load(f.read_text(encoding="utf-8"))
    head = (f'<section class="pmap"><h2>{e(P.get("title", "Bản đồ quy trình"))}</h2>'
            + markdown.markdown(P.get("intro", "")) + flow_strip(P) + "</section>")
    out = []
    for m in P["modules"]:
        cards = []
        for i, st in enumerate(m["stations"], 1):
            url = f'{BASE}{st["post"].strip("/")}/' if st.get("post") else None
            live = url in published_urls
            tag = f'<span class="grp">{e(st["group"])}</span>' if st.get("group") else ""
            badge = '<span class="badge on">Đọc bài →</span>' if live else '<span class="badge">Sắp có</span>'
            mat = f'<span class="mat">＋ {e(st["in"])}</span>' if st.get("in") else ""
            inner = (f'<span class="no">{i:02d}</span>{tag}<span class="ico"><svg viewBox="0 0 64 64">'
                     f'<use href="{BASE}assets/icons.svg#i-{e(st.get("icon", "conveyor"))}"/></svg></span>'
                     f'<span class="nm">{e(st["name"])}</span>{mat}{badge}')
            cards.append(f'<a class="st live" href="{url}">{inner}</a>' if live else f'<div class="st">{inner}</div>')
        ov = ""
        if m.get("post"):
            ou = f'{BASE}{m["post"].strip("/")}/'
            if ou in published_urls:
                ov = f' <a class="mov" href="{ou}">Tổng quan line →</a>'
        out.append(f'<div class="mod" id="m-{e(m["code"])}"><div class="mh"><span class="code">{e(m["code"])}</span>'
                   f'<b>{e(m["name"])}</b><span class="md">{e(m.get("desc", ""))}{ov}</span></div>'
                   f'<div class="grid">{"".join(cards)}</div></div>')
    return head, "".join(out)



# ---------- luồng đọc (paths.yaml) ----------
PATHS = (yaml.safe_load((ROOT / "paths.yaml").read_text(encoding="utf-8")) or {}) if (ROOT / "paths.yaml").exists() else {}
BR_COLORS = ["#e8731a", "#0b6e99", "#2f7d4f", "#8a5cc2", "#c2477a", "#3a8f9e"]


def _short(t, n=150):
    t = t or ""
    return t if len(t) <= n else t[:n - 3].rsplit(" ", 1)[0] + "…"


def build_branches(sec, ps):
    """Nhóm bài của một mục thành các nhánh theo thứ tự đọc."""
    by_slug = {p["slug"]: p for p in ps}
    used, out = set(), []
    if sec["dir"] == "back-end" and (ROOT / "process.yaml").exists():
        P = yaml.safe_load((ROOT / "process.yaml").read_text(encoding="utf-8"))
        for i, m in enumerate(P.get("modules", [])):
            items = []
            ms = (m.get("post") or "").strip("/").split("/")[-1]
            if ms in by_slug and ms not in used:
                used.add(ms)
                items.append({"post": by_slug[ms]})
            for st in m["stations"]:
                sl = (st.get("post") or "").strip("/").split("/")[-1]
                if sl in by_slug and sl not in used:
                    used.add(sl)
                    items.append({"post": by_slug[sl]})
            if items:
                out.append({"key": "nhanh-" + slugify(m["code"]), "name": m["name"], "code": m["code"],
                            "color": BR_COLORS[i % len(BR_COLORS)], "desc": m.get("desc", ""), "items": items})
    # Nhánh khai báo trong paths.yaml (với back-end: các nhánh bổ sung ngoài bản đồ line, vd Wafer, Test)
    conf = ((PATHS.get("sections") or {}).get(sec["dir"]) or {})
    for b in conf.get("branches") or []:
        items = []
        for it in b.get("posts") or []:
            it = dict(it) if isinstance(it, dict) else {"post": it}
            p = by_slug.get(it.get("post"))
            if p and p["slug"] not in used:
                used.add(p["slug"])
                items.append({**it, "post": p})
            elif it.get("soon"):
                items.append({**it, "post": None})
        if any(x["post"] for x in items):
            out.append({**b, "items": items})
    rest = [p for p in ps if p["slug"] not in used]
    if rest:
        out.append({"key": "khac", "name": "Kiến thức mở rộng" if sec["dir"] == "back-end" else "Bài khác",
                    "icon": "📎", "color": "#66727f", "desc": "Các bài chưa xếp vào nhánh nào ở trên.",
                    "items": [{"post": p} for p in rest]})
    return out


def line_strip(items):
    cells = []
    for it in items:
        ico = f'<svg viewBox="0 0 64 64" aria-hidden="true"><use href="{BASE}assets/icons.svg#i-{e(it.get("icon", "conveyor"))}"/></svg>'
        lab = e(it.get("label") or (it["post"]["title"] if it.get("post") else ""))
        if it.get("post"):
            cells.append(f'<a class="mc" href="{it["post"]["url"]}" title="{e(it["post"]["title"])}">{ico}<span>{lab}</span></a>')
        else:
            cells.append(f'<span class="mc soon" title="Sắp có">{ico}<span>{lab}</span><i>sắp có</i></span>')
    return f'<div class="mline"><div class="mtrack">{"<span class=ma></span>".join(cells)}</div></div>'


def _leaf(p, n):
    return (f'<li class="lf"><a class="leaf" href="{p["url"]}"><span class="ln">{n}</span>'
            f'<span class="lt"><b>{e(p["title"])}</b><small>{e(_short(p["summary"]))}</small></span>'
            f'<span class="lm">{p["mins"]} phút</span></a></li>')


def tree_html(sec, branches, root=None):
    if not branches:
        return '<p class="empty">Chưa có bài viết.</p>'
    root = root or ((PATHS.get("sections") or {}).get(sec["dir"]) or {}).get("root") or sec["name"]
    pills = "".join(
        f'<a class="ovn" href="#{e(b["key"])}" style="--c:{b["color"]}"><span{"" if b.get("icon") else " class=ovc"}>{e(b.get("icon") or b.get("code", ""))}</span>'
        f'<b>{e(b["name"])}</b><small>{sum(1 for x in b["items"] if x["post"])} bài</small></a>' for b in branches)
    ov = (f'<div class="ov reveal"><span class="ovr">{e(root)}</span><div class="ovb" style="--n:{len(branches)}">{pills}</div></div>'
          if len(branches) > 1 else "")
    blocks = []
    for b in branches:
        ps = [x["post"] for x in b["items"] if x["post"]]
        badge = f'<span class="bi">{e(b["icon"])}</span>' if b.get("icon") else f'<span class="bi code">{e(b.get("code", ""))}</span>'
        line = line_strip(b["items"]) if b.get("line") else ""
        blocks.append(f'<section class="lbr" id="{e(b["key"])}" style="--c:{b["color"]}"><div class="bh">{badge}'
                      f'<div><h2>{e(b["name"])}</h2><p>{e(b.get("desc", ""))}</p></div><span class="bn">{len(ps)} bài</span></div>'
                      f'{line}<ol class="leaves">{"".join(_leaf(p, i) for i, p in enumerate(ps, 1))}</ol></section>')
    return f'{ov}<div class="tree">{"".join(blocks)}</div>'


def path_nav(p, branches, sec):
    """Hộp luồng đọc đầu bài + nút đọc tiếp cuối bài."""
    seq = [(b, x["post"]) for b in branches for x in b["items"] if x["post"]]
    idx = next((i for i, (_, q) in enumerate(seq) if q is p), None)
    if idx is None:
        return "", ""
    b = seq[idx][0]
    inb = [q for bb, q in seq if bb is b]
    k = inb.index(p)
    dots = "".join(f'<a href="{q["url"]}" title="{e(q["title"])}"{" class=on aria-current=page" if q is p else ""}>{i}</a>'
                   for i, q in enumerate(inb, 1))
    top = (f'<div class="path" role="navigation" style="--c:{b["color"]}" aria-label="Luồng đọc"><span class="pl">Luồng đọc · '
           f'<a href="{BASE}{sec["dir"]}/#{e(b["key"])}">{e(b["name"])}</a></span>'
           f'<span class="pdots">{dots}</span><span class="pc">Bài {k + 1}/{len(inb)} · {p["mins"]} phút đọc</span></div>')
    prv = seq[idx - 1][1] if idx > 0 else None
    nxt = seq[idx + 1][1] if idx < len(seq) - 1 else None
    pv = f'<a class="pv" href="{prv["url"]}"><small>← Bài trước</small><b>{e(prv["title"])}</b></a>' if prv else "<span></span>"
    nx = f'<a class="nx" href="{nxt["url"]}"><small>Đọc tiếp →</small><b>{e(nxt["title"])}</b></a>' if nxt else "<span></span>"
    return top, f'<div class="pnext" style="--c:{b["color"]}">{pv}{nx}</div>'


def start_block(posts, branches_by_sec):
    opts = PATHS.get("start") or []
    if not opts:
        return ""
    by_url = {p["url"]: p for p in posts}
    tabs, panes = [], []
    for i, o in enumerate(opts):
        steps = []
        for st in o.get("steps") or []:
            if st.get("post"):
                q = by_url.get(f'{BASE}{st["post"].strip("/")}/')
                if not q:
                    continue
                url, lab, note = q["url"], q["title"], _short(q["summary"], 110)
            else:
                url, lab, note = st["url"], st.get("label", ""), st.get("note", "")
            steps.append(f'<li><a class="sstep" href="{e(url)}"><span class="ssn">{len(steps) + 1}</span>'
                         f'<span><b>{e(lab)}</b><small>{e(note)}</small></span></a></li>')
        line = ""
        if o.get("line"):
            sd, key = o["line"].split("/")
            br = next((b for b in branches_by_sec.get(sd, []) if b["key"] == key), None)
            if br:
                line = f'<p class="shint">Chọn máy đang lỗi:</p>{line_strip(br["items"])}<p class="shint">Hoặc đọc khung chung trước:</p>'
        tabs.append(f'<button type="button" class="sopt{" on" if i == 0 else ""}" data-sp="sp-{e(o["key"])}" role="tab" '
                    f'aria-selected="{"true" if i == 0 else "false"}"><span>{e(o.get("icon", ""))}</span>'
                    f'<b>{e(o["q"])}</b><small>{e(o.get("hint", ""))}</small></button>')
        panes.append(f'<div class="spane{" on" if i == 0 else ""}" id="sp-{e(o["key"])}" role="tabpanel">{line}<ol class="ssteps">{"".join(steps)}</ol></div>')
    return (f'<section class="start reveal"><div class="sq"><h2>Bắt đầu từ đâu?</h2><p>Chọn việc đang cần, đi theo luồng gợi ý.</p>'
            f'<div class="sopts" role="tablist">{"".join(tabs)}</div></div><div class="spanes">{"".join(panes)}</div></section>')


# ---------- trang Vòng đời ----------
def lifecycle_page():
    f = ROOT / "lifecycle.yaml"
    if not f.exists():
        return None
    D = yaml.safe_load(f.read_text(encoding="utf-8"))
    ST = D.get("status", {})
    badge = lambda k: f'<span class="vb" style="--c:{ST.get(k, {}).get("color", "#8a99a6")}">🇻🇳 {e(ST.get(k, {}).get("label", k))}</span>'
    srcs = lambda L: ("<p class=\"lsrc\">Nguồn: " + " · ".join(f'<a href="{e(x["u"])}" target="_blank" rel="noopener">{e(x["t"])}</a>' for x in L) + "</p>") if L else ""
    legend = "".join(f'<span class="vb" style="--c:{v["color"]}">{e(v["label"])}</span>' for v in ST.values())
    stats = "".join(f'<span><b>{e(x["n"])}</b>{e(x["t"])}</span>' for x in D.get("summary", []))
    bar = "".join(f'<a href="#s-{e(s["key"])}" style="--c:{ST.get(s["vn"], {}).get("color", "#8a99a6")}" title="{e(s["name"])}: {e(ST.get(s["vn"], {}).get("label", ""))}"><i></i><small>{i:02d}</small></a>'
                  for i, s in enumerate(D["stages"], 1))
    cards, details, last = [], [], None
    for i, s in enumerate(D["stages"], 1):
        ph = f'<span class="lph">{e(s["phase"])}</span>' if s["phase"] != last else '<span class="lph ghost"></span>'
        last = s["phase"]
        cards.append(f'<a class="ls reveal" href="#s-{e(s["key"])}">{ph}<span class="fn">{i:02d}</span>{life_art(s["art"])}'
                     f'<b>{e(s["name"])}</b>{badge(s["vn"])}</a>')
        do = "".join(f"<li>{e(x)}</li>" for x in s.get("do", []))
        ins = "".join(f'<span class="in">＋ {e(x)}</span>' for x in s.get("inputs", []))
        tls = "".join(f'<span class="tl">{e(x)}</span>' for x in s.get("tools", []))
        link = f'<p><a class="btn" href="{BASE}{e(s["link"]["u"])}">{e(s["link"]["t"])}</a></p>' if s.get("link") else ""
        details.append(
            f'<article class="lst reveal" id="s-{e(s["key"])}"><div class="la">{life_art(s["art"], True)}{badge(s["vn"])}</div>'
            f'<div class="lb"><span class="lph">{i:02d} · {e(s["phase"])}</span><h2>{e(s["name"])}</h2>'
            f'<h4>Làm gì</h4><ul>{do}</ul>'
            f'<div class="lchips"><div><h4>Đầu vào</h4>{ins}</div><div><h4>Thiết bị / công cụ</h4>{tls}</div></div>'
            f'<div class="lvn" style="--c:{ST.get(s["vn"], {}).get("color", "#8a99a6")}"><h4>Việt Nam đang ở đâu</h4><p>{e(s["vn_text"])}</p>{srcs(s.get("src", []))}</div>'
            f'{link}</div></article>')
    gsrc = D.get("goal_src")
    goal = (f'<p class="lgoal">🎯 {e(D.get("goal", ""))} <a href="{e(gsrc["u"])}" target="_blank" rel="noopener">({e(gsrc["t"])})</a></p>') if D.get("goal") else ""
    ssrc = D.get("summary_src")
    body = (f'<section class="life"><div class="ph reveal"><h1>{e(D["title"])} <span class="wave">🔁</span></h1>'
            f'<p class="lead">{e(D.get("intro", ""))}</p></div>'
            f'<div class="stats lstats">{stats}</div>'
            + (f'<p class="lsrc">Số liệu: <a href="{e(ssrc["u"])}" target="_blank" rel="noopener">{e(ssrc["t"])}</a></p>' if ssrc else "")
            + f'{goal}<h3 class="lh">Chuỗi giá trị: Việt Nam đã có gì</h3><div class="vbar">{bar}</div><div class="legend">{legend}</div>'
            f'<h3 class="lh">Hành trình của con chip</h3><div class="ftrack ltrack">{"".join(cards)}</div>'
            f'{"".join(details)}'
            f'<p class="note">Hình là minh họa tự vẽ, không theo tỉ lệ. Trang không ghi tên doanh nghiệp; xem chi tiết trong các nguồn đi kèm.</p></section>')
    return body


# ---------- dựng ----------

def report_page():
    """Trang /bao-cao-ngay/: điền báo cáo công việc hằng ngày, xuất PDF ngay trên trình duyệt (không gửi dữ liệu đi đâu)."""
    body = """<section class="br">
<h1>Báo cáo công việc hằng ngày</h1>
<p class="br-lead">Điền công việc trong ngày rồi bấm <b>Tải PDF</b>. Dữ liệu chỉ lưu trên trình duyệt của máy này, không gửi lên đâu cả.</p>
<form id="br-form" onsubmit="return false" autocomplete="on">
<div class="br-head">
<label>Nhân viên<input id="br-name" name="name" autocomplete="name" placeholder="Họ và tên"></label>
<label>Ngày<input id="br-date" name="date" type="date"></label>
</div>
<div class="br-cols" aria-hidden="true"><span>Khung giờ</span><span>Trạng thái</span></div>
<div id="br-rows"></div>
<button type="button" id="br-add" class="br-ghost">+ Thêm dòng</button>
<div class="br-actions">
<button type="button" id="br-pdf" class="br-main">Tải PDF</button>
<button type="button" id="br-share" class="br-main br-alt" hidden>Gửi PDF (Zalo, mail…)</button>
<button type="button" id="br-new" class="br-ghost">Báo cáo mới</button>
</div>
<p id="br-msg" class="br-msg" role="status" aria-live="polite"></p>
<div id="br-history" class="br-history" hidden><label>Mở lại báo cáo đã xuất<select id="br-hist-sel"></select></label></div>
</form>
</section>"""
    head = (f'<meta name="robots" content="noindex"><meta name="theme-color" content="#0b6e99">'
            f'<script src="{BASE}assets/bao-cao/jspdf.umd.min.js" defer></script>'
            f'<script src="{BASE}assets/bao-cao/jspdf.plugin.autotable.min.js" defer></script>'
            f'<script src="{BASE}assets/bao-cao/bao-cao.js" defer></script>')
    return body, head

# ---------- tủ sách ----------
BOOK_STATUS = [("dang-doc", "Đang đọc"), ("doc-xong", "Đã đọc"), ("muon-doc", "Muốn đọc")]
BOOK_COLORS = ["#2E5E8C", "#8B4A2B", "#2F7D4F", "#7A5C2E", "#5B4A8B", "#9E3B2F", "#1F6F78", "#4F6D7A"]


def load_books():
    f = ROOT / "books.yaml"
    if not f.exists():
        return None
    books = (yaml.safe_load(f.read_text(encoding="utf-8")) or {}).get("books") or []
    seen = set()
    for i, b in enumerate(books):
        slug = b.get("slug") or slugify(b.get("title", f"sach-{i}"))
        while slug in seen:
            slug += "-2"
        seen.add(slug)
        b["slug"] = slug
        b["status"] = b.get("status") if b.get("status") in dict(BOOK_STATUS) else "muon-doc"
        b["color"] = b.get("color") or BOOK_COLORS[sum(map(ord, slug)) % len(BOOK_COLORS)]
        b["category"] = str(b.get("category") or "Khác")
        b["review_html"] = markdown.markdown(str(b["review"]), extensions=MD_EXT) if b.get("review") else ""
    return books


def _stars(n):
    try:
        n = max(0, min(5, int(n)))
    except (TypeError, ValueError):
        return ""
    return f'<span class="stars" aria-label="{n} trên 5 sao">' + "★" * n + '<i>' + "★" * (5 - n) + "</i></span>"


def _cover(b, big=False):
    return (f'<div class="bcover{" big" if big else ""}" style="--bc:{e(b["color"])}"><span class="bc-cat">{e(b["category"])}</span>'
            f'<b>{e(b["title"])}</b><span class="bc-au">{e(b.get("author", ""))}</span></div>')


def books_page():
    books = load_books()
    if books is None:
        return None
    cnt = {k: sum(b["status"] == k for b in books) for k, _ in BOOK_STATUS}
    cats = sorted({b["category"] for b in books}, key=fold)
    chips = "".join(f'<button type="button" class="bchip" data-cat="{e(c)}">{e(c)}</button>' for c in cats)

    def card(b):
        link = b["review_html"] != ""
        inner = (_cover(b) + f'<div class="bmeta"><b>{e(b["title"])}</b><span>{e(b.get("author", ""))}</span>'
                 + (_stars(b.get("rating")) if b["status"] == "doc-xong" and b.get("rating") else "")
                 + (f'<small>Đọc xong {e(b["finished"])}</small>' if b.get("finished") else "")
                 + (f'<p>{e(b["note"])}</p>' if b.get("note") else "")
                 + ('<span class="bmore">Xem giới thiệu →</span>' if link else "") + '</div>')
        tag = f'a href="{BASE}tu-sach/{b["slug"]}/"' if link else "div"
        return f'<{tag} class="book" data-cat="{e(b["category"])}">{inner}</{tag.split()[0]}>'

    shelves = ""
    for k, name in BOOK_STATUS:
        bs = [b for b in books if b["status"] == k]
        if not bs:
            continue
        shelves += f'<section class="shelf" id="{k}"><h2>{name} <small>{len(bs)}</small></h2><div class="srow">{"".join(card(b) for b in bs)}</div></section>'
    stats = (f'<p class="bstats"><b>{cnt["doc-xong"]}</b> cuốn đã đọc · <b>{cnt["dang-doc"]}</b> đang đọc · <b>{cnt["muon-doc"]}</b> muốn đọc</p>'
             if books else "")
    empty = "" if books else '<div class="bempty"><div class="srow ghost"><i></i><i></i><i></i><i></i><i></i></div><p>Kệ sách đang được sắp xếp. Những cuốn đầu tiên sẽ sớm lên kệ.</p></div>'
    filt = (f'<div class="bfilter"><button type="button" class="bchip on" data-cat="">Tất cả</button>{chips}</div>' if len(cats) > 1 else "")
    js = """<script>document.querySelectorAll('.bchip').forEach(function(c){c.onclick=function(){var v=c.dataset.cat;
document.querySelectorAll('.bchip').forEach(function(x){x.classList.toggle('on',x===c)});
document.querySelectorAll('.book').forEach(function(b){b.hidden=!!v&&b.dataset.cat!==v});
document.querySelectorAll('.shelf').forEach(function(s){s.hidden=!s.querySelector('.book:not([hidden])')})}})</script>"""
    body = (f'<div class="ph reveal"><h1>Tủ sách</h1><p class="lead">Những cuốn sách mình đã đọc, đang đọc và muốn đọc — kèm vài dòng cảm nhận.</p>{stats}</div>'
            f'{filt}{shelves}{empty}{js}')
    pages = []
    for b in books:
        if not b["review_html"]:
            continue
        st = dict(BOOK_STATUS)[b["status"]]
        meta = "".join(f'<li><span>{k}</span>{v}</li>' for k, v in [
            ("Tác giả", e(b.get("author", ""))), ("Thể loại", e(b["category"])), ("Trạng thái", st),
            ("Đọc xong", e(b.get("finished", ""))), ("Đánh giá", _stars(b.get("rating")) if b.get("rating") else "")] if v)
        pb = (f'<p><a href="{BASE}tu-sach/">← Tủ sách</a></p><div class="bdetail">{_cover(b, True)}<div><h1>{e(b["title"])}</h1>'
              f'<ul class="binfo">{meta}</ul>{tag_links([str(t) for t in b.get("tags") or []])}'
              + (f'<p class="lead">{e(b["note"])}</p>' if b.get("note") else "") + f'<article>{b["review_html"]}</article></div></div>')
        pages.append((b["slug"], b["title"], pb, b.get("note")))
    return body, pages, len(books)

CP_BODY = """<section class="cp"><div class="cp-wrap">
<aside class="cp-side"><div class="brand-cp"><h1>Lối Vào Chánh Pháp</h1><p>Từ giáo lý căn bản tới ứng dụng trong đời sống hằng ngày — học, suy ngẫm, tự kiểm tra.</p></div>
<svg class="wheel" viewBox="0 0 200 200" role="img" aria-label="Bánh xe Pháp — tiến độ học"><g id="spokes"></g><circle class="rim" cx="100" cy="100" r="78"/><g id="knobs"></g><circle class="hub" cx="100" cy="100" r="18"/></svg>
<p class="wheel-cap">Mỗi bài hoàn thành thắp một nan hoa · <b id="doneCount">0</b>/<span id="totalCount">18</span></p>
<div class="lessons" id="cpNav" role="navigation" aria-label="Danh sách bài học"></div></aside>
<div class="cp-main" id="cpMain"></div></div></section>"""
CP_HEAD = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,500;0,700;1,500&display=swap">'
           '<link rel="stylesheet" href="{b}assets/chanh-phap.css"><script src="{b}assets/chanh-phap.js" defer></script>')


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ASSETS, OUT / "assets")
    css = OUT / "assets" / "style.css"
    css.write_text(theme_css(css.read_text(encoding="utf-8")), encoding="utf-8")
    ico = OUT / "assets" / "icons.svg"  # <use> từ file ngoài không nhận class CSS → đổi sang thuộc tính
    if ico.exists():
        ico.write_text(ico.read_text(encoding="utf-8")
                       .replace('class="s"', 'fill="none" stroke="#e8731a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"')
                       .replace('class="f"', 'fill="#fde6d3"').replace('class="o"', 'fill="#e8731a"'), encoding="utf-8")
    for f in CONTENT.rglob("*"):  # ảnh / tệp đính kèm
        if f.is_file() and f.suffix.lower() != ".md" and not f.name.startswith("."):
            dst = OUT / f.relative_to(CONTENT)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dst)

    global OG_DEFAULT
    OG_DEFAULT = card(OUT / "og.jpg", CFG.get("description", CFG["title"]), "Back-end bán dẫn · Cơ điện tử · Hành trình")

    posts = load_posts()
    by_sec = {s["dir"]: sorted([p for p in posts if p["section"] is s], key=sort_key) for s in CFG["sections"]}

    published = {p["url"] for p in posts}
    pmap_sec = (yaml.safe_load((ROOT / "process.yaml").read_text(encoding="utf-8")) or {}).get("section", "back-end") \
        if (ROOT / "process.yaml").exists() else None
    pmap_head, pmap_mods = process_map(published)
    branches_by_sec = {sec["dir"]: build_branches(sec, by_sec[sec["dir"]]) for sec in CFG["sections"]}

    for sec in CFG["sections"]:
        ps = by_sec[sec["dir"]]
        brs = branches_by_sec[sec["dir"]]
        for i, p in enumerate(ps):
            top, bottom = path_nav(p, brs, sec)
            if not bottom:
                prev_ = f'<a href="{ps[i-1]["url"]}">← {e(ps[i-1]["title"])}</a>' if i > 0 else "<span></span>"
                next_ = f'<a href="{ps[i+1]["url"]}">{e(ps[i+1]["title"])} →</a>' if i < len(ps) - 1 else "<span></span>"
                bottom = f'<div class="pager">{prev_}{next_}</div>'
            meta = f'<a href="{BASE}{sec["dir"]}/">{e(sec["name"])}</a>' + (f' · {fmt(p["date"])}' if p["date"] else "")
            body = (f'<div class="post"><div><article><h1>{e(p["title"])}</h1><div class="meta">{meta}<br>{tag_links(p["tags"])}</div>'
                    f'{top}{mtoc_html(p["toc"])}{err_jump(p, p["toc"])}{p["body"]}</article>{bottom}</div>{toc_html(p["toc"])}</div>')
            write(p["out"], p["title"], body, sec["dir"], p["summary"] or None,
                  image=card(p["out"].parent / "og.jpg", p["title"], sec["name"]), article=(p["date"], sec["name"], p["tags"]))
        if sec["dir"] == pmap_sec and pmap_head:
            mid = (f'{pmap_head}<h2 class="hd">Luồng đọc theo line</h2>{tree_html(sec, brs, "Line back-end")}'
                   f'<details class="pdet" id="ban-do"><summary>Bản đồ chi tiết từng trạm trong line</summary>{pmap_mods}</details>')
        else:
            mid = tree_html(sec, brs)
        write(OUT / sec["dir"] / "index.html", sec["name"],
              f'<div class="ph reveal"><h1>{e(sec["name"])}</h1><p class="lead">{e(sec.get("desc", ""))}</p></div>{mid}', sec["dir"], sec.get("desc"),
              image=card(OUT / sec["dir"] / "og.jpg", sec.get("desc") or sec["name"], sec["name"]))

    for f in CONTENT.glob("*.md"):  # trang lẻ, vd gioi-thieu.md
        if f.name.startswith("_"):
            continue
        meta, body = read_md(f)
        title = meta.get("title") or f.stem
        active = "cv" if f.stem.startswith("cv") else f.stem
        write(OUT / f.stem / "index.html", title, f"<article class=\"page {e(meta.get('class', ''))}\"><h1>{e(title)}</h1>{fix_relative(body)}</article>", active,
              meta.get("summary") or meta.get("description"))

    tags = {}
    for p in posts:
        for t in p["tags"]:
            tags.setdefault(t, []).append(p)
    tag_items = sorted(tags.items(), key=lambda kv: fold(kv[0]))
    cloud = "".join(f'<a class="tag" href="#{slugify(t)}">#{e(t)} ({len(ps)})</a>' for t, ps in tag_items)
    sections = "".join(f'<h2 id="{slugify(t)}">#{e(t)}</h2>{post_list(ps, True)}' for t, ps in tag_items)
    write(OUT / "tags" / "index.html", "Chủ đề", f"<h1>Chủ đề</h1><p>{cloud or 'Chưa có tag.'}</p>{sections}", "tags",
          f"Tra cứu {len(posts)} bài theo {len(tag_items)} chủ đề: máy và công đoạn back-end, vật tư, chất lượng, kỹ năng hiện trường.")

    intro = read_md(CONTENT / "_index.md")[1] if (CONTENT / "_index.md").exists() else ""
    H = CFG.get("hero", {}) or {}
    roles = json.dumps(H.get("roles", []), ensure_ascii=False)
    btns = "".join(f'<a class="hbtn{" alt" if i else ""}" href="{e(b["url"])}">{e(b["text"])}</a>' for i, b in enumerate(H.get("buttons", [])))
    hero = (f'<section class="hero reveal"><div class="avatar">{e(H.get("avatar", "👋"))}</div>'
            f'<div><p class="hi">{e(H.get("hello", "Xin chào!"))}</p><h1>{e(H.get("name", CFG["author"]))}</h1>'
            f'<p class="roles">⚙️ <span id="role" data-roles=\'{e(roles)}\'></span><span class="caret">|</span></p>'
            f'<div class="intro">{intro}</div><div class="hbtns">{btns}</div></div></section>')
    latest = sorted(posts, key=lambda p: -(p["date"] or dt.date.min).toordinal())[:6]
    blocks = "".join(
        f'<a class="sec reveal" href="{BASE}{s["dir"]}/"><span class="si">{e(s.get("icon", "📂"))}</span>'
        f'<b>{e(s["name"])}</b><span>{e(s.get("desc", ""))}</span><small>{len(by_sec[s["dir"]])} bài</small></a>'
        for s in CFG["sections"])
    travel_card = (f'<a class="sec reveal travel-card" href="{BASE}du-lich/"><span class="si">🗺️</span><b>Hành trình khám phá</b>'
                   f'<span>Những chuyến đi, nơi đã qua và món đã ăn.</span><small>xem bản đồ →</small></a>') if (ROOT / "travel.yaml").exists() else ""
    life_card = (f'<a class="sec reveal life-card" href="{BASE}vong-doi/"><span class="si">🔁</span><b>Vòng đời một con chip</b>'
                 f'<span>Từ ý tưởng, thiết kế, chế tạo, đóng gói tới điện thoại và tái chế — Việt Nam đã có gì.</span><small>xem hành trình →</small></a>') if (ROOT / "lifecycle.yaml").exists() else ""
    book_card = (f'<a class="sec reveal book-card" href="{BASE}tu-sach/"><span class="si">📚</span><b>Tủ sách</b>'
                 f'<span>Sách đã đọc, đang đọc và muốn đọc, kèm cảm nhận.</span><small>mở tủ sách →</small></a>') if (ROOT / "books.yaml").exists() else ""
    cp_card = (f'<a class="sec reveal" href="{BASE}chanh-phap/"><span class="si">☸️</span><b>Lối Vào Chánh Pháp</b>'
               f'<span>Phật pháp căn bản và ứng dụng trong đời sống: 18 bài học, suy ngẫm, tự kiểm tra.</span><small>bắt đầu học →</small></a>') if (ASSETS / "chanh-phap.js").exists() else ""
    newest_html = post_cards(latest).replace('<div class="cards">', '<div class="cards newest">', 1)
    home = (f'{hero}{start_block(posts, branches_by_sec)}<h2 class="hd reveal">Khám phá</h2><div class="secs">{life_card}{blocks}{travel_card}{book_card}{cp_card}</div>'
            f'<h2 class="hd reveal">Bài mới nhất ✨</h2>{newest_html}')
    write(OUT / "index.html", CFG["title"], home, "home")
    rb, rh = report_page()
    write(OUT / "bao-cao-ngay" / "index.html", "Báo cáo ngày", rb, "bao-cao-ngay", "Điền báo cáo công việc hằng ngày và xuất PDF.", rh)
    lp = lifecycle_page()
    if lp:
        ld = "Vòng đời một con chip từ thiết kế, chế tạo, đóng gói tới người dùng và tái chế, và Việt Nam đang ở đâu trong chuỗi."
        write(OUT / "vong-doi" / "index.html", "Vòng đời một con chip", lp, "vong-doi", ld,
              image=card(OUT / "vong-doi" / "og.jpg", ld, "Vòng đời chip"))
    tp = travel_page()
    if tp:
        ti = card(OUT / "du-lich" / "og.jpg", "Những chuyến đi, nơi đã qua và món đã ăn.", "Hành trình khám phá")
        write(OUT / "du-lich" / "index.html", "Hành trình khám phá", tp[0], "du-lich", "Những chuyến đi, nơi đã qua và món đã ăn.", head=tp[1], image=ti)
        for slug, name, body in tp[2]:
            write(OUT / "du-lich" / slug / "index.html", name, body, "du-lich", f"Nhật ký hành trình {name}.", head=tp[1] + STORY_HEAD,
                  image=card(OUT / "du-lich" / slug / "og.jpg", name, "Hành trình khám phá"))
    bp = books_page()
    if bp:
        bi = card(OUT / "tu-sach" / "og.jpg", "Sách đã đọc, đang đọc và muốn đọc, kèm cảm nhận.", "Tủ sách")
        write(OUT / "tu-sach" / "index.html", "Tủ sách", bp[0], "tu-sach", "Tủ sách của Chris: sách đã đọc, đang đọc và muốn đọc.", image=bi)
        for slug, name, body, note in bp[1]:
            write(OUT / "tu-sach" / slug / "index.html", name, body, "tu-sach", note or f"Cảm nhận về cuốn {name}.",
                  image=card(OUT / "tu-sach" / slug / "og.jpg", name, "Tủ sách"))
    if (ASSETS / "chanh-phap.js").exists():
        write(OUT / "chanh-phap" / "index.html", "Lối Vào Chánh Pháp", CP_BODY, "chanh-phap",
              "Phật pháp căn bản và ứng dụng trong đời sống: 18 bài học, suy ngẫm, tự kiểm tra và thẻ thuật ngữ Việt – Pali.",
              head=CP_HEAD.format(b=BASE), image=card(OUT / "chanh-phap" / "og.jpg", "Phật pháp căn bản và ứng dụng trong đời sống", "Lối Vào Chánh Pháp"))
    nf_links = "".join(f'<a href="{u}">{e(n)}</a>' for u, n in
                       [(f"{BASE}{s['dir']}/", s["name"]) for s in CFG["sections"]]
                       + [(f"{BASE}vong-doi/", "Vòng đời chip"), (f"{BASE}tu-sach/", "Tủ sách"),
                          (f"{BASE}tags/", "Chủ đề"), (f"{BASE}thuat-ngu/", "Thuật ngữ")])
    write(OUT / "404.html", "Không tìm thấy",
          '<div class="nf"><p class="nf-code" aria-hidden="true">404</p><h1>Không tìm thấy trang</h1>'
          '<p class="lead">Địa chỉ này không có trên site, hoặc bài đã đổi đường dẫn. '
          'Thử tìm theo tên máy, công đoạn hay thuật ngữ, hoặc vào thẳng một mục bên dưới.</p>'
          '<p><button class="nf-q" type="button" onclick="var q=document.getElementById(\'q\');if(q){q.focus();q.scrollIntoView({block:\'center\'})}">Tìm bài</button> '
          f'<a class="nf-home" href="{BASE}">Về trang chủ</a></p>'
          f'<div class="nf-l" role="navigation" aria-label="Các mục của site">{nf_links}</div></div>', "")

    index = [{"t": p["title"], "u": p["url"], "s": p["section"]["name"], "g": p["tags"],
              "x": fold(" ".join([p["title"], p["summary"], " ".join(p["tags"]), plain(p["body"])]))} for p in posts]
    (OUT / "search-index.json").write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")

    site_url = CFG.get("url", "").rstrip("/")
    urls = [BASE] + [f"{BASE}{s['dir']}/" for s in CFG["sections"]] + [p["url"] for p in posts]
    urls += [f"{BASE}{x}/" for x in ("vong-doi", "du-lich", "tu-sach", "chanh-phap", "thuat-ngu", "tags", "cv", "cv-en") if (OUT / x / "index.html").exists()]
    urls += [f"{BASE}tu-sach/{d.name}/" for d in sorted((OUT / "tu-sach").glob("*")) if (d / "index.html").exists()] if (OUT / "tu-sach").exists() else []
    urls += [f"{BASE}du-lich/{d.name}/" for d in sorted((OUT / "du-lich").glob("*")) if (d / "index.html").exists()] if (OUT / "du-lich").exists() else []
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{site_url}{u}</loc></url>" for u in urls) + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {site_url}/sitemap.xml\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    print(f"Xong: {len(posts)} bài, {len(tags)} tag → {OUT}")


if __name__ == "__main__":
    build()
    if "--serve" in sys.argv:
        import functools, http.server
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
        print("Mở http://localhost:8000  (Ctrl+C để dừng)")
        http.server.ThreadingHTTPServer(("127.0.0.1", 8000), handler).serve_forever()
