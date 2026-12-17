#!/usr/bin/env python3
"""Dựng website từ content/ ra site/.

  python build.py            # dựng
  python build.py --serve    # dựng rồi mở http://localhost:8000
"""
import datetime as dt, html, json, re, shutil, sys, unicodedata
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).parent
CONTENT, OUT, ASSETS = ROOT / "content", ROOT / "site", ROOT / "assets"
CFG = yaml.safe_load((ROOT / "site.yaml").read_text(encoding="utf-8"))
BASE = "/"
MD_EXT = ["extra", "toc", "sane_lists", "admonition"]


# ---------- đọc nội dung ----------
def read_md(path: Path, with_toc=False):
    text = path.read_text(encoding="utf-8")
    meta = {}
    if text.startswith("---"):
        _, fm, text = text.split("---", 2)
        meta = yaml.safe_load(fm) or {}
    md = markdown.Markdown(extensions=MD_EXT)
    body = md.convert(text)
    body = body.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")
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
            })
    return posts


# ---------- giao diện ----------
def e(s):
    return html.escape(str(s))


def fmt(d):
    return d.strftime("%d/%m/%Y") if d else ""


def nav(active):
    items = [(BASE, "Trang chủ", "home")]
    items += [(f"{BASE}{s['dir']}/", s["name"], s["dir"]) for s in CFG["sections"]]
    if (CONTENT / "gioi-thieu.md").exists():
        items.append((f"{BASE}gioi-thieu/", "Giới thiệu", "gioi-thieu"))
    if (ROOT / "travel.yaml").exists():
        items.append((f"{BASE}du-lich/", "Du lịch", "du-lich"))
    if (CONTENT / "cv.md").exists():
        items.append((f"{BASE}cv/", "CV", "cv"))
    items.append((f"{BASE}tags/", "Tag", "tags"))
    return "".join(f'<a href="{u}"{" class=on" if k == active else ""}>{e(n)}</a>' for u, n, k in items)


