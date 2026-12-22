# -*- coding: utf-8 -*-
"""Organizes the flat resume-kit output into numbered folders.

Layout:
  resume-kit/
    00-index.html          <- main page, first
    01-principles.html
    02-resources.html
    03-interview.html
    04-software/           (00-index.html = category page + role pages)
    05-data/
    06-infra/
    07-hardware/
    08-design/
    09-mgmt/
"""
import os, re, shutil

import tpl

CAT_ORDER = ["software", "data", "infra", "hardware", "design", "mgmt"]
CAT_DIR = {slug: "%02d-%s" % (i + 4, slug) for i, slug in enumerate(CAT_ORDER)}
ROOT_MAP = {
    "index.html": "00-index.html",
    "principles.html": "01-principles.html",
    "resources.html": "02-resources.html",
    "interview.html": "03-interview.html",
}

ROLE_CAT = {}  # role slug -> category slug (filled by organize())

# Top-level names the generator creates. publish() replaces only these.
OWNED = [*ROOT_MAP.values(), *CAT_DIR.values(), "index.html", "og.png"]

def new_path(name):
    """Map a flat filename to its organized relative path."""
    if name in ROOT_MAP:
        return ROOT_MAP[name]
    m = re.match(r"cat-(.+)\.html$", name)
    if m:
        return "%s/00-index.html" % CAT_DIR[m.group(1)]
    m = re.match(r"(resume|guide|portfolio)-(.+)\.html$", name)
    if m:
        return "%s/%s-%s.html" % (CAT_DIR[ROLE_CAT[m.group(2)]], m.group(1), m.group(2))
    raise ValueError("unknown flat file: " + name)

_HREF = re.compile(r"""href=(["'])([^"']+)\1""")

def _rewrite(html, dst_dir):
    def sub(mm):
        q, href = mm.group(1), mm.group(2)
        if not href or href.startswith(("http", "mailto", "tel", "#")):
            return mm.group(0)
        base, sep, anchor = href.partition("#")
        rel = os.path.relpath(new_path(base), dst_dir).replace(os.sep, "/")
        tail = ("#" + anchor) if sep else ""
        return "href=%s%s%s%s" % (q, rel, tail, q)
    return _HREF.sub(sub, html)

def publish(stage, out):
    """Move the generated site from stage into out. Other files in out are kept."""
    os.makedirs(out, exist_ok=True)
    for name in OWNED:
        dst = os.path.join(out, name)
        if os.path.isdir(dst):
            shutil.rmtree(dst)
        elif os.path.lexists(dst):
            os.remove(dst)
        src = os.path.join(stage, name)
        if os.path.exists(src):
            shutil.move(src, dst)

def organize(out, role_cat=None):
    """Arrange the flat pages in out, which must be build.py's temporary folder."""
    global ROLE_CAT
    if role_cat:
        ROLE_CAT = role_cat
    # 1) read the flat HTML files just written by build.py (ignore organized leftovers)
    flat = {}
    for fn in os.listdir(out):
        if fn.endswith(".html") and not fn[0].isdigit():
            flat[fn] = open(os.path.join(out, fn), encoding="utf-8").read()
    # 2) remove the flat files
    for fn in flat:
        os.remove(os.path.join(out, fn))
    # 3) write organized tree, root files first (00-index.html very first)
    written = []
    for name in sorted(flat, key=new_path):
        dst = new_path(name)
        dst_dir = os.path.dirname(dst) or "."
        os.makedirs(os.path.join(out, dst_dir), exist_ok=True)
        open(os.path.join(out, dst), "w", encoding="utf-8").write(_rewrite(flat[name], dst_dir))
        written.append(dst)
    # 4) web-server entry stub: / -> 00-index.html (keeps 00-index.html first in listings)
    stub = ('<!DOCTYPE html><html><head><meta charset="utf-8">'
            '<meta http-equiv="refresh" content="0; url=00-index.html">'
            '<title>Computer Engineering Resume Kit</title>'
            + tpl.social_tags("Computer Engineering Resume Kit",
                              "30 model resumes with build guides and portfolios, in English and Persian.")
            + '</head>'
            '<body><a href="00-index.html">Enter &#8594; Computer Engineering Resume Kit / '
            '&#1608;&#1585;&#1608;&#1583; &#1705;&#1575;&#1585;&#1582;&#1575;&#1606;&#1607; &#1585;&#1586;&#1608;&#1605;&#1607;</a></body></html>')
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(stub)
    written.append("index.html")
    return written
