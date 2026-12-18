"""Automated tests for the Community Garden Coordinator Manual.

Runs offline with pytest. Verifies:
- Required files exist (LICENSE, README.md, idea.md, STATUS.md)
- Docs exist with real content
- Word count across docs >= 3000
- No stub/TODO/FIXME markers
- HTML links work locally
- Copy-paste commands appear in README
"""

import os
import re
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MD_DOCS = glob.glob(os.path.join(ROOT, "docs", "*.md"))
HTML_FILES = glob.glob(os.path.join(ROOT, "site", "*.html")) + glob.glob(os.path.join(ROOT, "templates", "*.html"))


def test_required_files_exist():
    """All required top-level files must exist."""
    for f in ["LICENSE", "README.md", "idea.md", "STATUS.md"]:
        assert os.path.isfile(os.path.join(ROOT, f)), f"Missing required file: {f}"


def test_license_has_copyright():
    """LICENSE must contain the exact Asdale Dynamics copyright line."""
    with open(os.path.join(ROOT, "LICENSE"), encoding="utf-8") as f:
        content = f.read()
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in content


def test_readme_has_usage_section():
    """README must have a Usage section with copy-paste commands."""
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
        content = f.read()
    assert "## Usage" in content or "### Usage" in content, "README missing Usage section"
    assert "python3 -m http.server" in content or "python -m http.server" in content


def test_idea_has_build_verdict():
    """idea.md must contain VERDICT: BUILD."""
    with open(os.path.join(ROOT, "idea.md"), encoding="utf-8") as f:
        content = f.read()
    assert "VERDICT: BUILD" in content


def test_three_plus_doc_files():
    """At least 3 markdown doc files must exist."""
    assert len(MD_DOCS) >= 3, f"Only {len(MD_DOCS)} markdown doc files found (need >=3)"


def test_word_count_3000_plus():
    """Combined word count across all markdown docs >= 3000."""
    total = 0
    for f in MD_DOCS:
        with open(f, encoding="utf-8") as fh:
            total += len(fh.read().split())
    assert total >= 3000, f"Total words {total} < 3000 across {len(MD_DOCS)} docs"


def test_no_stub_markers():
    """No TODO, FIXME, or placeholder markers in docs or source files."""
    markers = ["TODO", "FIXME", "PLACEHOLDER", "XXX", "STUB"]
    checked = MD_DOCS + HTML_FILES
    for f in checked:
        with open(f, encoding="utf-8", errors="ignore") as fh:
            content = fh.read()
        for m in markers:
            assert m.upper() not in content.upper(), f"Stub marker '{m}' found in {f}"


def test_html_local_links_work():
    """All href links in site HTML files point to existing local files."""
    base = os.path.join(ROOT, "site")
    for f in glob.glob(os.path.join(base, "*.html")):
        with open(f, encoding="utf-8") as fh:
            content = fh.read()
        hrefs = re.findall(r'href="([^"]+)"', content)
        for href in hrefs:
            if href.startswith("http") or href.startswith("mailto") or href.startswith("#"):
                continue
            target = os.path.join(base, href)
            assert os.path.isfile(target), f"Broken link {href} in {f}"


def test_readme_credits_asdale():
    """README must credit Asdale Dynamics, LLC."""
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
        content = f.read()
    assert "Asdale Dynamics, LLC" in content


def test_no_secrets():
    """No API keys, secrets, or personal data patterns in files."""
    patterns = [r"sk-[A-Za-z0-9]{20,}", r"AKIA[A-Z0-9]{16}", r"password\s*=\s*['\"]\S+", r"api[_-]?key\s*=\s*['\"]\S+"]
    all_files = glob.glob(os.path.join(ROOT, "**", "*"), recursive=True)
    for f in all_files:
        if not os.path.isfile(f):
            continue
        try:
            with open(f, encoding="utf-8", errors="ignore") as fh:
                content = fh.read()
        except Exception:
            continue
        for p in patterns:
            assert not re.search(p, content, re.IGNORECASE), f"Possible secret found in {f}"


def test_status_md_exists():
    """STATUS.md must exist and have content."""
    assert os.path.isfile(os.path.join(ROOT, "STATUS.md"))
    with open(os.path.join(ROOT, "STATUS.md"), encoding="utf-8") as f:
        assert len(f.read().strip()) > 0