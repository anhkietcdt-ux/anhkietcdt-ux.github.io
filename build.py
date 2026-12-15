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
def read_md(path: Path):
    text = path.read_text(encoding="utf-8")
    meta = {}
    if text.startswith("---"):
        _, fm, text = text.split("---", 2)
        meta = yaml.safe_load(fm) or {}
    return meta, markdown.markdown(text, extensions=MD_EXT)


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
            meta, body = read_md(f)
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
    items.append((f"{BASE}tags/", "Tag", "tags"))
    return "".join(f'<a href="{u}"{" class=on" if k == active else ""}>{e(n)}</a>' for u, n, k in items)


def write(path: Path, title, body, active, description=None):
    full = f"{title} · {CFG['title']}" if title != CFG["title"] else title
    desc = e(description or CFG.get("description", ""))
    doc = f"""<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="{BASE}assets/style.css"></head><body>
<header><div class="wrap"><a class="brand" href="{BASE}">{e(CFG['title'])}</a>
<div class="search"><input id="q" type="search" placeholder="Tìm bài…" autocomplete="off" aria-label="Tìm bài"><div id="results"></div></div>
<nav>{nav(active)}</nav></div></header>
<main><div class="wrap">{body}</div></main>
<footer><div class="wrap">© {dt.date.today().year} {e(CFG.get('author', ''))}</div></footer>
<script src="{BASE}assets/search.js" defer></script></body></html>"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(doc, encoding="utf-8")


def post_item(p, show_section=False):
    sec = f' · <span class="s">{e(p["section"]["name"])}</span>' if show_section else ""
    summ = f"<p>{e(p['summary'])}</p>" if p["summary"] else ""
    num = f'<span class="n">{e(p["order"])}</span>' if p["order"] is not None else ""
    return f'<li>{num}<a href="{p["url"]}">{e(p["title"])}</a><span class="d">{fmt(p["date"])}</span>{sec}{summ}</li>'


def post_list(ps, show_section=False, empty="Chưa có bài viết."):
    return f'<ul class="list">{"".join(post_item(p, show_section) for p in ps)}</ul>' if ps else f'<p class="empty">{empty}</p>'


def tag_links(tags):
    return "".join(f'<a class="tag" href="{BASE}tags/#{slugify(t)}">#{e(t)}</a>' for t in tags)


# ---------- dựng ----------
def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ASSETS, OUT / "assets")
    for f in CONTENT.rglob("*"):  # ảnh / tệp đính kèm
        if f.is_file() and f.suffix.lower() != ".md" and not f.name.startswith("."):
            dst = OUT / f.relative_to(CONTENT)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dst)

    posts = load_posts()
    by_sec = {s["dir"]: sorted([p for p in posts if p["section"] is s], key=sort_key) for s in CFG["sections"]}

    for sec in CFG["sections"]:
        ps = by_sec[sec["dir"]]
        for i, p in enumerate(ps):
            prev_ = f'<a href="{ps[i-1]["url"]}">← {e(ps[i-1]["title"])}</a>' if i > 0 else "<span></span>"
            next_ = f'<a href="{ps[i+1]["url"]}">{e(ps[i+1]["title"])} →</a>' if i < len(ps) - 1 else "<span></span>"
            meta = f'<a href="{BASE}{sec["dir"]}/">{e(sec["name"])}</a>' + (f' · {fmt(p["date"])}' if p["date"] else "")
            body = (f'<article><h1>{e(p["title"])}</h1><div class="meta">{meta}<br>{tag_links(p["tags"])}</div>'
                    f'{p["body"]}</article><div class="pager">{prev_}{next_}</div>')
            write(p["out"], p["title"], body, sec["dir"], p["summary"] or None)
        write(OUT / sec["dir"] / "index.html", sec["name"],
              f'<h1>{e(sec["name"])}</h1><p class="lead">{e(sec.get("desc", ""))}</p>{post_list(ps)}', sec["dir"], sec.get("desc"))

    for f in CONTENT.glob("*.md"):  # trang lẻ, vd gioi-thieu.md
        if f.name.startswith("_"):
            continue
        meta, body = read_md(f)
        title = meta.get("title") or f.stem
        write(OUT / f.stem / "index.html", title, f"<article><h1>{e(title)}</h1>{fix_relative(body)}</article>", f.stem)

    tags = {}
    for p in posts:
        for t in p["tags"]:
            tags.setdefault(t, []).append(p)
    tag_items = sorted(tags.items(), key=lambda kv: fold(kv[0]))
    cloud = "".join(f'<a class="tag" href="#{slugify(t)}">#{e(t)} ({len(ps)})</a>' for t, ps in tag_items)
    sections = "".join(f'<h2 id="{slugify(t)}">#{e(t)}</h2>{post_list(ps, True)}' for t, ps in tag_items)
    write(OUT / "tags" / "index.html", "Tag", f"<h1>Tag</h1><p>{cloud or 'Chưa có tag.'}</p>{sections}", "tags")

    intro = read_md(CONTENT / "_index.md")[1] if (CONTENT / "_index.md").exists() else ""
    blocks = "".join(
        f'<section class="group"><h2><a href="{BASE}{s["dir"]}/">{e(s["name"])}</a></h2>'
        f'<p class="lead">{e(s.get("desc", ""))}</p>{post_list(by_sec[s["dir"]])}</section>'
        for s in CFG["sections"])
    write(OUT / "index.html", CFG["title"], f'<div class="intro">{intro}</div>{blocks}', "home")
    write(OUT / "404.html", "Không tìm thấy", f'<h1>Không tìm thấy trang</h1><p><a href="{BASE}">Về trang chủ</a></p>', "")

    index = [{"t": p["title"], "u": p["url"], "s": p["section"]["name"], "g": p["tags"],
              "x": fold(" ".join([p["title"], p["summary"], " ".join(p["tags"]), plain(p["body"])]))} for p in posts]
    (OUT / "search-index.json").write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")

    site_url = CFG.get("url", "").rstrip("/")
    urls = [BASE] + [f"{BASE}{s['dir']}/" for s in CFG["sections"]] + [p["url"] for p in posts]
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
