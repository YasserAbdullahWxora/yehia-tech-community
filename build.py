"""Inline the images into the source pages so each mockup is one self-contained HTML file.

Usage: python3 build.py
Edits go in src/*.src.html; the root HTML files are generated.
"""
import base64, pathlib

ROOT = pathlib.Path(__file__).parent
def uri(name, mime):
    return f"data:{mime};base64," + base64.b64encode((ROOT / "assets" / name).read_bytes()).decode()

TOKENS = {
    "{{LOGO_B}}": uri("yehiatech_logo_black.svg", "image/svg+xml"),
    "{{LOGO_W}}": uri("yehiatech_logo_white.svg", "image/svg+xml"),
    "{{ME}}": uri("yasser-sm.jpg", "image/jpeg"),
    "{{YEHIA}}": uri("yehia-sm.jpg", "image/jpeg"),
}
for src in sorted((ROOT / "src").glob("*.src.html")):
    html = src.read_text()
    for k, v in TOKENS.items():
        html = html.replace(k, v)
    out = ROOT / src.name.replace(".src.html", ".html")
    out.write_text(html)
    print("built", out.name)
