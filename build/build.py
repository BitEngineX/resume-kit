# -*- coding: utf-8 -*-
"""Builds the bilingual resume kit: index + categories + per-role resume/guide/portfolio pages."""
import os, shutil, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tpl
from meta import CATS
import organize
from data_c1 import ROLES as R1
from data_c2 import ROLES as R2
from data_c3 import ROLES as R3
from data_c4 import ROLES as R4
from data_c5 import ROLES as R5
from data_c6 import ROLES as R6
import tr_c1, tr_c2, tr_c3, tr_c4, tr_c5, tr_c6

OUT = os.environ.get("RK_OUT") or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "resume-kit"))

TR = {}
for m in (tr_c1, tr_c2, tr_c3, tr_c4, tr_c5, tr_c6):
    TR.update(m.TR)

ALL = R1 + R2 + R3 + R4 + R5 + R6
BY_CAT = {c["slug"]: [r for r in ALL if r["cat"] == c["slug"]] for c in CATS}

def prep(r, tr):
    """Fill derived translation fields from originals (save duplication)."""
    r.setdefault("loc_fa", "لندن، بریتانیا")
    rf = tr["resume_fa"]
    # skills: FA labels + original items
    rf["skills"] = list(zip(rf["skills_fa"], [items for _, items in r["skills"]]))
    # exp: keep company/period from original, use FA title+bullets
    for i, e in enumerate(rf["exp"]):
        e.setdefault("c", r["exp"][i]["c"])
        e.setdefault("p", r["exp"][i]["p"])
        e.setdefault("l", "")
    # edu: keep school/period, FA degree/notes
    for i, ed in enumerate(rf.setdefault("edu", [])):
        if i < len(r["edu"]):
            ed.setdefault("s", r["edu"][i]["s"])
            ed.setdefault("p", r["edu"][i]["p"])
    G = tr["guide_en"]
    G.setdefault("books", r.get("books", []))
    return tr

def write_site(out):
    """Write every page into the empty folder out."""
    n = 0
    idx_cats = [dict(c, roles=BY_CAT[c["slug"]]) for c in CATS]
    for c in idx_cats:
        for r in c["roles"]:
            r["teaser_en"] = TR[r["slug"]].get("teaser_en", "")
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(tpl.render_index(idx_cats)); n += 1
    for c in CATS:
        cc = dict(c, roles=BY_CAT[c["slug"]])
        for r in cc["roles"]:
            r["teaser_en"] = TR[r["slug"]].get("teaser_en", "")
        open(os.path.join(out, f"cat-{c['slug']}.html"), "w", encoding="utf-8").write(tpl.render_category(cc)); n += 1
    for c in CATS:
        rs = BY_CAT[c["slug"]]
        for i, r0 in enumerate(rs):
            r = dict(r0)
            r["next"] = rs[(i + 1) % len(rs)]["slug"]
            tr = prep(r, TR[r["slug"]])
            open(os.path.join(out, f"resume-{r['slug']}.html"), "w", encoding="utf-8").write(tpl.render_resume(r, c, tr)); n += 1
            open(os.path.join(out, f"guide-{r['slug']}.html"), "w", encoding="utf-8").write(tpl.render_guide(r, c, tr)); n += 1
            open(os.path.join(out, f"portfolio-{r['slug']}.html"), "w", encoding="utf-8").write(tpl.render_portfolio(r, c, tr)); n += 1
    open(os.path.join(out, "principles.html"), "w", encoding="utf-8").write(tpl.render_principles()); n += 1
    open(os.path.join(out, "resources.html"), "w", encoding="utf-8").write(tpl.render_resources()); n += 1
    open(os.path.join(out, "interview.html"), "w", encoding="utf-8").write(tpl.render_interview()); n += 1
    written = organize.organize(out, {r["slug"]: r["cat"] for r in ALL})
    shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "og.png"),
                    os.path.join(out, "og.png"))
    print(f"OK: {n} pages written (organized: {len(written)} files)")
    slugs = [r["slug"] for r in ALL]
    assert len(slugs) == len(set(slugs)), "duplicate slugs!"
    missing = [s for s in slugs if s not in TR]
    assert not missing, f"missing translations: {missing}"
    print(f"roles: {len(ALL)} -> " + ", ".join(f"{c['slug']}={len(BY_CAT[c['slug']])}" for c in CATS))

def main():
    with tempfile.TemporaryDirectory() as stage:
        write_site(stage)
        organize.publish(stage, OUT)
    print(f"site is in {OUT}")

if __name__ == "__main__":
    main()
