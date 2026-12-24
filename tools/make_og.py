"""Render the social share images (1200x630) to assets/img/og-nl.png and og-en.png,
and for blog posts marked "og": true to assets/img/blog/<slug>/og-<lang>.png
(title, category and the post's first image).

Run: python3 tools/make_og.py  (needs Playwright, Python or Node)
"""
import json
import pathlib
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT = {
    "nl": ("Microsoft-infrastructuur <em>die gewoon werkt.</em>",
           "SCOM-monitoring · SCCM &amp; Intune<br>Eigen management packs<br>Officiële Odoo Learning Partner", "Bert Pinoy · Wevelgem, België"),
    "en": ("Microsoft infrastructure <em>that simply works.</em>",
           "SCOM monitoring · SCCM &amp; Intune<br>In-house management packs<br>Official Odoo Learning Partner", "Bert Pinoy · Wevelgem, Belgium"),
}


def html(lang: str) -> str:
    head, line, place = TEXT[lang]
    a = ROOT / "assets"
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Figtree;font-weight:300 900;src:url("{(a/'fonts/figtree-latin-wght-normal.woff2').as_uri()}") format("woff2-variations")}}
*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;font-family:Figtree,sans-serif;background:#F6F5F3;color:#16181B;position:relative;overflow:hidden}}
.bar{{position:absolute;left:0;top:0;bottom:0;width:24px;background:#F4783A}}
.wrap{{position:absolute;inset:0 0 0 24px;padding:72px 88px;display:flex;flex-direction:column;justify-content:flex-end;gap:56px}}
img{{position:absolute;right:88px;top:72px;width:300px;height:auto}}
h1{{max-width:660px;font-size:72px;font-weight:700;letter-spacing:-0.02em;line-height:1.05}}
h1 em{{font-style:normal;color:#C2501A}}
p{{max-width:640px;font-size:29px;color:#4A4E55;margin-top:24px;line-height:1.35}}
.foot{{display:flex;justify-content:space-between;font-size:26px;color:#4A4E55;border-top:2px solid #E2E0DC;padding-top:28px}}
.foot b{{color:#C2501A;font-weight:600}}
</style></head><body><div class="bar"></div><div class="wrap">
<img src="{(a/'img/logo@2x.png').as_uri()}" alt="">
<div style="margin-bottom:auto;margin-top:24px"><h1>{head}</h1><p>{line}</p></div>
<div class="foot"><span>{place}</span><b>www.bpitconsulting.be</b></div>
</div></body></html>"""


def post_html(lang: str, post: dict) -> str:
    a = ROOT / "assets"
    title = post.get("translations", {}).get(lang, {}).get("title", post["title"])
    img = a / "img" / "blog" / post["slug"] / "1.webp"
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Figtree;font-weight:300 900;src:url("{(a/'fonts/figtree-latin-wght-normal.woff2').as_uri()}") format("woff2-variations")}}
*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;font-family:Figtree,sans-serif;background:#F6F5F3;color:#16181B;position:relative;overflow:hidden}}
.bar{{position:absolute;left:0;top:0;bottom:0;width:24px;background:#F4783A}}
.wrap{{position:absolute;inset:0 0 0 24px;padding:64px 72px 56px 80px;display:flex;flex-direction:column;gap:40px}}
.logo{{position:absolute;right:72px;top:56px;width:150px;height:auto}}
.kick{{font-size:26px;font-weight:600;color:#C2501A;letter-spacing:.02em}}
h1{{max-width:880px;font-size:50px;font-weight:700;letter-spacing:-0.02em;line-height:1.08;margin-top:18px}}
.shot{{flex:1;min-height:0;border-radius:16px;border:2px solid #E2E0DC;background:#fff url("{img.as_uri()}") no-repeat;
  background-size:1500px auto;background-position:-6px -96px;box-shadow:0 8px 24px rgba(0,0,0,.06)}}
.foot{{display:flex;justify-content:space-between;font-size:24px;color:#4A4E55}}
.foot b{{color:#C2501A;font-weight:600}}
</style></head><body><div class="bar"></div><div class="wrap">
<img class="logo" src="{(a/'img/logo@2x.png').as_uri()}" alt="">
<div><p class="kick">Blog · {post["category"].split("-")[0].upper()}</p><h1>{title.replace("side-by-side", "side&#8209;by&#8209;side")}</h1></div>
<div class="shot"></div>
<div class="foot"><span>Bert Pinoy · BP IT Consulting</span><b>www.bpitconsulting.be</b></div>
</div></body></html>"""


def jobs():
    for lang in TEXT:
        yield ROOT / "assets" / "img" / f"og-{lang}.png", html(lang)
    posts = json.loads((ROOT / "tools" / "blog_posts.json").read_text(encoding="utf-8"))
    for post in posts:
        if post.get("og"):
            for lang in ["nl", "en"] if post.get("translations") else [post["lang"]]:
                yield ROOT / "assets" / "img" / "blog" / post["slug"] / f"og-{lang}.png", post_html(lang, post)


def main() -> None:
    for out, page in jobs():
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
            f.write(page)
            src = pathlib.Path(f.name)
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              "const p=await b.newPage({viewport:{width:1200,height:630}});await p.goto(process.argv[1]);"
              "await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[2]});await b.close()})()")
        subprocess.run(["node", "-e", js, src.as_uri(), str(out)], check=True)
        src.unlink()
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
