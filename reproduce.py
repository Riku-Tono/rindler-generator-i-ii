#!/usr/bin/env python3
"""Build the English and Japanese editions of Generator I and II from Markdown."""
import argparse
from html import unescape
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
EDITIONS = {part + suffix: pages for part, pages in
            (("Generator-I", 8), ("Generator-II", 7)) for suffix in ("", "-ja")}


def executable(key, candidates):
    for candidate in [os.environ[key]] if key in os.environ else candidates:
        path = shutil.which(str(candidate))
        if path:
            return str(Path(path).absolute())
    raise RuntimeError(f"Set {key} to the executable path.")


def browser():
    names = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
             "chrome", "msedge", "microsoft-edge"]
    if os.name == "nt":
        for key in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
            if key in os.environ:
                base = Path(os.environ[key])
                names.extend([base / "Google/Chrome/Application/chrome.exe",
                              base / "Microsoft/Edge/Application/msedge.exe"])
    if sys.platform == "darwin":
        for base in (Path("/Applications"), Path.home() / "Applications"):
            for app in ("Google Chrome", "Chromium", "Microsoft Edge"):
                names.append(base / f"{app}.app/Contents/MacOS/{app}")
    return executable("CHROME", names)


def run(*args, cwd=ROOT):
    result = subprocess.run(
        [str(a) for a in args], cwd=cwd, capture_output=True,
        text=True, encoding="utf-8", errors="replace", timeout=150,
        creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
    )
    if result.returncode:
        raise RuntimeError(f"{Path(args[0]).name} exited with {result.returncode}\n"
                           f"{result.stdout}\n{result.stderr}")
    return result.stdout.strip()


def bookmarks(doc, name):
    md = (ROOT / "src" / (name + ".md")).read_text(encoding="utf-8")
    result = []
    for i, section in enumerate(md.split("<!-- page -->")):
        page = doc[i]
        for level, title in re.findall(r"^(#{1,3}) (.+)$", section, re.M):
            # Use the text before an inline formula to find its heading on the sheet.
            hits = page.search_for(title.split("$", 1)[0].strip())
            top = max(0, hits[0].y0 - 16) if hits and level != "#" else 0
            result.append([len(level), title.replace("$", ""), i + 1, top])
    return result


def print_pdf(chrome, work, name, pages):
    import pymupdf
    html = work / (name + ".print.html")
    pdf = work / (name + ".pdf")
    meta = re.search(r'<meta name="author" content="([^"]+)">', html.read_text(encoding="utf-8"))
    if not meta:
        raise RuntimeError(f"Missing HTML author in {name}")
    author = unescape(meta[1])
    # Never reuse a personal Chrome profile or open a visible browser window.
    run(chrome, "--headless=new", "--no-first-run", "--no-default-browser-check",
        "--user-data-dir=" + str(work / ("profile-" + name)), "--disable-background-networking",
        "--disable-extensions", "--disable-gpu", "--no-pdf-header-footer",
        "--window-size=1100,1123", "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=3500", "--print-to-pdf=" + str(pdf), html.as_uri(), cwd=work)
    with pymupdf.open(pdf) as doc:
        if len(doc) != pages or not doc[0].search_for(author):
            raise RuntimeError(f"Page count or byline mismatch for {name}. Check browser and fonts.")
        for page in doc:
            if "LAYOUT OVERFLOW" in page.get_text():
                raise RuntimeError(f"Layout overflow in {name}, page {page.number + 1}. Check fonts.")
            if any(link.get("uri") and not link["uri"].startswith("https://")
                   for link in page.get_links()):
                raise RuntimeError(f"Unexpected PDF link in {name}")
        doc.set_toc(bookmarks(doc, name), collapse=2)
        doc.set_metadata({**doc.metadata, "author": author, "subject": "Rindler horizon · Preprint"})
        doc.saveIncr()
    print(f"{pdf.name} · {author} · {pages} pages", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the local tools and exit.")
    parser.add_argument("--target", choices=("all", "html"), default="all",
                        help="Build all editions or just the four standalone HTML files.")
    args = parser.parse_args()
    node = executable("NODE", ["node"])
    print("Node.js", run(node, "--version"))
    print("KaTeX", run(node, "-p", "require('./build/katex/katex.min.js').version"))
    run(node, "-e", "require('./build/marked/marked.umd.cjs').marked.parse('test')")
    if args.target == "all":
        try:
            import pymupdf
        except ImportError:
            raise RuntimeError("PDF production requires PyMuPDF. See REPRODUCE.md.") from None
        chrome = browser()
        print("PyMuPDF", pymupdf.__version__, "\nBrowser", chrome, flush=True)
    if args.check:
        return
    DIST.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=DIST, prefix=".work-", ignore_cleanup_errors=True) as temp:
        work = Path(temp).resolve()
        print(run(node, ROOT / "build/layout.cjs", cwd=work), flush=True)
        products = []
        for name, count in EDITIONS.items():
            products.append(work / (name + ".html"))
            if args.target == "all":
                print_pdf(chrome, work, name, count)
                products.append(work / (name + ".pdf"))
        for product in products:
            product.replace(DIST / product.name)
    print("Built", len(products), "files in", DIST)


if __name__ == "__main__":
    if sys.version_info < (3, 10):
        sys.exit("Python 3.10 or later is required.")
    try:
        main()
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as exc:
        sys.exit(f"Build failed: {exc}")
