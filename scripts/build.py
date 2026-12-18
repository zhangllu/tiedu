"""Build the single-file app: inline the vendor libraries into src/template.html.

Usage:  python3 scripts/build.py
Output: tiedu.html and index.html (identical) in the repo root.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
LIBS = ["marked.min.js", "turndown.js", "tdgfm.js"]
MARKER = "<script>/*MARKED*/</script>"


def main() -> None:
    html = (SRC / "template.html").read_text(encoding="utf-8")
    if MARKER not in html:
        raise SystemExit(f"marker {MARKER!r} not found in src/template.html")
    js = "\n;\n".join((SRC / name).read_text(encoding="utf-8") for name in LIBS)
    js = js.replace("</script", "<\\/script")
    out = html.replace(MARKER, "<script>" + js + "</script>")
    for name in ("tiedu.html", "index.html"):
        p = ROOT / name
        p.write_text(out, encoding="utf-8")
        print(f"wrote {name} ({p.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
