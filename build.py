#!/usr/bin/env python3
"""Dựng website từ content/ ra site/.

  python build.py            # dựng
  python build.py --serve    # dựng rồi mở http://localhost:8000
"""
import datetime as dt, html, json, re, shutil, sys, unicodedata
from pathlib import Path

import markdown
import yaml
from illus import xsec, life_art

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
    if (ROOT / "lifecycle.yaml").exists():
        items.append((f"{BASE}vong-doi/", "Vòng đời chip", "vong-doi"))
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
                   "img": (_photos(pl) or [""])[0]} for pl in _trip_places(t)]
        url = f'{BASE}du-lich/{t["slug"]}/' if t.get("slug") and t.get("days") else ""
        data.append({"name": str(t.get("name", "")), "color": str(t.get("color", "#e8731a")),
                     "emoji": str(t.get("emoji", "📍")), "date": str(t.get("date", "") or ""),
                     "note": str(t.get("note", "") or ""), "route": bool(t.get("route", True)), "places": places, "url": url})
    n_places = sum(len(t["places"]) for t in data)
    lst = "".join(
        f'<div class="tripw reveal"><button class="trip" data-i="{i}" style="--c:{e(t["color"])}"><span class="te">{e(t["emoji"])}</span>'
        f'<span><b>{e(t["name"])}</b><small>{e(t["date"])} · {len(t["places"])} điểm</small></span></button>'
        + (f'<a class="tripgo" style="--c:{e(t["color"])}" href="{t["url"]}">Xem nhật ký hành trình →</a>' if t["url"] else "") + "</div>"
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
    stories = [trip_story(t) for t in trips if t.get("slug") and t.get("days")]
    return body, head, stories


SKYLINE = """<svg class="skyline" viewBox="0 0 1200 220" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<g fill="currentColor">
<rect x="40" y="150" width="60" height="70"/><rect x="110" y="130" width="40" height="90"/><rect x="160" y="160" width="70" height="60"/>
<rect x="250" y="120" width="34" height="100"/><rect x="292" y="140" width="50" height="80"/>
<path d="M430 220V96h6V60h4V30h4v30h4v36h6v124z"/><circle cx="442" cy="96" r="22"/><circle cx="442" cy="150" r="14"/><path d="M420 220l14-56h16l14 56z" opacity=".9"/>
<rect x="500" y="140" width="46" height="80"/>
<path d="M590 220V70l6-8V40h8v22l6 8v150z"/><path d="M584 100h32M586 130h28M588 160h24" stroke="#fff" stroke-opacity=".12" stroke-width="2"/>
<path d="M640 220V40l34-16v196z"/><rect x="651" y="44" width="12" height="16" fill-opacity="0" stroke="#fff" stroke-opacity=".25" stroke-width="3"/>
<path d="M700 220V36c4-18 26-28 30-34 4 10 10 18 10 34v184z"/>
<rect x="770" y="120" width="44" height="100"/><rect x="824" y="150" width="60" height="70"/><rect x="896" y="110" width="36" height="110"/>
<rect x="944" y="146" width="70" height="74"/><rect x="1024" y="128" width="42" height="92"/><rect x="1076" y="160" width="84" height="60"/>
</g></svg>"""


def trip_story(t):
    color = str(t.get("color", "#d9534f"))
    days = t["days"]
    flights = t.get("flights") or []
    places_n = sum(len(d.get("places") or []) for d in days)
    data = {"color": color, "days": [], "flights": flights}
    parts, k = [], 0

    def flight_card(fl, i):
        return (f'<article class="fly reveal" data-fly="{i}"><span class="fi">✈️</span><div><b>{e(fl["from"])} → {e(fl["to"])}</b>'
                f'<small>{e(fl.get("date", ""))} · chuyến {e(fl.get("code", ""))} · {e(fl.get("dep", ""))} → {e(fl.get("arr", ""))}</small></div></article>')

    if flights:
        parts.append(flight_card(flights[0], 0))
    for di, d in enumerate(days):
        dc = str(d.get("color", color))
        dd = {"color": dc, "title": str(d.get("title", "")), "places": []}
        stops = []
        for pl in (d.get("places") or []):
            k += 1
            ph = _photos(pl)
            zh = str(pl.get("zh", "") or "")
            if ph:
                media = f'<img src="{e(ph[0])}" alt="{e(pl["name"])}" loading="lazy">' + (f'<span class="more">+{len(ph) - 1} ảnh</span>' if len(ph) > 1 else "")
            else:
                media = f'<span class="art{" long" if len(zh or pl["name"]) > 4 else ""}">{e(zh or pl["name"])}</span><span class="soon">ảnh sắp có</span>'
            dd["places"].append({"n": str(pl["name"]), "lat": float(pl["lat"]), "lon": float(pl["lon"]), "k": k})
            stops.append(f'<article class="stop reveal" data-day="{di}" data-k="{k}"><div class="sp" style="--dc:{dc}">{media}<span class="sk">{k}</span></div>'
                         f'<div class="sb"><span class="tm">{e(pl.get("time", ""))}</span><h3>{e(pl["name"])}'
                         + (f' <small>{e(zh)}</small>' if zh else "") + f'</h3><p>{e(pl.get("note", ""))}</p></div></article>')
        data["days"].append(dd)
        note = f'<p class="dnote">{e(d["note"])}</p>' if d.get("note") else ""
        parts.append(f'<section class="day" data-day="{di}" style="--dc:{dc}"><div class="dh reveal" data-dayhead="{di}"><span class="dn">Ngày {di + 1}</span>'
                     f'<div><b>{e(d.get("title", ""))}</b><small>{e(d.get("date", ""))}</small></div></div>{note}{"".join(stops)}</section>')
    if len(flights) > 1:
        parts.append(flight_card(flights[1], 1))
    if t.get("food"):
        parts.append('<article class="food reveal" data-all="1"><h3>🍜 Ăn gì trên đường</h3><div>'
                     + "".join(f'<span>{e(x)}</span>' for x in t["food"]) + '</div></article>')
    cities = t.get("cities") or []
    title = " <i>·</i> ".join(e(c) for c in cities if c != "Bộc Viện") or e(t["name"])
    legend = "".join(f'<span style="--dc:{e(d.get("color", color))}">Ngày {i + 1}</span>' for i, d in enumerate(days))
    body = (f'<section class="story" style="--c:{e(color)}">'
            f'<header class="sh"><div class="lanterns" aria-hidden="true"><i></i><i></i><i></i></div>{SKYLINE}'
            f'<div class="shi"><a class="back" href="{BASE}du-lich/">← Bản đồ du lịch</a>'
            f'<p class="kick">{e(t.get("emoji", "📍"))} Nhật ký hành trình · {e(t.get("date", ""))}</p><h1>{title}</h1>'
            f'<p class="tagl">{e(t.get("tagline", ""))}</p>'
            f'<div class="sstats"><span><b class="count" data-n="{len(days)}">0</b>ngày</span>'
            f'<span><b class="count" data-n="{len(cities)}">0</b>thành phố</span>'
            f'<span><b class="count" data-n="{places_n}">0</b>địa điểm</span>'
            f'<span><b class="count" data-n="{len(flights)}">0</b>chuyến bay</span></div></div></header>'
            f'<div class="sgrid"><div class="stl">{"".join(parts)}</div>'
            f'<div class="smap"><div id="smap"></div><div class="mleg">{legend}</div></div></div></section>'
            f'<script>window.STORY={json.dumps(data, ensure_ascii=False)};</script>'
            f'<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js" defer></script>'
            f'<script src="{BASE}assets/travel-story.js" defer></script>')
    return t["slug"], str(t["name"]), body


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
    life_card = (f'<a class="sec reveal life-card" href="{BASE}vong-doi/"><span class="si">🔁</span><b>Vòng đời một con chip</b>'
                 f'<span>Từ ý tưởng, thiết kế, chế tạo, đóng gói tới điện thoại và tái chế — Việt Nam đã có gì.</span><small>xem hành trình →</small></a>') if (ROOT / "lifecycle.yaml").exists() else ""
    home = (f'{hero}<h2 class="hd reveal">Khám phá</h2><div class="secs">{life_card}{blocks}{travel_card}</div>'
            f'<h2 class="hd reveal">Bài mới nhất ✨</h2>{post_cards(latest)}')
    write(OUT / "index.html", CFG["title"], home, "home")
    lp = lifecycle_page()
    if lp:
        write(OUT / "vong-doi" / "index.html", "Vòng đời một con chip", lp, "vong-doi",
              "Vòng đời một con chip từ thiết kế, chế tạo, đóng gói tới người dùng và tái chế, và Việt Nam đang ở đâu trong chuỗi.")
    tp = travel_page()
    if tp:
        write(OUT / "du-lich" / "index.html", "Du lịch", tp[0], "du-lich", "Bản đồ những nơi mình đã đi qua.", head=tp[1])
        for slug, name, body in tp[2]:
            write(OUT / "du-lich" / slug / "index.html", name, body, "du-lich", f"Nhật ký hành trình {name}.", head=tp[1])
    write(OUT / "404.html", "Không tìm thấy", f'<h1>Không tìm thấy trang</h1><p><a href="{BASE}">Về trang chủ</a></p>', "")

    index = [{"t": p["title"], "u": p["url"], "s": p["section"]["name"], "g": p["tags"],
              "x": fold(" ".join([p["title"], p["summary"], " ".join(p["tags"]), plain(p["body"])]))} for p in posts]
    (OUT / "search-index.json").write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")

    site_url = CFG.get("url", "").rstrip("/")
    urls = [BASE] + [f"{BASE}{s['dir']}/" for s in CFG["sections"]] + [p["url"] for p in posts]
    urls += [f"{BASE}{x}/" for x in ("vong-doi", "du-lich", "cv", "cv-en") if (OUT / x / "index.html").exists()]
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