def write(path: Path, title, body, active, description=None, head=""):
    full = f"{title} · {CFG['title']}" if title != CFG["title"] else title
    desc = e(description or CFG.get("description", ""))
    doc = f"""<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title><meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="{BASE}assets/style.css">{head}</head><body>
<div class="bg-blobs" aria-hidden="true"><i></i><i></i><i></i></div>
<header><div class="wrap"><a class="brand" href="{BASE}">{e(CFG['title'])}</a>
<div class="search"><input id="q" type="search" placeholder="Tìm bài…" autocomplete="off" aria-label="Tìm bài"><div id="results"></div></div>
<nav>{nav(active)}</nav></div></header>
<main><div class="wrap">{body}</div></main>
<footer><div class="wrap">© {dt.date.today().year} {e(CFG.get('author', ''))}</div></footer>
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


def travel_page():
    f = ROOT / "travel.yaml"
    if not f.exists():
        return None
    T = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
    trips = T.get("trips") or []
    data = []
    for t in trips:
        places = [{"n": str(pl.get("name", "")), "lat": float(pl["lat"]), "lon": float(pl["lon"]),
                   "d": str(pl.get("date", "") or ""), "note": str(pl.get("note", "") or ""),
                   "img": str(pl.get("photo", "") or "")} for pl in (t.get("places") or [])]
        data.append({"name": str(t.get("name", "")), "color": str(t.get("color", "#e8731a")),
                     "emoji": str(t.get("emoji", "📍")), "date": str(t.get("date", "") or ""),
                     "note": str(t.get("note", "") or ""), "route": bool(t.get("route", True)), "places": places})
    n_places = sum(len(t["places"]) for t in data)
    lst = "".join(
        f'<button class="trip reveal" data-i="{i}" style="--c:{e(t["color"])}"><span class="te">{e(t["emoji"])}</span>'
        f'<span><b>{e(t["name"])}</b><small>{e(t["date"])} · {len(t["places"])} điểm</small></span></button>'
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
    return body, head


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


def xsec(layers):
    """Mặt cắt minh họa một unit, viewBox 200x112."""
    L = set(layers); g = []
    px = (64, 84, 116, 136)
    x0, w0 = (20, 160) if "done" in L else (6, 188)  # còn dạng strip → vẽ tràn sang unit bên cạnh
    if "tape" in L:
        g.append('<rect x="4" y="96" width="192" height="6" rx="2" fill="#9cc6e4"/><rect x="2" y="90" width="8" height="16" rx="2" fill="#66727f"/><rect x="190" y="90" width="8" height="16" rx="2" fill="#66727f"/>')
    g.append(f'<rect x="{x0}" y="62" width="{w0}" height="16" rx="2" fill="#3f7f5a"/>'
             f'<path d="M{x0+4} 70h{w0-8}M{x0+4} 74h{w0-8}" stroke="#5f9c77" stroke-width="1"/>')
    g += [f'<rect x="{x-7}" y="58" width="14" height="4" fill="#d9822b"/>' for x in px]
    if "balls" in L:
        g += [f'<rect x="{x-6}" y="78" width="12" height="3" fill="#d9822b"/><circle cx="{x}" cy="87" r="7" fill="#b9c2cb" stroke="#8a99a6"/>' for x in ((36, 68, 100, 132, 164) if "done" in L else (4, 36, 68, 100, 132, 164, 196))]
    if "mold" in L:
        g.append(f'<rect x="{x0}" y="18" width="{w0}" height="44" rx="2" fill="#2d333b"/>')
    if "paste" in L:
        g += [f'<rect x="{x-6}" y="51" width="12" height="7" rx="2" fill="#9aa7b2"/>' for x in px]
    if "die" in L:
        dy = 32 if "joint" in L else 28
        if "joint" in L:
            g += [f'<ellipse cx="{x}" cy="52" rx="6" ry="6.5" fill="#c3cbd3" stroke="#8a99a6" stroke-width=".8"/>' for x in px]
        else:
            g += [f'<circle cx="{x}" cy="{dy + 18}" r="4.5" fill="#c3cbd3" stroke="#8a99a6" stroke-width=".8"/>' for x in px]
        if "flux" in L:
            g += [f'<ellipse cx="{x}" cy="56" rx="9" ry="3" fill="#f3d27a" opacity=".85"/>' for x in px]
        if "uf" in L:
            g.append('<path d="M46 62 L56 46 H144 L154 62 Z" fill="#e8a05c" opacity=".9"/>')
            if "joint" in L:
                g += [f'<ellipse cx="{x}" cy="52" rx="5.5" ry="6" fill="#c3cbd3"/>' for x in px]
        dc = "#7d8c9b" if "mold" in L else "#55606c"
        g.append(f'<rect x="56" y="{dy}" width="88" height="14" rx="2" fill="{dc}"/>'
                 f'<path d="M60 {dy+4}h80" stroke="#9fb0c0" stroke-width="1"/>')
    if "mark" in L:
        g.append('<text x="158" y="29" font-size="8" font-family="monospace" fill="#f3a35c" text-anchor="middle">A1B2</text>')
    if "cut" in L:
        g.append('<path d="M20 12V97M180 12V97" stroke="#f2f7fa" stroke-width="5"/>')
    if "done" in L:
        g.append('<circle cx="186" cy="16" r="10" fill="#2f7d4f"/><path d="M181 16l4 4 7-8" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    return '<svg viewBox="0 0 200 112" aria-hidden="true">' + "".join(g) + '</svg>'


def flow_strip(P):
    steps = P.get("flow") or []
    if not steps:
        return ""
    cards = []
    for i, s in enumerate(steps, 1):
        ins = "".join(f'<span class="in">＋ {e(x)}</span>' for x in (s.get("in") or []))
        chk = f'<span class="ck">🔍 {e(s["check"])}</span>' if s.get("check") else ""
        cards.append(f'<a class="fs reveal" href="#m-{e(s.get("mod", ""))}"><span class="fn">{i:02d}</span>'
                     f'<span class="fm">{e(s.get("mod", ""))}</span>{xsec(s.get("layers") or [])}'
                     f'<b>{e(s["name"])}</b><small>{e(s.get("desc", ""))}</small>'
                     f'<span class="fi">{ins}{chk}</span></a>')
    return (f'<div class="flow"><h3>{e(P.get("flow_title", "Đường đi của sản phẩm"))}</h3>'
            f'{markdown.markdown(P.get("flow_intro", ""))}'
            f'<div class="ftrack">{"".join(cards)}</div></div>')


def process_map(published_urls):
    f = ROOT / "process.yaml"
    if not f.exists():
        return ""
    P = yaml.safe_load(f.read_text(encoding="utf-8"))
    out = [f'<section class="pmap" id="ban-do"><h2>{e(P.get("title", "Bản đồ quy trình"))}</h2>',
           markdown.markdown(P.get("intro", "")), flow_strip(P)]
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
        out.append(f'<div class="mod" id="m-{e(m["code"])}"><div class="mh"><span class="code">{e(m["code"])}</span>'
                   f'<b>{e(m["name"])}</b><span class="md">{e(m.get("desc", ""))}</span></div>'
                   f'<div class="grid">{"".join(cards)}</div></div>')
    out.append("</section>")
    return "".join(out)


# ---------- dựng ----------
def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ASSETS, OUT / "assets")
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

    posts = load_posts()
    by_sec = {s["dir"]: sorted([p for p in posts if p["section"] is s], key=sort_key) for s in CFG["sections"]}

    published = {p["url"] for p in posts}
    pmap_sec = (yaml.safe_load((ROOT / "process.yaml").read_text(encoding="utf-8")) or {}).get("section", "back-end") \
        if (ROOT / "process.yaml").exists() else None
    pmap = process_map(published)

    for sec in CFG["sections"]:
        ps = by_sec[sec["dir"]]
        for i, p in enumerate(ps):
            prev_ = f'<a href="{ps[i-1]["url"]}">← {e(ps[i-1]["title"])}</a>' if i > 0 else "<span></span>"
            next_ = f'<a href="{ps[i+1]["url"]}">{e(ps[i+1]["title"])} →</a>' if i < len(ps) - 1 else "<span></span>"
            meta = f'<a href="{BASE}{sec["dir"]}/">{e(sec["name"])}</a>' + (f' · {fmt(p["date"])}' if p["date"] else "")
            body = (f'<div class="post"><div><article><h1>{e(p["title"])}</h1><div class="meta">{meta}<br>{tag_links(p["tags"])}</div>'
                    f'{p["body"]}</article><div class="pager">{prev_}{next_}</div></div>{toc_html(p["toc"])}</div>')
            write(p["out"], p["title"], body, sec["dir"], p["summary"] or None)
        extra = pmap + "<h2>Tất cả bài viết</h2>" if sec["dir"] == pmap_sec and pmap else ""
        write(OUT / sec["dir"] / "index.html", sec["name"],
              f'<div class="ph reveal"><h1>{e(sec["name"])}</h1><p class="lead">{e(sec.get("desc", ""))}</p></div>{extra}{post_cards(ps, False)}', sec["dir"], sec.get("desc"))

    for f in CONTENT.glob("*.md"):  # trang lẻ, vd gioi-thieu.md
        if f.name.startswith("_"):
            continue
        meta, body = read_md(f)
        title = meta.get("title") or f.stem
        active = "cv" if f.stem.startswith("cv") else f.stem
        write(OUT / f.stem / "index.html", title, f"<article class=\"page {e(meta.get('class', ''))}\"><h1>{e(title)}</h1>{fix_relative(body)}</article>", active)

    tags = {}
    for p in posts:
        for t in p["tags"]:
            tags.setdefault(t, []).append(p)
    tag_items = sorted(tags.items(), key=lambda kv: fold(kv[0]))
    cloud = "".join(f'<a class="tag" href="#{slugify(t)}">#{e(t)} ({len(ps)})</a>' for t, ps in tag_items)
    sections = "".join(f'<h2 id="{slugify(t)}">#{e(t)}</h2>{post_list(ps, True)}' for t, ps in tag_items)
    write(OUT / "tags" / "index.html", "Tag", f"<h1>Tag</h1><p>{cloud or 'Chưa có tag.'}</p>{sections}", "tags")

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
    travel_card = (f'<a class="sec reveal travel-card" href="{BASE}du-lich/"><span class="si">🗺️</span><b>Du lịch</b>'
                   f'<span>Bản đồ những nơi mình đã đi qua.</span><small>xem bản đồ →</small></a>') if (ROOT / "travel.yaml").exists() else ""
    home = (f'{hero}<h2 class="hd reveal">Khám phá</h2><div class="secs">{blocks}{travel_card}</div>'
            f'<h2 class="hd reveal">Bài mới nhất ✨</h2>{post_cards(latest)}')
    write(OUT / "index.html", CFG["title"], home, "home")
    tp = travel_page()
    if tp:
        write(OUT / "du-lich" / "index.html", "Du lịch", tp[0], "du-lich", "Bản đồ những nơi mình đã đi qua.", head=tp[1])
    write(OUT / "404.html", "Không tìm thấy", f'<h1>Không tìm thấy trang</h1><p><a href="{BASE}">Về trang chủ</a></p>', "")

    index = [{"t": p["title"], "u": p["url"], "s": p["section"]["name"], "g": p["tags"],
              "x": fold(" ".join([p["title"], p["summary"], " ".join(p["tags"]), plain(p["body"])]))} for p in posts]
    (OUT / "search-index.json").write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")

    site_url = CFG.get("url", "").rstrip("/")
    urls = [BASE] + [f"{BASE}{s['dir']}/" for s in CFG["sections"]] + [p["url"] for p in posts]
    urls += [f"{BASE}{x}/" for x in ("du-lich", "cv", "cv-en") if (OUT / x / "index.html").exists()]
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
