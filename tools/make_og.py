"""Render the social share images (1200x630) to assets/img/og-nl.png and og-en.png.

Run: python3 tools/make_og.py  (needs Playwright, Python or Node)
"""
import pathlib
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT = {
    "nl": ("IT-partner voor kmo's", "Odoo-implementatie<br>SCOM-monitoring<br>SCCM &amp; Intune<br>3D&#8209;printen", "Wevelgem, België"),
    "en": ("IT partner for SMEs", "Odoo implementation<br>SCOM monitoring<br>SCCM &amp; Intune<br>3D printing", "Wevelgem, Belgium"),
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
img{{position:absolute;right:88px;top:72px;width:330px;height:auto}}
h1{{max-width:640px;font-size:76px;font-weight:700;letter-spacing:-0.02em;line-height:1.05}}
p{{max-width:640px;font-size:30px;color:#4A4E55;margin-top:24px;line-height:1.35}}
.foot{{display:flex;justify-content:space-between;font-size:26px;color:#4A4E55;border-top:2px solid #E2E0DC;padding-top:28px}}
.foot b{{color:#C2501A;font-weight:600}}
</style></head><body><div class="bar"></div><div class="wrap">
<img src="{(a/'img/logo@2x.png').as_uri()}" alt="">
<div style="margin-bottom:auto;margin-top:40px"><h1>{head}</h1><p>{line}</p></div>
<div class="foot"><span>{place}</span><b>www.bpitconsulting.be</b></div>
</div></body></html>"""


def main() -> None:
    for lang in TEXT:
        out = ROOT / "assets" / "img" / f"og-{lang}.png"
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
            f.write(html(lang))
            src = pathlib.Path(f.name)
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              "const p=await b.newPage({viewport:{width:1200,height:630}});await p.goto(process.argv[1]);"
              "await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[2]});await b.close()})()")
        subprocess.run(["node", "-e", js, src.as_uri(), str(out)], check=True)
        src.unlink()
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
