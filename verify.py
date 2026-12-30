#!/usr/bin/env python3
"""Verify the Generator I and II release and optionally compare a local rebuild."""
import argparse
import cmath
from hashlib import sha256
from math import exp, log
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
AUTHOR = "Riku Tono"
PAGES = {"Generator-I": 8, "Generator-II": 7}
EDITIONS = {stem + suffix: n for stem, n in PAGES.items() for suffix in ("", "-ja")}


def require(test, message):
    if not test:
        raise ValueError(message)


def verify_files():
    seen = set()
    for record in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = record.split("  ", 1)
        path = (ROOT / name).resolve()
        require(ROOT in path.parents and name not in seen, f"Invalid entry: {name}")
        require(sha256(path.read_bytes()).hexdigest() == digest, f"Changed file: {name}")
        seen.add(name)
    required = {"reproduce.py", "verify.py", "src/local-dilation-example.svg"}
    for stem in EDITIONS:
        required.update((f"src/{stem}.md", f"paper/{stem}.html", f"paper/{stem}.pdf"))
    require(required <= seen, f"Missing manifest entries: {sorted(required - seen)}")
    print(f"SHA-256 verified for {len(seen)} files.")


def check_links(path, links):
    for link in links:
        if link.startswith("https://"):
            continue
        name, _, fragment = link.partition("#")
        target = (path.parent / name).resolve() if name else path
        require(ROOT in target.parents and target.is_file(), f"{path.name}: broken link {link}")
        if fragment and target.suffix == ".html":
            require(f'id="{fragment}"' in target.read_text(encoding="utf-8"),
                    f"{path.name}: missing anchor {link}")


def check_edition(stem):
    source = ROOT / "src" / (stem + ".md")
    page = ROOT / "paper" / (stem + ".html")
    md = source.read_text(encoding="utf-8")
    html = page.read_text(encoding="utf-8")
    byline = md.partition("\n")[2].lstrip().partition("\n")[0].strip()
    require(byline in (AUTHOR, f'<p class="author">{AUTHOR}</p>'),
            f"Missing byline: {source.name}")
    require(f'<meta name="author" content="{AUTHOR}">' in html and
            AUTHOR in html.partition("</h1>")[2], f"Missing HTML author: {stem}")
    math = re.findall(r"\$\$[\s\S]+?\$\$|\$[^\n$]+\$", md)
    require(math and html.count('class="katex"') == len(math), f"Formula count: {stem}")
    require(md.count("<!-- page -->") + 1 == html.count('<section class="paper">')
            == EDITIONS[stem], f"Page count: {stem}")
    for marker in ("MATHBLOCK", "katex-error", "<script", "<img ", "src:url(fonts/"):
        require(marker not in html, f"Unexpected {marker!r} in {page.name}")
    if stem.startswith("Generator-II"):
        require("<figure" in html and "<svg" in html, f"Missing embedded figure: {stem}")
    links = re.findall(r"\]\(([^)\n]+)\)", md)
    check_links(source, links)
    check_links(page, re.findall(r'<a [^>]*href="([^"]+)"', html))
    return math, [link.replace("-ja.md", ".md") for link in links], re.findall(r"^(#+) ", md, re.M)


def check_examples():
    # Sample one-particle wave functions. These tests do not prove operator identities.
    def wave(x):
        return cmath.exp(-x*x + 0.4j*x)

    def T(f, v):
        return lambda x: cmath.exp(1j*f*exp(-x)) * v(x)

    def S(h, v):
        return lambda x: v(x - h)

    def D(h, v):
        return lambda x: 1j*h*(v(x + 1e-5) - v(x - 1e-5)) / 2e-5

    def G(f, v):
        return lambda x: f*exp(-x)*v(x)

    def U(h, f, v):
        return T(f, S(h, v))

    errors = [0.0] * 3
    for x in (-1.1, 0.2, 0.57, 1.7):
        for h in (-1.3, -0.1, 0, log(2), 1.1):
            for f in (-1.27, 0, 0.01, 1):
                residuals = (
                    S(h, T(f, S(-h, wave)))(x) - T(exp(h)*f, wave)(x),
                    D(h, G(f, wave))(x) - G(f, D(h, wave))(x) + 1j*G(h*f, wave)(x),
                    U(h, f, U(-0.3, 0.7, wave))(x) - U(h - 0.3, f + exp(h)*0.7, wave)(x),
                )
                for i, residual in enumerate(residuals):
                    errors[i] = max(errors[i], abs(residual))
    for name, error in zip(("Conjugation", "Commutator", "Group law"), errors):
        print(f"{name} maximum absolute error: {error:.3e}")
        require(error < 1e-8, f"{name} sample failed")


def compare():
    try:
        import pymupdf
    except ImportError:
        raise ValueError("The --compare option requires PyMuPDF.") from None
    for stem, n in EDITIONS.items():
        html, pdf = stem + ".html", stem + ".pdf"
        source = (ROOT / "src" / (stem + ".md")).read_text(encoding="utf-8")
        headings = len(re.findall(r"^#{1,3} ", source, re.M))
        require((ROOT / "paper" / html).read_bytes() == (ROOT / "dist" / html).read_bytes(),
                f"Rebuilt HTML differs: {html}")
        with pymupdf.open(ROOT / "paper" / pdf) as ref, pymupdf.open(ROOT / "dist" / pdf) as new:
            for doc in (ref, new):
                require(len(doc) == n, f"Page count: {doc.name}")
                require(len(doc.get_toc()) == headings, f"Bookmarks: {doc.name}")
                require(doc.metadata["author"] == AUTHOR and doc[0].search_for(AUTHOR),
                        f"Missing PDF author or byline: {doc.name}")
            for i, (p, q) in enumerate(zip(ref, new), 1):
                require(p.rect == q.rect and
                        p.get_pixmap(dpi=144).samples == q.get_pixmap(dpi=144).samples,
                        f"Rendering changed: {pdf}, page {i}. Check fonts and tool versions.")
        print(f"{stem}: HTML identical, PDF author verified, {n} pages match at 144 dpi.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--compare", action="store_true", help="Compare dist/ with paper/ using PyMuPDF.")
    args = cli.parse_args()
    try:
        verify_files()
        for stem in PAGES:
            english = check_edition(stem)
            require(english == check_edition(stem + "-ja"), f"Bilingual mismatch: {stem}")
            print(f"{stem}: {len(english[0])} formulas, links and heading levels match.")
        check_examples()
        if args.compare:
            compare()
    except (ValueError, OSError) as exc:
        sys.exit(f"Verification failed: {exc}")
