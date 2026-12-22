# -*- coding: utf-8 -*-
"""Bilingual templates + shared text for the resume kit (FA/EN with topbar switcher)."""
import html as _h

def esc(s):
    return _h.escape(str(s), quote=True)

def bi(fa, en):
    """Bilingual block: FA (rtl) + EN (ltr)."""
    return f'<div class="b-fa" dir="rtl">{fa}</div><div class="b-en" dir="ltr">{en}</div>'

def bie(fa, en):
    """Bilingual inline."""
    return f'<span class="b-fa" dir="rtl">{fa}</span><span class="b-en" dir="ltr">{en}</span>'

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700&display=swap');
:root{
  --navy:#16324f; --navy2:#245074; --ink:#1d2a36; --muted:#5c6b7a;
  --line:#dbe3ea; --accent:#b07d2b; --accent2:#c9a227; --bg:#edf1f5;
  --good:#1e7a46; --warn:#b3541e; --chip:#eef3f8;
}
*{box-sizing:border-box;}
html{-webkit-text-size-adjust:100%;}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:'Vazirmatn','Tahoma','Segoe UI',Arial,sans-serif;line-height:1.9;}
html[lang="en"] body{font-family:'Segoe UI',Arial,sans-serif;line-height:1.6;}
html[lang="fa"] .b-en{display:none !important;}
html[lang="en"] .b-fa{display:none !important;}
a{color:var(--navy2);text-decoration:none;}
a:hover{text-decoration:underline;}
.wrap{max-width:960px;margin:26px auto;background:#fff;border-radius:12px;
  box-shadow:0 10px 34px rgba(18,42,68,.14);padding:42px 52px;}
.topbar{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;justify-content:space-between;
  border-bottom:2px solid var(--navy);padding-bottom:14px;margin-bottom:26px;}
.brand{font-weight:700;color:var(--navy);font-size:1.06rem;display:flex;align-items:center;gap:10px;}
.brand .logo{width:34px;height:34px;border-radius:8px;background:var(--navy);color:#fff;display:flex;
  align-items:center;justify-content:center;font-size:.85rem;font-weight:700;}
.topnav{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.88rem;align-items:center;}
.topnav a{color:var(--muted);font-weight:500;}
.topnav a:hover{color:var(--navy);}
.lang-btn{cursor:pointer;border:1.5px solid var(--navy);background:var(--navy);color:#fff;
  border-radius:8px;padding:5px 14px;font-size:.82rem;font-weight:700;font-family:inherit;}
.lang-btn:hover{background:var(--navy2);}
.crumbs{font-size:.85rem;color:var(--muted);margin-bottom:18px;}
.crumbs a{color:var(--navy2);}
h1{font-size:1.72rem;line-height:1.5;color:var(--navy);margin:.2em 0 .35em;}
h2{font-size:1.18rem;color:var(--navy);margin:1.8em 0 .7em;}
h3{font-size:1.02rem;color:var(--navy2);margin:1.3em 0 .5em;}
p{margin:.55em 0;}
ul{margin:.45em 0 .8em;padding-inline-start:1.35em;}
li{margin:.28em 0;}
.sect-title{font-size:.82rem;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);
  border-bottom:1.5px solid var(--line);padding-bottom:7px;margin-bottom:14px;font-weight:700;}
.muted{color:var(--muted);}
.small{font-size:.86rem;}
.tiny{font-size:.78rem;}
.hero{background:linear-gradient(135deg,var(--navy) 0%,var(--navy2) 100%);color:#fff;border-radius:12px;
  padding:34px 38px;margin:-6px 0 26px;}
.hero h1{color:#fff;margin:.1em 0 .3em;}
.hero p{color:#d7e4ef;margin:.35em 0;}
.hero .stat-strip{display:flex;flex-wrap:wrap;gap:12px;margin-top:18px;}
.hero .stat{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:9px;
  padding:9px 16px;font-size:.85rem;}
.hero .stat b{font-size:1.15rem;display:block;}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px;margin:18px 0;}
.card{border:1px solid var(--line);border-radius:11px;padding:18px 19px;background:#fff;
  transition:box-shadow .15s ease, transform .15s ease;}
.card:hover{box-shadow:0 8px 22px rgba(18,42,68,.12);transform:translateY(-2px);}
.card h3{margin:.15em 0 .4em;}
.card .card-links{display:flex;flex-wrap:wrap;gap:8px;margin-top:11px;}
.btn{display:inline-block;border-radius:8px;padding:6px 13px;font-size:.82rem;font-weight:600;
  border:1px solid var(--navy2);color:var(--navy2);background:#fff;}
.btn:hover{background:var(--navy2);color:#fff;text-decoration:none;}
.btn.primary{background:var(--navy);color:#fff;}
.btn.primary:hover{background:var(--navy2);}
.btn.gold{border-color:var(--accent);color:var(--accent);}
.btn.gold:hover{background:var(--accent);color:#fff;}
.chip{display:inline-block;background:var(--chip);color:var(--navy);border-radius:999px;
  padding:3px 11px;font-size:.78rem;margin:2px 3px 2px 0;font-weight:500;}
.callout{border-inline-start:4px solid var(--navy2);background:#f7f9fb;border-radius:8px;
  padding:14px 18px;margin:16px 0;}
.callout.tip{border-color:var(--good);}
.callout.warn{border-color:var(--warn);}
.callout.gold{border-color:var(--accent2);}
.callout .tag{font-weight:700;font-size:.83rem;color:var(--navy);}
table.simple{width:100%;border-collapse:collapse;margin:14px 0;font-size:.92rem;}
table.simple th,table.simple td{border:1px solid var(--line);padding:9px 12px;text-align:start;vertical-align:top;}
table.simple th{background:var(--chip);color:var(--navy);font-size:.85rem;}
.phase{border:1px solid var(--line);border-radius:11px;padding:18px 20px;margin:15px 0;background:#fff;}
.phase .ph-head{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:baseline;}
.phase .ph-name{font-weight:700;color:var(--navy);}
.phase .ph-dur{font-size:.8rem;background:var(--chip);border-radius:999px;padding:2px 11px;color:var(--navy2);font-weight:600;}
.check li{list-style:none;position:relative;padding-inline-start:1.7em;}
.check{padding-inline-start:.2em;}
.check li::before{content:"\\2713";position:absolute;inset-inline-start:0;color:var(--good);font-weight:700;}
.dont li{list-style:none;position:relative;padding-inline-start:1.7em;}
.dont{padding-inline-start:.2em;}
.dont li::before{content:"\\2715";position:absolute;inset-inline-start:0;color:var(--warn);font-weight:700;}
.star{border:1px solid var(--line);border-radius:11px;padding:16px 19px;margin:13px 0;background:#f7f9fb;}
.star .q{font-weight:700;color:var(--navy);}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px;}
@media (max-width:720px){.grid2{grid-template-columns:1fr;}.wrap{padding:26px 20px;margin:10px;}}
.divider{height:1px;background:var(--line);margin:26px 0;}
.role-switch{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0;}
.tagline{color:var(--muted);font-size:1.02rem;margin:.1em 0 .6em;}
/* ---------- resume (print friendly) ---------- */
.resume{border:1px solid var(--line);border-radius:10px;padding:38px 42px;background:#fff;}
.resume .b-en{direction:ltr;text-align:left;font-family:'Segoe UI',Arial,sans-serif;line-height:1.5;color:#222;}
.resume .b-fa{direction:rtl;text-align:right;line-height:1.9;}
.resume h1.rname{font-size:1.55rem;letter-spacing:.02em;margin:0;color:#12263a;}
.resume .b-en h1.rname{text-transform:uppercase;}
.resume .r-title{font-size:1.02rem;color:#35506b;font-weight:600;margin:2px 0 6px;}
.resume .r-contact{font-size:.82rem;color:#4b5c6d;margin:2px 0 4px;}
.resume .r-contact a{color:#2c5580;}
.resume .r-sect{margin-top:20px;}
.resume .r-sect h2{font-size:.78rem;letter-spacing:.16em;text-transform:uppercase;color:#b07d2b;
  border-bottom:1.4px solid #cfd8e0;padding-bottom:5px;margin:0 0 10px;}
.resume .r-summary{font-size:.92rem;color:#2a3b4c;}
.resume .r-job{margin:13px 0 4px;}
.resume .r-job-head{display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 12px;}
.resume .r-job-title{font-weight:700;font-size:.97rem;color:#12263a;}
.resume .r-job-meta{font-size:.84rem;color:#4b5c6d;}
.resume .r-job-dates{font-size:.82rem;color:#5c6b7a;white-space:nowrap;}
.resume ul{margin:5px 0 2px;padding-inline-start:1.15em;}
.resume li{margin:3px 0;font-size:.895rem;color:#2a3b4c;}
.resume li::marker{color:#b07d2b;}
.resume .r-skills-row{margin:5px 0;font-size:.875rem;}
.resume .r-skills-row b{color:#12263a;}
.resume .r-proj{margin:8px 0;font-size:.885rem;}
.resume .r-proj b{color:#12263a;}
.resume .r-note{font-size:.84rem;}
@media print{
  body{background:#fff;}
  .wrap{box-shadow:none;margin:0;padding:0;max-width:none;}
  .topbar,.footer,.noprint{display:none !important;}
  .resume{border:none;border-radius:0;padding:0;}
  a{color:#222;}
  .resume .r-sect{break-inside:avoid;}
  .r-job{break-inside:avoid;}
}
.footer{max-width:960px;margin:8px auto 34px;padding:0 22px;color:var(--muted);font-size:.82rem;}
.footer .f-links{display:flex;flex-wrap:wrap;gap:8px 16px;margin-bottom:6px;}
.avatar{width:74px;height:74px;border-radius:50%;background:var(--navy);color:#fff;display:flex;
  align-items:center;justify-content:center;font-size:1.5rem;font-weight:700;}
.profile-head{display:flex;gap:18px;align-items:center;flex-wrap:wrap;}
.sim-badge{display:inline-block;background:#fff4dd;color:#8a5a12;border:1px solid #e3c98a;
  border-radius:8px;padding:6px 12px;font-size:.8rem;font-weight:600;}
.repo{border:1px solid var(--line);border-radius:11px;margin:18px 0;overflow:hidden;}
.repo .repo-head{background:#f7f9fb;border-bottom:1px solid var(--line);padding:14px 19px;}
.repo .repo-head b{font-size:1.02rem;color:var(--navy2);}
.repo .repo-body{padding:17px 20px;}
.repo .repo-foot{border-top:1px dashed var(--line);padding:12px 20px;background:#fcfdfe;}
.star-strip{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 2px;}
.stat-mini{background:var(--chip);border-radius:8px;padding:5px 12px;font-size:.78rem;color:var(--navy);}
.footer-nav{display:flex;flex-wrap:wrap;gap:10px;margin:26px 0 6px;}
.qa{margin:11px 0;}
.qa .a{color:#33475b;}
.fit-box{border:1.5px solid var(--accent2);border-radius:11px;padding:18px 20px;margin:18px 0;background:#fffdf5;}
.fit-box .tag{font-weight:700;color:#8a5a12;}
"""

JS = """
(function(){
  var lang = localStorage.getItem('rk-lang');
  if(lang !== 'en' && lang !== 'fa'){ lang = 'en'; }
  function setLang(l){
    document.documentElement.lang = l;
    document.documentElement.dir = (l === 'fa') ? 'rtl' : 'ltr';
    localStorage.setItem('rk-lang', l);
    var b = document.getElementById('langbtn');
    if(b){ b.textContent = (l === 'fa') ? 'English' : '\\u0641\\u0627\\u0631\\u0633\\u06CC'; }
  }
  window.toggleLang = function(){
    setLang(document.documentElement.lang === 'fa' ? 'en' : 'fa');
  };
  setLang(lang);
})();
"""

FOOTER = """<div class="footer">
  <div class="f-links">
    <a href="index.html">&#127968; <span class="b-fa">خانه</span><span class="b-en">Home</span></a>
    <a href="principles.html"><span class="b-fa">اصول علمی</span><span class="b-en">Science</span></a>
    <a href="resources.html"><span class="b-fa">منابع یادگیری</span><span class="b-en">Resources</span></a>
    <a href="interview.html"><span class="b-fa">آمادگی مصاحبه</span><span class="b-en">Interviews</span></a>
  </div>
  <div><span class="b-fa">مجموعه رزومه مهندسی کامپیوتر &mdash; ساخته‌شده بر اساس پژوهش‌های معتبر استخدام. تمام پرسوناها، شرکت‌ها و آمار تخیلی و آموزشی‌اند.</span>
  <span class="b-en">Computer Engineering Resume Kit &mdash; built on reputable hiring research. All personas, companies and stats are fictional and educational.</span></div>
</div>"""

SITE_URL = "https://bitenginex.github.io/resume-kit/"

def social_tags(title, description):
    """Link preview tags (Open Graph and Twitter card)."""
    return (f'<meta property="og:type" content="website">\n'
            f'<meta property="og:title" content="{esc(title)}">\n'
            f'<meta property="og:description" content="{esc(description)}">\n'
            f'<meta property="og:image" content="{SITE_URL}og.png">\n'
            '<meta property="og:image:width" content="1200">\n'
            '<meta property="og:image:height" content="630">\n'
            '<meta name="twitter:card" content="summary_large_image">')

def shell(title_fa, title_en, body, desc_fa="", desc_en="", footer=True):
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title_en)} | {esc(title_fa)}</title>
<meta name="description" content="{esc(desc_en)} {esc(desc_fa)}">
{social_tags(f"{title_en} | {title_fa}", f"{desc_en} {desc_fa}".strip())}
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
{body}
</div>
{FOOTER if footer else ''}
<script>{JS}</script>
</body>
</html>"""

def topbar():
    return """<div class="topbar">
  <div class="brand"><span class="logo">CV</span><span class="b-fa">کارخانه رزومه مهندسی کامپیوتر</span><span class="b-en">Computer Engineering Resume Kit</span></div>
  <div class="topnav">
    <a href="index.html"><span class="b-fa">خانه</span><span class="b-en">Home</span></a>
    <a href="principles.html"><span class="b-fa">اصول علمی</span><span class="b-en">Science</span></a>
    <a href="resources.html"><span class="b-fa">منابع</span><span class="b-en">Resources</span></a>
    <a href="interview.html"><span class="b-fa">مصاحبه</span><span class="b-en">Interviews</span></a>
    <button id="langbtn" class="lang-btn" onclick="toggleLang()">&#1601;&#1575;&#1585;&#1587;&#1740;</button>
  </div>
</div>"""

# ============================ INDEX ============================
def render_index(cats):
    cards = ""
    for c in cats:
        roles_fa = "".join(f'<li><a href="resume-{r["slug"]}.html">{esc(r["tfa"])}</a></li>' for r in c["roles"])
        roles_en = "".join(f'<li><a href="resume-{r["slug"]}.html">{esc(r["ten"])}</a></li>' for r in c["roles"])
        cards += f"""<div class="card">
  <div style="font-size:1.5rem;">{c['icon']}</div>
  <h3>{esc(c['name_fa'])} / {esc(c['name_en'])}</h3>
  <div class="b-fa" dir="rtl"><p class="small">{c['desc_fa']}</p><ul class="small">{roles_fa}</ul></div>
  <div class="b-en" dir="ltr"><p class="small">{c['desc_en']}</p><ul class="small">{roles_en}</ul></div>
  <div class="card-links">
    <a class="btn" href="cat-{c['slug']}.html"><span class="b-fa">ورود به دسته &larr;</span><span class="b-en">Explore track &rarr;</span></a>
    <a class="btn gold" href="cat-{c['slug']}.html#choose"><span class="b-fa">راهنمای انتخاب</span><span class="b-en">How to choose</span></a>
  </div>
</div>"""
    body = topbar() + f"""
<div class="hero">
  <div class="b-fa" dir="rtl">
    <h1>۳۰ رزومه حرفه‌ای مهندسی کامپیوتر<br>الگویی برای ساختن آینده شغلی</h1>
    <p>برای هر مسیر شغلی، یک <b>رزومه الگو</b>، یک <b>راهنمای مفصل ساخت</b> و یک <b>صفحه نمونه‌کار</b> آماده است. همه صفحات دوزبانه‌اند (فارسی/انگلیسی) و از بالای صفحه می‌توانید زبان را عوض کنید.</p>
  </div>
  <div class="b-en" dir="ltr">
    <h1>30 Professional Computer Engineering Resumes<br>A Blueprint for Your Career</h1>
    <p>For every career path: a <b>target resume</b>, a <b>detailed build guide</b>, and a <b>portfolio page</b>. Every page is bilingual (English/Persian) &mdash; switch language from the top bar.</p>
  </div>
  <div class="stat-strip">
    <div class="stat"><b>30</b> <span class="b-fa">رزومه هدف</span><span class="b-en">target resumes</span></div>
    <div class="stat"><b>30</b> <span class="b-fa">راهنمای ساخت</span><span class="b-en">build guides</span></div>
    <div class="stat"><b>60+</b> <span class="b-fa">پروژه نمونه‌کار</span><span class="b-en">portfolio projects</span></div>
    <div class="stat"><b>6</b> <span class="b-fa">گرایش شغلی</span><span class="b-en">career tracks</span></div>
    <div class="stat"><b>100%</b> <span class="b-fa">مبتنی بر منابع معتبر</span><span class="b-en">research-backed</span></div>
  </div>
</div>

<div class="b-fa" dir="rtl">
<h2>&#129517; راهنمای انتخاب گرایش — از کجا شروع کنم؟</h2>
<p>اگر هنوز نمی‌دانید کدام مسیر را انتخاب کنید، از <a href="resources.html#choose">راهنمای جامع انتخاب مسیر</a> شروع کنید، و سپس در صفحه هر دسته، بخش «<b>راهنمای انتخاب گرایش</b>» را بخوانید: این شغل واقعاً چیست، چه کسی در آن موفق می‌شود، چطور در ۳۰ روز آزمایشش کنید، و واقعیت بازار کار.</p>
<h2>&#128218; چطور از این مجموعه استفاده کنیم؟</h2>
<div class="grid2">
  <div class="callout tip"><div class="tag">گام ۱ — مسیرت را انتخاب کن</div>
  <p class="small">از ۶ گرایش زیر یکی را انتخاب کن. بخش «راهنمای انتخاب» هر دسته دقیقاً برای همین تصمیم نوشته شده.</p></div>
  <div class="callout tip"><div class="tag">گام ۲ — رزومه الگو را ببین</div>
  <p class="small">رزومه همان نقش را باز کن. این «تصویر هدف» توست؛ قرار نیست امروز واقعی باشد، قرار است <b>ساخته شود</b>.</p></div>
  <div class="callout tip"><div class="tag">گام ۳ — راهنما را مو‌به‌مو اجرا کن</div>
  <p class="small">راهنمای همان صفحه، نقشه راه یادگیری، دستور ساخت پروژه‌ها و داستان‌های مصاحبه را دارد. طبق آن تمرین کن.</p></div>
  <div class="callout tip"><div class="tag">گام ۴ — نمونه‌کار بساز، نه ادعا</div>
  <p class="small">پژوهش‌های استخدام، روش‌های مرتبط با خود شغل (مصاحبهٔ ساختاریافته، کار عملی) را از سابقه و مدرک دقیق‌تر می‌دانند. صفحات پروژه نشان می‌دهند چه بسازی تا برای آن‌ها آماده شوی.</p></div>
</div>
</div>

<div class="b-en" dir="ltr">
<h2>&#129517; Choosing a Track &mdash; Where Do I Start?</h2>
<p>If you are unsure which path fits you, start with the <a href="resources.html#choose">comprehensive choosing guide</a>, then read the &ldquo;<b>Choosing this track</b>&rdquo; section on each category page: what the job really is, who thrives in it, how to test-drive it in 30 days, and the market reality.</p>
<h2>&#128218; How to Use This Kit</h2>
<div class="grid2">
  <div class="callout tip"><div class="tag">Step 1 &mdash; Choose your track</div>
  <p class="small">Pick one of the 6 tracks below. The &ldquo;How to choose&rdquo; section of each page exists for exactly this decision.</p></div>
  <div class="callout tip"><div class="tag">Step 2 &mdash; Open the target resume</div>
  <p class="small">This is a picture of your future self &mdash; not today&rsquo;s truth. It is meant to be <b>built</b>, not copied.</p></div>
  <div class="callout tip"><div class="tag">Step 3 &mdash; Follow the build guide</div>
  <p class="small">The guide contains the learning roadmap, project build instructions and interview stories. Practice accordingly.</p></div>
  <div class="callout tip"><div class="tag">Step 4 &mdash; Build proof, not claims</div>
  <p class="small">Hiring research rates job-related methods (structured interviews, hands-on tasks) above experience or degrees. The project pages show what to build so you are ready for them.</p></div>
</div>
</div>

<h2><span class="b-fa">&#129517; گرایش‌های شغلی</span><span class="b-en">&#129517; Career Tracks</span></h2>
<div class="cards">{cards}</div>

<div class="b-fa" dir="rtl">
<h2>&#9889; این رزومه‌ها چطور نوشته شده‌اند</h2>
<ul>
  <li><b>۷.۴ ثانیه فرصت اول</b> — چیدمان ساده، عناوین بولد، خلاصه بالای صفحه (مطالعه ردیابی چشمی Ladders)</li>
  <li><b>فرمول X&ndash;Y&ndash;Z</b> — هر بولت: دستاورد + مقایسه + روش، با عدد (لازلو باک، <i>Work Rules!</i>)</li>
  <li><b>شواهد به‌جای ادعا</b>: پروژهٔ واقعی برای مصاحبهٔ ساختاریافته و کار عملی حرف برای گفتن می‌دهد (<a href="principles.html">اصول علمی</a>)</li>
  <li><b>سفارشی‌سازی</b> — تطابق با کلمات هر آگهی (گزارش HBS/Accenture)</li>
  <li><b>دو زبانه</b> — رزومه به انگلیسی (بازار کار) + راهنما به فارسی، و برعکس؛ با یک کلیک</li>
</ul>
<div class="callout gold"><div class="tag">&#128161; یادآوری مهم</div>
<p class="small">هیچ رزومه‌ای تضمینی نیست. تنها خط قرمز: <b>هرگز دروغ ننویس</b>.</p></div>
</div>

<div class="b-en" dir="ltr">
<h2>&#9889; How These Resumes Are Written</h2>
<ul>
  <li><b>The 7.4-second first impression</b> &mdash; simple layout, bold titles, summary at top (Ladders eye-tracking study)</li>
  <li><b>The X&ndash;Y&ndash;Z formula</b> &mdash; every bullet: accomplishment + comparison + method, with numbers (Laszlo Bock, <i>Work Rules!</i>)</li>
  <li><b>Evidence over claims</b>: real projects give you something concrete to show in structured interviews and hands-on tasks (<a href="principles.html">The Science</a>)</li>
  <li><b>Tailoring</b> &mdash; mirror each job posting&rsquo;s language (HBS/Accenture report)</li>
  <li><b>Bilingual</b> &mdash; resumes in English (job market) + guides in Farsi, and vice versa; one click</li>
</ul>
<div class="callout gold"><div class="tag">&#128161; Important reminder</div>
<p class="small">No resume is guaranteed to work. One red line: <b>never lie</b>.</p></div>
</div>
"""
    return shell("کارخانه رزومه مهندسی کامپیوتر", "Computer Engineering Resume Kit", body,
                 "۳۰ رزومه حرفه‌ای، راهنمای ساخت و نمونه‌کار", "30 professional resumes, build guides and portfolios")

# ============================ CATEGORY ============================
def render_category(cat):
    cards = ""
    for r in cat["roles"]:
        cards += f"""<div class="card">
  <h3>{esc(r['tfa'])} / {esc(r['ten'])}</h3>
  <div class="b-fa" dir="rtl"><p class="small">{esc(r.get('teaser',''))}</p></div>
  <div class="b-en" dir="ltr"><p class="small">{esc(r.get('teaser_en',''))}</p></div>
  <div class="card-links">
    <a class="btn primary" href="resume-{r['slug']}.html"><span class="b-fa">رزومه</span><span class="b-en">Resume</span></a>
    <a class="btn gold" href="guide-{r['slug']}.html"><span class="b-fa">راهنمای ساخت</span><span class="b-en">Build guide</span></a>
    <a class="btn" href="portfolio-{r['slug']}.html"><span class="b-fa">نمونه‌کار</span><span class="b-en">Portfolio</span></a>
  </div>
</div>"""
    ladder_fa = "".join(f"<li>{x}</li>" for x in cat["ladder_fa"])
    ladder_en = "".join(f"<li>{x}</li>" for x in cat["ladder_en"])
    ch = cat["choose"]
    body = topbar() + f"""
<div class="crumbs"><a href="index.html"><span class="b-fa">خانه</span><span class="b-en">Home</span></a> &rsaquo; {esc(cat['name_fa'])} / {esc(cat['name_en'])}</div>
<h1>{cat['icon']} {esc(cat['name_fa'])} / {esc(cat['name_en'])}</h1>
<div class="b-fa" dir="rtl"><p class="tagline">{cat['desc_fa']}</p></div>
<div class="b-en" dir="ltr"><p class="tagline">{cat['desc_en']}</p></div>

<div class="callout"><div class="tag"><span class="b-fa">&#128200; مسیر پیشرفت شغلی</span><span class="b-en">&#128200; Career ladder</span></div>
<div class="b-fa" dir="rtl"><ul class="small">{ladder_fa}</ul></div>
<div class="b-en" dir="ltr"><ul class="small">{ladder_en}</ul></div></div>

<div class="fit-box" id="choose">
  <div class="b-fa" dir="rtl">
    <div class="tag">&#129517; راهنمای انتخاب گرایش: آیا {esc(cat['name_fa'])} برای شماست؟</div>
    <h3>این گرایش واقعاً چیست؟</h3><p class="small">{ch['what_fa']}</p>
    <h3>یک روز کاری معمولی</h3><p class="small">{ch['day_fa']}</p>
    <h3>چه کسی در آن موفق می‌شود؟</h3><p class="small">{ch['who_fa']}</p>
    <h3>مهارت‌ها و ذهنیت لازم</h3><p class="small">{ch['skills_fa']}</p>
    <h3>در ۳۰ روز آزمایشش کن</h3><p class="small">{ch['test_fa']}</p>
    <h3>واقعیت بازار کار</h3><p class="small">{ch['market_fa']}</p>
    <h3>نشانه‌های اینکه این مسیر برای تو نیست</h3><p class="small">{ch['no_fa']}</p>
  </div>
  <div class="b-en" dir="ltr">
    <div class="tag">&#129517; Choosing this track: is {esc(cat['name_en'])} for you?</div>
    <h3>What is this track, really?</h3><p class="small">{ch['what_en']}</p>
    <h3>A typical day</h3><p class="small">{ch['day_en']}</p>
    <h3>Who thrives here?</h3><p class="small">{ch['who_en']}</p>
    <h3>Skills &amp; mindset required</h3><p class="small">{ch['skills_en']}</p>
    <h3>Test-drive it in 30 days</h3><p class="small">{ch['test_en']}</p>
    <h3>Market reality</h3><p class="small">{ch['market_en']}</p>
    <h3>Signs this track is NOT for you</h3><p class="small">{ch['no_en']}</p>
  </div>
</div>

<h2><span class="b-fa">رزومه‌های این گرایش</span><span class="b-en">Resumes in this track</span></h2>
<div class="cards">{cards}</div>
<div class="footer-nav">
  <a class="btn" href="index.html"><span class="b-fa">&larr; بازگشت به خانه</span><span class="b-en">&larr; Back home</span></a>
  <a class="btn" href="principles.html"><span class="b-fa">اصول علمی</span><span class="b-en">The science</span></a>
  <a class="btn" href="interview.html"><span class="b-fa">آمادگی مصاحبه</span><span class="b-en">Interview prep</span></a>
</div>
"""
    return shell(cat["name_fa"], cat["name_en"], body, cat["desc_fa"], cat["desc_en"])

# ============================ RESUME ============================
def _resume_block(r, tr, fa):
    """Render one language version of the resume body. fa=True for Persian."""
    if fa:
        T = tr["resume_fa"]
        name, loc = r["name"], r["loc_fa"]
        headline = T["headline"]; title = r["tfa"]
        contact = f'{loc} &nbsp;|&nbsp; {esc(r["phone"])} &nbsp;|&nbsp; <a href="mailto:{esc(r["email"])}">{esc(r["email"])}</a> &nbsp;|&nbsp; <a href="portfolio-{r["slug"]}.html">صفحه نمونه‌کار</a>'
        S = {'sum':'خلاصه حرفه‌ای','sk':'مهارت‌های کلیدی','exp':'سوابق شغلی','proj':'پروژه‌های منتخب','edu':'تحصیلات','cert':'گواهی‌نامه‌ها','add':'سایر'}
    else:
        T = None
        name, loc = r["name"], r["loc"]
        headline = r["headline"]; title = r["ten"]
        contact = f'{loc} &nbsp;|&nbsp; {esc(r["phone"])} &nbsp;|&nbsp; <a href="mailto:{esc(r["email"])}">{esc(r["email"])}</a> &nbsp;|&nbsp; <a href="{esc(r["linkedin"])}">{esc(r["linkedin"].replace("https://",""))}</a> &nbsp;|&nbsp; <a href="portfolio-{r["slug"]}.html">Portfolio</a>'
        S = {'sum':'Professional Summary','sk':'Core Skills','exp':'Professional Experience','proj':'Selected Projects','edu':'Education','cert':'Certifications','add':'Additional'}
    out = f'<h1 class="rname">{esc(name)}</h1><div class="r-title">{headline}</div><div class="r-contact">{contact}</div>'
    out += f'<div class="r-sect"><h2>{S["sum"]}</h2><div class="r-summary">{"<p>"+T["summary"]+"</p>" if fa else r["summary"]}</div></div>'
    skills = ""
    src = T["skills"] if fa else r["skills"]
    for grp, items in src:
        skills += f'<div class="r-skills-row"><b>{grp}:</b> ' + " &middot; ".join(items) + "</div>"
    out += f'<div class="r-sect"><h2>{S["sk"]}</h2>{skills}</div>'
    exp = ""
    src = T["exp"] if fa else r["exp"]
    for e in src:
        bl = "".join(f"<li>{b}</li>" for b in e["b"])
        exp += f"""<div class="r-job"><div class="r-job-head">
    <div><span class="r-job-title">{e['t']}</span><span class="r-job-meta"> &mdash; {e.get('c','')}{','+esc(e['l']) if e.get('l') and not fa else ''}</span></div>
    <div class="r-job-dates">{e.get('p', r['exp'][0]['p'])}</div></div><ul>{bl}</ul></div>"""
    out += f'<div class="r-sect"><h2>{S["exp"]}</h2>{exp}</div>'
    projs = ""
    src = T["projbrief"] if fa else r.get("projbrief", [])
    for p in src:
        projs += f'<div class="r-proj"><b>{p["n"]}</b> &mdash; {p["d"]}</div>'
    out += f'<div class="r-sect"><h2>{S["proj"]}</h2>{projs}</div>'
    edu = ""
    src = T["edu"] if fa else r["edu"]
    for ed in src:
        note = f' &mdash; {ed["n"]}' if ed.get("n") else ""
        edu += f'<div class="r-proj"><b>{ed["d"]}</b>, {ed["s"]} <span class="muted">({ed["p"]})</span>{note}</div>'
    out += f'<div class="r-sect"><h2>{S["edu"]}</h2>{edu}</div>'
    certs = " &middot; ".join(r["certs"]) if r["certs"] else "—"
    out += f'<div class="r-sect"><h2>{S["cert"]}</h2><div class="r-note">{certs}</div></div>'
    return out

def render_resume(r, cat, tr):
    fit_fa, fit_en = tr["fit"]
    body = topbar() + f"""
<div class="crumbs noprint"><a href="index.html"><span class="b-fa">خانه</span><span class="b-en">Home</span></a> &rsaquo;
<a href="cat-{cat['slug']}.html">{esc(cat['name_fa'])} / {esc(cat['name_en'])}</a> &rsaquo;
<span class="b-fa">رزومه {esc(r['tfa'])}</span><span class="b-en">Resume: {esc(r['ten'])}</span></div>
<div class="noprint" style="display:flex;flex-wrap:wrap;gap:9px;align-items:center;justify-content:space-between;margin-bottom:14px;">
  <div class="role-switch">
    <a class="btn gold" href="guide-{r['slug']}.html"><span class="b-fa">&#128218; راهنمای صاحب رزومه</span><span class="b-en">&#128218; Owner&rsquo;s build guide</span></a>
    <a class="btn" href="portfolio-{r['slug']}.html"><span class="b-fa">&#128200; صفحه نمونه‌کار</span><span class="b-en">&#128200; Portfolio page</span></a>
    <a class="btn" href="cat-{cat['slug']}.html"><span class="b-fa">گرایش‌های دیگر</span><span class="b-en">Other roles in track</span></a>
  </div>
  <div class="tiny muted"><span class="b-fa">خروجی PDF: کلیدهای Ctrl+P سپس «Save as PDF»</span><span class="b-en">PDF: press Ctrl+P then &ldquo;Save as PDF&rdquo;</span></div>
</div>

<div class="fit-box noprint">
  <div class="b-fa" dir="rtl"><div class="tag">&#129517; این رزومه برای چه کسی مناسب است؟</div><p class="small">{fit_fa}</p></div>
  <div class="b-en" dir="ltr"><div class="tag">&#129517; Who should aim for this resume?</div><p class="small">{fit_en}</p></div>
</div>

<div class="resume">
  <div class="b-fa" dir="rtl">{_resume_block(r, tr, fa=True)}</div>
  <div class="b-en" dir="ltr">{_resume_block(r, tr, fa=False)}</div>
</div>

<div class="callout warn noprint">
  <div class="b-fa" dir="rtl"><div class="tag">&#9888; برای صاحب رزومه</div>
  <p class="small">این رزومه یک <b>الگوی هدف</b> است؛ پرسونا، شرکت‌ها و اعداد آن تخیلی‌اند. قرار نیست کپی و ارسال شود!
  راهنمای کنار دستی (<a href="guide-{r['slug']}.html">راهنمای ساخت</a>) دقیقاً توضیح می‌دهد چطور هر خط را با تلاش واقعی بسازید &mdash; بدون دروغ.</p></div>
  <div class="b-en" dir="ltr"><div class="tag">&#9888; For the resume owner</div>
  <p class="small">This is a <b>target template</b>; the persona, companies and numbers are fictional. Do not copy-send it!
  The <a href="guide-{r['slug']}.html">build guide</a> explains exactly how to earn every line through real work &mdash; without lying.</p></div>
</div>

<div class="footer-nav noprint">
  <a class="btn primary" href="guide-{r['slug']}.html"><span class="b-fa">قدم بعدی: راهنمای ساخت</span><span class="b-en">Next: the build guide</span></a>
  <a class="btn" href="portfolio-{r['slug']}.html"><span class="b-fa">نمونه‌کارها</span><span class="b-en">Portfolio</span></a>
  <a class="btn" href="resume-{r.get('next','backend')}.html"><span class="b-fa">رزومه بعدی &larr;</span><span class="b-en">Next resume &rarr;</span></a>
</div>
"""
    return shell(f"رزومه — {r['name']} | {r['tfa']}", f"Resume — {r['name']} | {r['ten']}", body,
                 f"رزومه الگو برای {r['tfa']}", f"Resume template for {r['ten']}")

# ============================ GUIDE ============================
def render_guide(r, cat, tr):
    G = tr["guide_en"]; fit_fa, fit_en = tr["fit"]

    def path_html(path):
        s = ""
        for ph in path:
            items = "".join(f"<li>{i}</li>" for i in ph["items"])
            s += f'<div class="phase"><div class="ph-head"><span class="ph-name">{ph["phase"]}</span><span class="ph-dur">{ph["dur"]}</span></div><ul class="small">{items}</ul></div>'
        return s

    def build_html(b):
        s = ""
        for pname, steps in b.items():
            st = "".join(f"<li>{x}</li>" for x in steps)
            s += f'<h3>&#128736; {pname}</h3><ul class="small">{st}</ul>'
        return s

    def stars_html(st):
        s = ""
        for x in st:
            s += f'<div class="star"><div class="q">&#10067; {x["q"]}</div><div class="a small">{x["a"]}</div></div>'
        return s

    fa = lambda lst, cls="small": f'<ul class="{cls}">' + "".join(f"<li>{x}</li>" for x in lst) + "</ul>"
    rpath_f, rpath_e = r["path"], G["path"]
    rbuild_f, rbuild_e = r.get("build", {}), G["build"]
    rstars_f, rstars_e = r.get("stars", []), G["stars"]

    body = topbar() + f"""
<div class="crumbs"><a href="index.html"><span class="b-fa">خانه</span><span class="b-en">Home</span></a> &rsaquo;
<a href="cat-{cat['slug']}.html">{esc(cat['name_fa'])} / {esc(cat['name_en'])}</a> &rsaquo;
<span class="b-fa">راهنمای ساخت {esc(r['tfa'])}</span><span class="b-en">Build guide: {esc(r['ten'])}</span></div>

<h1><span class="b-fa">&#128218; راهنمای صاحب رزومه: {esc(r['tfa'])}</span><span class="b-en">&#128218; Owner&rsquo;s Build Guide: {esc(r['ten'])}</span></h1>
<p class="tagline">
  <span class="b-fa">الگوی شما: <b>{esc(r['name'])}</b> &mdash; {esc(r['ten'])}</span>
  <span class="b-en">Your model persona: <b>{esc(r['name'])}</b> &mdash; {esc(r['tfa'])}</span>
  &nbsp;<a class="btn primary" href="resume-{r['slug']}.html"><span class="b-fa">رزومه الگو</span><span class="b-en">Target resume</span></a>
  <a class="btn" href="portfolio-{r['slug']}.html"><span class="b-fa">نمونه‌کار</span><span class="b-en">Portfolio</span></a>
</p>

<div class="callout gold">
  <div class="b-fa" dir="rtl"><div class="tag">&#127919; فلسفه این راهنما</div>
  <p class="small">این رزومه «عکسی از آینده» است. تو قرار نیست امروز صاحبش باشی؛ قرار است <b>۶ تا ۱۲ ماه</b> طبق همین راهنما تمرین کنی،
  پروژه بسازی و سپس با صداقت کامل، همین رزومه را با دستاوردهای <b>واقعی خودت</b> پر کنی. آمار و اسامی تخیلی‌اند؛ <b>مسیر</b> واقعی است.</p></div>
  <div class="b-en" dir="ltr"><div class="tag">&#127919; The philosophy of this guide</div>
  <p class="small">This resume is a photo of your future self. You are not supposed to own it today &mdash; you are supposed to spend <b>6&ndash;12 months</b> practicing,
  building projects, and then filling these lines with your <b>real achievements</b>, honestly. Names and stats are fictional; the <b>path</b> is real.</p></div>
</div>

<div class="fit-box">
  <div class="b-fa" dir="rtl"><div class="tag">&#129517; آیا این مسیر برای توست؟</div><p class="small">{fit_fa}</p></div>
  <div class="b-en" dir="ltr"><div class="tag">&#129517; Is this path for you?</div><p class="small">{fit_en}</p></div>
</div>

<h2><span class="b-fa">&#128161; چرا رزومه الگو این‌طور نوشته شده؟</span><span class="b-en">&#128161; Why is the target resume written this way?</span></h2>
<div class="b-fa" dir="rtl">{fa(r.get('whys', []))}
<div class="callout"><div class="tag">اصول ثابت در همه رزومه‌های این مجموعه</div>
{fa(['<b>فرمول X&ndash;Y&ndash;Z</b> (باق): هر بولت = دستاورد + مقایسه + روش، با عدد.',
 '<b>قانون ۷.۴ ثانیه</b> (Ladders): خلاصه بالای صفحه، عناوین بولد، چیدمان تمیز.',
 '<b>بدون صفت توخالی</b> (HBR): به‌جای «نتیجه‌گرا»، مثال و عدد بیاور.',
 '<b>شواهد نه ادعا</b>: پروژه‌های واقعی‌ای داشته باش که بتوانی درباره‌شان به پرسش‌های دقیق جواب بدهی.',
 '<b>سفارشی‌سازی برای هر آگهی</b> (HBS ۲۰۲۱): کلمات کلیدی آگهی را بازتاب بده.'])}</div></div>
<div class="b-en" dir="ltr">{fa(G["whys"])}
<div class="callout"><div class="tag">Standards used in every resume of this kit</div>
{fa(['<b>The X&ndash;Y&ndash;Z formula</b> (Bock): every bullet = accomplishment + comparison + method, with numbers.',
 '<b>The 7.4-second rule</b> (Ladders): summary on top, bold titles, clean layout.',
 '<b>No hollow adjectives</b> (HBR): show examples and numbers instead of &ldquo;results-driven&rdquo;.',
 '<b>Evidence over claims</b>: have real projects you can answer detailed questions about.',
 '<b>Tailor per posting</b> (HBS 2021): mirror each job ad&rsquo;s keywords.'])}</div></div>

<h2><span class="b-fa">&#127758; داستان این پرسونا (الگوی مسیر)</span><span class="b-en">&#127758; The persona&rsquo;s story (path model)</span></h2>
<div class="b-fa" dir="rtl"><p class="small">{r['story']}</p></div>
<div class="b-en" dir="ltr"><p class="small">{G['story']}</p></div>

<h2><span class="b-fa">&#128694; نقشه راه یادگیری</span><span class="b-en">&#128694; Learning roadmap</span></h2>
<div class="b-fa" dir="rtl"><p class="small muted">زمان‌ها تخمینی‌اند؛ مهم‌ترین قانون: <b>تمرین عمدی</b> (Cal Newport) — هر روز کمی فراتر از توان فعلی.</p>{path_html(rpath_f)}</div>
<div class="b-en" dir="ltr"><p class="small muted">Times are estimates; the key rule: <b>deliberate practice</b> (Cal Newport) &mdash; stretch slightly beyond your current ability every day.</p>{path_html(rpath_e)}</div>

<h2><span class="b-fa">&#128295; ساخت پروژه‌های نمونه‌کار</span><span class="b-en">&#128295; Building the portfolio projects</span></h2>
<div class="b-fa" dir="rtl"><p class="small">این پروژه‌ها همان‌هایی‌اند که در <a href="portfolio-{r['slug']}.html">صفحه نمونه‌کار</a> می‌بینی. بسازشان، مستند کن، روی GitHub واقعی‌ات منتشر کن:</p>{build_html(rbuild_f)}</div>
<div class="b-en" dir="ltr"><p class="small">These are the projects on your <a href="portfolio-{r['slug']}.html">portfolio page</a>. Build them, document them, publish them on your real GitHub:</p>{build_html(rbuild_e)}</div>

<h2><span class="b-fa">&#129504; داستان‌های STAR برای مصاحبه</span><span class="b-en">&#129504; STAR stories for interviews</span></h2>
<div class="b-fa" dir="rtl"><p class="small">گوگل و شرکت‌های بزرگ با مصاحبه ساختاریافته، «رهبری اضطراری» و «فروتنی فکری» را می‌سنجند. این‌ها را واقعی کن:</p>{stars_html(rstars_f)}</div>
<div class="b-en" dir="ltr"><p class="small">Google and top firms probe &ldquo;emergent leadership&rdquo; and &ldquo;intellectual humility&rdquo; in structured interviews. Make these your own:</p>{stars_html(rstars_e)}</div>

<h2><span class="b-fa">&#9989; چک‌لیست نهایی پیش از ارسال</span><span class="b-en">&#9989; Final checklist before sending</span></h2>
<div class="b-fa" dir="rtl">{fa(r.get('check', []), 'check small')}</div>
<div class="b-en" dir="ltr">{fa(G.get('check', []), 'check small')}</div>

<h2><span class="b-fa">&#128680; خط قرمزها (هرگز!)</span><span class="b-en">&#128680; Red lines (never!)</span></h2>
<div class="b-fa" dir="rtl">{fa(r.get('dont', []), 'dont small')}</div>
<div class="b-en" dir="ltr">{fa(G.get('dont', []), 'dont small')}</div>

<h2><span class="b-fa">&#128218; منابع پیشنهادی</span><span class="b-en">&#128218; Recommended resources</span></h2>
<div class="b-fa" dir="rtl">{fa(r.get('books', []))}
<div class="callout tip"><div class="tag">&#128170; قانون طلایی</div>
<p class="small">«آن‌قدر خوب شو که نتوانند نادیده‌ات بگیرند.» (استیو مارتین، به‌نقل از <i>So Good They Can't Ignore You</i>) رزومه خوب، محصول جانبی مهارت خوب است.</p></div></div>
<div class="b-en" dir="ltr">{fa(G.get('books', []))}
<div class="callout tip"><div class="tag">&#128170; The golden rule</div>
  <p class="small">&ldquo;Be so good they can&rsquo;t ignore you.&rdquo; (Steve Martin, via <i>So Good They Can&rsquo;t Ignore You</i>) A good resume is a by-product of good skills.</p></div></div>

<div class="footer-nav">
  <a class="btn primary" href="resume-{r['slug']}.html"><span class="b-fa">رزومه الگو</span><span class="b-en">Target resume</span></a>
  <a class="btn" href="portfolio-{r['slug']}.html"><span class="b-fa">نمونه‌کار</span><span class="b-en">Portfolio</span></a>
  <a class="btn" href="cat-{cat['slug']}.html"><span class="b-fa">&larr; {esc(cat['name_fa'])}</span><span class="b-en">&larr; {esc(cat['name_en'])}</span></a>
</div>
"""
    return shell(f"راهنمای ساخت — {r['tfa']}", f"Build Guide — {r['ten']}", body,
                 f"راهنمای کامل ساخت رزومه {r['tfa']}", f"Complete build guide for the {r['ten']} resume")

# ============================ PORTFOLIO ============================
def render_portfolio(r, cat, tr):
    initials = "".join(w[0] for w in r["name"].split()[:2])
    G = tr["guide_en"]; pfa = tr.get("pfa", {})
    repos = ""
    for i, p in enumerate(r.get("proj", []), 1):
        readme = ""
        for h, txt in p["readme"]:
            readme += f"<h3>&#128196; {h}</h3><div class='small'>{txt}</div>"
        # FA abstract for this project
        abs_fa = pfa.get("abstracts", [""] * 9)
        abs_txt = abs_fa[i-1] if i-1 < len(abs_fa) else ""
        qa_fa = pfa.get("qa", [])
        qa_fa_html = ""
        if i-1 < len(qa_fa):
            for q, a in qa_fa[i-1]:
                qa_fa_html += f'<div class="qa"><div class="small"><b>&#10067; {q}</b></div><div class="small a">{a}</div></div>'
        # build steps bilingual
        bsteps_en = G.get("build", {}).get(p["name"], p.get("build", []))
        bsteps_fa = r.get("build", {}).get(p["name"], p.get("build", []))
        bl_en = "".join(f"<li>{x}</li>" for x in bsteps_en)
        bl_fa = "".join(f"<li>{x}</li>" for x in bsteps_fa)
        qas = ""
        for qa in p.get("qa", []):
            qas += f'<div class="qa"><div class="small"><b>&#10067; {qa["q"]}</b></div><div class="small a">{qa["a"]}</div></div>'
        stack = "".join(f'<span class="chip">{s}</span>' for s in p.get("stack", []))
        repos += f"""<div class="repo">
  <div class="repo-head">
    <b>&#128193; {esc(p['name'])}</b> &nbsp;<span class="tiny muted">/ {esc(p.get('reponame',''))}</span>
    <div class="tiny muted" style="margin-top:3px;">{esc(p['tag'])}</div>
  </div>
  <div class="repo-body">
    <div class="star-strip">
      <span class="stat-mini">&#11088; {esc(p.get('stars','—'))}</span>
      <span class="stat-mini">&#128220; {esc(p.get('forks','—'))}</span>
      <span class="stat-mini">&#9889; {esc(p.get('impact',''))}</span>
    </div>
    <div style="margin:9px 0;">{stack}</div>
    <div class="b-fa" dir="rtl">
      <h3>&#128196; در یک نگاه (خلاصه فارسی)</h3><div class="small">{abs_txt}</div>
      {readme.replace('<h3>', '<h3 style="opacity:.85">')}
      <h3>&#128679; نقشه راه ساخت (فارسی)</h3><ul class="small">{bl_fa}</ul>
      <h3>&#129309; سؤالات مصاحبه (فارسی)</h3>{qa_fa_html}
    </div>
    <div class="b-en" dir="ltr">
      {readme}
      <h3>&#128679; Build roadmap (if you want to create this)</h3><ul class="small">{bl_en}</ul>
      <h3>&#129309; Interview questions about this project</h3>{qas}
    </div>
  </div>
  <div class="repo-foot tiny muted"><span class="b-fa">در رزومه واقعی، جای این صفحه لینک ریپوی واقعی شما در GitHub می‌آید.</span><span class="b-en">On a real resume, this page becomes a link to your actual GitHub repo.</span></div>
</div>"""
    brief = "".join(f'<li><b>{pb["n"]}</b> &mdash; {pb["d"]}</li>' for pb in r.get("projbrief", []))
    brief_en = "".join(f'<li><b>{pb["n"]}</b> &mdash; {pb["d"]}</li>' for pb in tr.get("resume_fa", {}).get("projbrief", r.get("projbrief", []))[:0]) or brief
    body = topbar() + f"""
<div class="crumbs noprint"><a href="index.html"><span class="b-fa">خانه</span><span class="b-en">Home</span></a> &rsaquo;
<a href="cat-{cat['slug']}.html">{esc(cat['name_fa'])} / {esc(cat['name_en'])}</a> &rsaquo;
<span class="b-fa">نمونه‌کار {esc(r['tfa'])}</span><span class="b-en">Portfolio: {esc(r['ten'])}</span></div>
<div class="profile-head">
  <div class="avatar">{esc(initials)}</div>
  <div>
    <h1 style="margin:0;">{esc(r['name'])}</h1>
    <div class="b-fa" dir="rtl"><div class="tagline">{esc(tr['resume_fa']['headline'])}</div></div>
    <div class="b-en" dir="ltr"><div class="tagline">{esc(r['headline'])}</div></div>
    <div class="small">&#128205; {esc(r['loc'])} &nbsp; &#9993; <span dir="ltr">{esc(r['email'])}</span> &nbsp; &#128279; <span dir="ltr">{esc(r['linkedin'])}</span></div>
    <div class="small">&#128196; <a href="resume-{r['slug']}.html">Resume</a></div>
    <div style="margin-top:8px;"><span class="sim-badge">&#9888; <span class="b-fa">صفحه شبیه‌سازی‌شده</span><span class="b-en">Simulated page</span></span></div>
  </div>
</div>

<h2><span class="b-fa">&#128204; پروژه‌های منتخب</span><span class="b-en">&#128204; Pinned projects</span></h2>
<ul class="small">{brief}</ul>

{repos}

<h2><span class="b-fa">&#128200; از پروژه به رزومه</span><span class="b-en">&#128200; From project to resume</span></h2>
<div class="callout tip">
  <div class="b-fa" dir="rtl"><div class="tag">فرمول تبدیل</div>
  <p class="small">هر پروژه را در رزومه با یک خط <b>X&ndash;Y&ndash;Z</b> توصیف کن: «[فعل قوی] + [مشکل واقعی] + [عدد/نتیجه] + [پشته فنی]». سه تا پنج پروژه تمام‌شده و مستند، بسیار بهتر از بیست پروژه نیمه‌کاره است.</p></div>
  <div class="b-en" dir="ltr"><div class="tag">The conversion formula</div>
  <p class="small">Describe each project on your resume with one <b>X&ndash;Y&ndash;Z</b> line: &ldquo;[strong verb] + [real problem] + [number/result] + [tech stack]&rdquo;. Three to five finished, documented projects beat twenty half-done ones.</p></div>
</div>

<div class="footer-nav">
  <a class="btn primary" href="resume-{r['slug']}.html"><span class="b-fa">رزومه الگو</span><span class="b-en">Target resume</span></a>
  <a class="btn gold" href="guide-{r['slug']}.html"><span class="b-fa">راهنمای ساخت</span><span class="b-en">Build guide</span></a>
  <a class="btn" href="cat-{cat['slug']}.html"><span class="b-fa">&larr; {esc(cat['name_fa'])}</span><span class="b-en">&larr; {esc(cat['name_en'])}</span></a>
</div>
"""
    return shell(f"نمونه‌کار — {r['name']}", f"Portfolio — {r['name']}", body,
                 f"نمونه‌کار شبیه‌سازی‌شده {r['tfa']}", f"Simulated portfolio for {r['ten']}")

# ============================ PRINCIPLES ============================
def render_principles():
    body = topbar() + """
<div class="b-fa" dir="rtl">
<div class="crumbs"><a href="index.html">خانه</a> &rsaquo; اصول علمی</div>
<h1>&#128218; اصول علمی پشت رزومه‌های این مجموعه</h1>
<p class="tagline">هر چیزی که در این رزومه‌ها می‌بینید، ریشه در پژوهش‌ها و کتاب‌های معتبر دارد.</p>
<h2>۱. رزومه چگونه واقعاً خوانده می‌شود؟ &mdash; مطالعه ردیابی چشمی Ladders</h2>
<p class="small">مطالعه Ladders (۲۰۱۲ با ۳۰ استخدام‌کننده، به‌روزرسانی ۲۰۱۸) نشان داد تصمیم اولیه فقط <b>۶ تا ۷.۴ ثانیه</b> طول می‌کشد و حدود <b>۸۰٪</b> همان زمان صرف ۶ نقطه داده می‌شود: نام، عنوان/شرکت فعلی و قبلی، تاریخ‌ها و تحصیلات. برنده‌ها: چیدمان ساده، تیتر واضح، بولت‌های دستاوردی، خلاصه بالای صفحه. بازنده‌ها: شلوغ، چندستونه، جملات بلند و keyword stuffing. <span class="tiny muted">(همچنین مطالعه داوری‌شده Pina و همکاران ۲۰۲۳)</span></p>
<h2>۲. فرمول طلایی X&ndash;Y&ndash;Z (لازلو باک، Work Rules!)</h2>
<div class="callout gold"><div class="tag">I accomplished X, relative to Y, by doing Z</div>
<p class="small">معاون سابق منابع انسانی گوگل: «دستاورد + مقایسه + روش». مثال خودش: به‌جای «نویسنده مقاله» بنویس «۵۰ مقاله چاپ‌شده در مقایسه با میانگین ۶ مقاله». رزومه‌ها همچنین به‌خاطر <b>غلط تایپی، فرمت شلخته، طول زیاد و دروغ</b> رد می‌شوند.</p></div>
<h2>۳. چه چیزی عملکرد شغلی را پیش‌بینی می‌کند؟ &mdash; Schmidt &amp; Hunter (1998) و Sackett و همکاران (2022)</h2>
<p class="small">فراتحلیل کلاسیک Schmidt &amp; Hunter (۸۵ سال پژوهش، <i>Psychological Bulletin</i>) <b>آزمون نمونه‌کار (r≈.54)</b>، <b>توانایی شناختی (r≈.51)</b> و <b>مصاحبهٔ ساختاریافته (r≈.51)</b> را در صدر گذاشت و سال‌های سابقه و مدرک را بسیار ضعیف‌تر دانست. سال ۲۰۲۲، <a href="https://pubmed.ncbi.nlm.nih.gov/34968080/">Sackett و همکاران</a> در <i>Journal of Applied Psychology</i> نشان دادند بسیاری از این برآوردها، به‌خاطر تصحیح بیش‌ازحدِ «محدودیت دامنه»، ۰٫۱ تا ۰٫۲ بالاتر از واقع بوده‌اند. در برآورد تازه <b>مصاحبهٔ ساختاریافته (r≈.42)</b> اول است و بعد آزمون دانش شغلی (r≈.40)، پرسش‌نامهٔ سوابق یا biodata (r≈.38)، آزمون نمونه‌کار (r≈.33) و توانایی شناختی (r≈.31) (<a href="https://www.siop.org/tip-article/is-cognitive-ability-the-best-predictor-of-job-performance-new-research-says-its-time-to-think-again/">خلاصه از SIOP</a>). عدد ۲۹٪ برای نمونه‌کار در <i>Work Rules!</i> از همان تحلیل ۱۹۹۸ می‌آید.</p>
<p class="small">برای تو: مصاحبهٔ ساختاریافته و کار عملی را تمرین کن؛ رزومه فقط تو را به آن‌ها می‌رساند. پروژهٔ نمونه‌کار همان «آزمون نمونه‌کار» نیست، ولی برای هر دو آماده‌ات می‌کند.</p>
<h2>۴. راهنمای Harvard Business Review و Harvard</h2>
<ul class="small">
  <li><b>Amy Gallo (HBR):</b> رزومه «سند بازاریابی» است؛ خلاصه قوی، اعداد، سفارشی‌سازی، بازخورد.</li>
  <li><b>Jane Heifetz (HBR):</b> خلاصه ۲۰–۳۰ کلمه؛ «results-driven» و «team player» را حذف کن.</li>
  <li><b>Harvard:</b> افعال عملی، نتایج عددی، بدون عکس/مراجع، ۱–۲ صفحه، ترتیب معکوس زمانی.</li>
</ul>
<h2>۵. واقعیت ATS</h2>
<ul class="small">
  <li>افسانه «۷۵٪ رد خودکار» هیچ پشتوانه پژوهشی ندارد (منبع: شرکت تعطیل‌شده Preptel، ۲۰۱۳).</li>
  <li>گزارش HBS/Accenture (۲۰۲۱، Hidden Workers): ۸۸٪ کارفرمایان موافق‌اند نیروهای واجد شرایط به‌خاطر تطابق لفظی با آگهی حذف می‌شوند → سفارشی‌سازی مهم است.</li>
  <li>مطالعه ۲۰۲۵ (۲۵ استخدام‌کننده): ۹۲٪ می‌گویند سیستم‌ها به‌خاطر فرمت/محتوا خودکار رد نمی‌کنند؛ تصمیم انسانی است.</li>
  <li>جمع‌بندی: تک‌ستونه، هدر استاندارد، بدون گرافیک اضافه، کلمات کلیدی در بافت جمله.</li>
</ul>
<h2>۶. خودِ مهندس چه خصوصیاتی داشته باشد؟</h2>
<ul class="small">
  <li><b>Cal Newport:</b> «سرمایه شغلی» = مهارت نایاب + تمرین عمدی؛ ذهنیت صنعت‌گر &gt; ذهنیت شوق.</li>
  <li><b>Laszlo Bock:</b> چهار معیار گوگل: توانایی شناختی (پررنگ‌ترین)، رهبری اضطراری، Googleyness (فروتنی فکری + وجدان)، دانش نقش (کم‌اهمیت‌ترین!).</li>
  <li><b>پژوهش‌های نمونه‌کار:</b> Carnegie Mellon (۲۰۱۳): GitHub قابل‌اتکاتر از رزومه؛ CodePath (۲۰۲۵): پروژه جانبی و کد عمومی نشانه آمادگی. ۳–۵ پروژه کامل &gt; بیست پروژه نیمه‌کاره.</li>
</ul>
<h2>منابع کتابی</h2>
<ul class="small"><li><i>Work Rules!</i> &mdash; Laszlo Bock</li><li><i>The Google Resume</i> / <i>Cracking the Coding Interview</i> &mdash; Gayle Laakmann McDowell</li><li><i>So Good They Can't Ignore You</i> &mdash; Cal Newport</li><li><i>What Color Is Your Parachute?</i> &mdash; Richard N. Bolles</li><li><i>Knock 'em Dead Resumes</i> &mdash; Martin Yate</li><li><i>Designing Data-Intensive Applications</i> &mdash; Martin Kleppmann</li></ul>
<div class="callout warn"><div class="tag">&#9888; صداقت، مهم‌تر از هر تکنیکی</div>
<p class="small">تمام این اصول برای «نمایش بهتر مهارت واقعی»‌اند، نه ساختن تصویر دروغین. طبق <i>Work Rules!</i>، دروغ‌گویی یکی از دلایل قطعی رد شدن است.</p></div>
</div>

<div class="b-en" dir="ltr">
<div class="crumbs"><a href="index.html">Home</a> &rsaquo; The Science</div>
<h1>&#128218; The Science Behind These Resumes</h1>
<p class="tagline">Everything in this kit is rooted in reputable research and books.</p>
<h2>1. How resumes are actually read &mdash; the Ladders eye-tracking study</h2>
<p class="small">The Ladders study (30 recruiters in 2012, updated 2018) found the initial screen takes just <b>6&ndash;7.4 seconds</b>, and ~<b>80%</b> of that time goes to six data points: name, current and previous title/company, dates, education. Winners: simple layouts, clear headers, bulleted accomplishments, summary on top. Losers: cluttered multi-column layouts, long sentences, keyword stuffing. <span class="tiny muted">(See also peer-reviewed Pina et al., 2023)</span></p>
<h2>2. The golden X&ndash;Y&ndash;Z formula (Laszlo Bock, Work Rules!)</h2>
<div class="callout gold"><div class="tag">I accomplished X, relative to Y, by doing Z</div>
<p class="small">Google&rsquo;s former SVP of People Ops: &ldquo;accomplishment + comparison + method&rdquo;. His example: instead of &ldquo;wrote editorials&rdquo;, write &ldquo;50 op-eds published vs. an average of 6&rdquo;. Resumes are also rejected for <b>typos, sloppy formatting, excessive length and lies</b>.</p></div>
<h2>3. What predicts job performance? &mdash; Schmidt &amp; Hunter (1998) and Sackett et al. (2022)</h2>
<p class="small">The classic Schmidt &amp; Hunter meta-analysis (85 years of research, <i>Psychological Bulletin</i>) ranked <b>work-sample tests (r≈.54)</b>, <b>general mental ability (r≈.51)</b> and <b>structured interviews (r≈.51)</b> at the top, far above years of experience or education. In 2022, <a href="https://pubmed.ncbi.nlm.nih.gov/34968080/">Sackett et al.</a> (<i>Journal of Applied Psychology</i>) showed that many such estimates were .10 to .20 too high because of over-correction for range restriction. In their revision <b>structured interviews (.42)</b> come first, then job knowledge tests (.40), empirically keyed biodata (.38), work samples (.33) and cognitive ability (.31) (<a href="https://www.siop.org/tip-article/is-cognitive-ability-the-best-predictor-of-job-performance-new-research-says-its-time-to-think-again/">SIOP summary</a>). The 29% figure for work samples in Google&rsquo;s <i>Work Rules!</i> comes from the 1998 analysis.</p>
<p class="small">For you: practise structured interviews and hands-on tasks; the resume only gets you to them. A portfolio project is not the same as a work-sample test, but building one prepares you for both.</p>
<h2>4. HBR &amp; Harvard guidance</h2>
<ul class="small">
  <li><b>Amy Gallo (HBR):</b> the resume is a marketing document; strong summary, numbers, tailoring, feedback.</li>
  <li><b>Jane Heifetz (HBR):</b> 20&ndash;30-word summary; delete &ldquo;results-driven&rdquo; and &ldquo;team player&rdquo;.</li>
  <li><b>Harvard:</b> action verbs, measurable results, no photo/references, 1&ndash;2 pages, reverse-chronological.</li>
</ul>
<h2>5. ATS: reality vs myth</h2>
<ul class="small">
  <li>The &ldquo;75% auto-rejected&rdquo; myth has no research behind it (traced to defunct vendor Preptel, 2013).</li>
  <li>HBS/Accenture (2021, <i>Hidden Workers</i>): 88% of employers agree qualified candidates get screened out over exact job-description wording &mdash; tailoring matters.</li>
  <li>2025 study (25 recruiters): 92% say systems do not auto-reject on format/content; humans decide.</li>
  <li>Bottom line: single column, standard headers, no fancy graphics, keywords in context.</li>
</ul>
<h2>6. What should the engineer be like?</h2>
<ul class="small">
  <li><b>Cal Newport:</b> &ldquo;career capital&rdquo; = rare skills + deliberate practice; craftsman mindset beats passion mindset.</li>
  <li><b>Laszlo Bock:</b> Google&rsquo;s four attributes: general cognitive ability (most weighted), emergent leadership, Googleyness (intellectual humility + conscientiousness), role knowledge (least weighted!).</li>
  <li><b>Portfolio research:</b> Carnegie Mellon (2013): GitHub beats resumes; CodePath (2025): side projects and public code signal readiness. 3&ndash;5 complete projects &gt; 20 half-done.</li>
</ul>
<h2>Key books</h2>
<ul class="small"><li><i>Work Rules!</i> &mdash; Laszlo Bock</li><li><i>The Google Resume</i> / <i>Cracking the Coding Interview</i> &mdash; Gayle Laakmann McDowell</li><li><i>So Good They Can&rsquo;t Ignore You</i> &mdash; Cal Newport</li><li><i>What Color Is Your Parachute?</i> &mdash; Richard N. Bolles</li><li><i>Knock &rsquo;em Dead Resumes</i> &mdash; Martin Yate</li><li><i>Designing Data-Intensive Applications</i> &mdash; Martin Kleppmann</li></ul>
<div class="callout warn"><div class="tag">&#9888; Honesty beats every technique</div>
<p class="small">These principles exist to present real skills better &mdash; not to fabricate an image. Per <i>Work Rules!</i>, lying is a definitive reason for rejection.</p></div>
</div>
"""
    return shell("اصول علمی رزومه‌نویسی", "The Science of Resumes", body,
                 "پژوهش‌ها و کتاب‌های معتبر", "Research and books behind the kit")

# ============================ RESOURCES ============================
def render_resources():
    body = topbar() + """
<div class="b-fa" dir="rtl">
<div class="crumbs"><a href="index.html">خانه</a> &rsaquo; منابع یادگیری</div>
<h1>&#127891; منابع یادگیری و راهنمای انتخاب مسیر</h1>
<h2>&#129517; چطور گرایشم را انتخاب کنم؟ (راهنمای جامع)</h2>
<div class="grid2">
  <div class="callout"><div class="tag">اگر از کد زدن لذت می‌بری</div><p class="small">توسعه نرم‌افزار یا داده/هوش مصنوعی. با Full-Stack یا Data Analyst شروع کن و عمق بگیر.</p></div>
  <div class="callout"><div class="tag">اگر سیستم‌ها و زیرساخت جذبت می‌کند</div><p class="small">شبکه و زیرساخت: از SysAdmin/Help Desk شروع، بعد Cloud یا Security تخصصی شو.</p></div>
  <div class="callout"><div class="tag">اگر سخت‌افزار و فیزیک دوست داری</div><p class="small">سخت‌افزار و جاسازی‌شده: Embedded و FPGA مسیرهایی با تقاضای پایدار و کم‌رقیب.</p></div>
  <div class="callout"><div class="tag">اگر ترکیب هنر و فناوری را دوست داری</div><p class="small">طراحی و تجربه کاربری: UI/UX، Game Dev یا Computer Vision.</p></div>
  <div class="callout"><div class="tag">اگر از راهبری و ارتباط لذت می‌بری</div><p class="small">مدیریتی و معماری — معمولاً پس از چند سال تجربه فنی (الگوی T-shape).</p></div>
  <div class="callout tip"><div class="tag">قانون طلایی انتخاب</div><p class="small">کال نیوپورت: دنبال «علاقه» ندو؛ چیزی را انتخاب کن که بتوانی در آن <b>نایاب و خوب</b> شوی. علاقه بعداً می‌آید. برای هر گرایش، بخش «راهنمای انتخاب» صفحه همان دسته را بخوان.</p></div>
</div>
<h2>&#128218; کتاب‌های پایه برای همه</h2>
<table class="simple">
  <tr><th>کتاب</th><th>چرا بخوانی؟</th></tr>
  <tr><td class="l">So Good They Can't Ignore You</td><td>ساخت سرمایه شغلی با تمرین عمدی</td></tr>
  <tr><td class="l">Work Rules!</td><td>ذهنیت استخدام‌کننده؛ فرمول X&ndash;Y&ndash;Z</td></tr>
  <tr><td class="l">The Google Resume</td><td>ساخت رزومه برای شرکت‌های بزرگ</td></tr>
  <tr><td class="l">Cracking the Coding Interview</td><td>مصاحبه فنی (نرم‌افزار/داده)</td></tr>
  <tr><td class="l">What Color Is Your Parachute?</td><td>طراحی مسیر شغلی</td></tr>
  <tr><td class="l">Designing Data-Intensive Applications</td><td>معماری سیستم‌ها</td></tr>
</table>
<h2>&#128187; بسترهای تمرین</h2>
<ul class="small"><li class="l">LeetCode / HackerRank / Exercism &mdash; الگوریتم</li><li class="l">GitHub &mdash; انتشار پروژه (۳–۵ پروژه کامل)</li><li class="l">freeCodeCamp / CS50 / The Odin Project &mdash; مبانی رایگان</li><li class="l">Kaggle &mdash; داده/ML</li><li class="l">AWS/GCP free tiers &mdash; ابری</li><li class="l">Cisco Packet Tracer &mdash; شبکه</li></ul>
</div>

<div class="b-en" dir="ltr">
<div class="crumbs"><a href="index.html">Home</a> &rsaquo; Resources</div>
<h1>&#127891; Learning Resources &amp; How to Choose Your Track</h1>
<h2>&#129517; How do I pick my specialization? (Complete guide)</h2>
<div class="grid2">
  <div class="callout"><div class="tag">If you love writing code</div><p class="small">Software development or data/AI. Start with Full-Stack or Data Analyst, then go deep.</p></div>
  <div class="callout"><div class="tag">If systems &amp; infrastructure excite you</div><p class="small">Networks &amp; infrastructure: start at SysAdmin/Help Desk, specialize into Cloud or Security.</p></div>
  <div class="callout"><div class="tag">If you love hardware &amp; physics</div><p class="small">Hardware &amp; embedded: Embedded and FPGA have steady demand and less competition.</p></div>
  <div class="callout"><div class="tag">If you love art + technology</div><p class="small">Design &amp; UX: UI/UX, Game Dev or Computer Vision.</p></div>
  <div class="callout"><div class="tag">If you enjoy leading &amp; communicating</div><p class="small">Management &amp; architecture &mdash; usually after a few years of hands-on engineering (T-shape).</p></div>
  <div class="callout tip"><div class="tag">The golden rule of choosing</div><p class="small">Cal Newport: don&rsquo;t chase &ldquo;passion&rdquo;; pick what you can become <b>rare and good</b> at. Passion follows. Read the &ldquo;Choosing this track&rdquo; section on each category page.</p></div>
</div>
<h2>&#128218; Books everyone should read</h2>
<table class="simple">
  <tr><th>Book</th><th>Why read it</th></tr>
  <tr><td class="l">So Good They Can&rsquo;t Ignore You</td><td>Build career capital through deliberate practice</td></tr>
  <tr><td class="l">Work Rules!</td><td>The hirer&rsquo;s mindset; the X&ndash;Y&ndash;Z formula</td></tr>
  <tr><td class="l">The Google Resume</td><td>Resume craft for top tech companies</td></tr>
  <tr><td class="l">Cracking the Coding Interview</td><td>Technical interviews (software/data)</td></tr>
  <tr><td class="l">What Color Is Your Parachute?</td><td>Career design</td></tr>
  <tr><td class="l">Designing Data-Intensive Applications</td><td>Systems architecture</td></tr>
</table>
<h2>&#128187; Practice platforms</h2>
<ul class="small"><li class="l">LeetCode / HackerRank / Exercism &mdash; algorithms</li><li class="l">GitHub &mdash; publish projects (3&ndash;5 complete ones)</li><li class="l">freeCodeCamp / CS50 / The Odin Project &mdash; free foundations</li><li class="l">Kaggle &mdash; data/ML</li><li class="l">AWS/GCP free tiers &mdash; cloud</li><li class="l">Cisco Packet Tracer &mdash; networking</li></ul>
</div>
"""
    return shell("منابع یادگیری", "Learning Resources", body, "منابع و نقشه راه", "Resources and roadmap")

# ============================ INTERVIEW ============================
def render_interview():
    body = topbar() + """
<div class="b-fa" dir="rtl">
<div class="crumbs"><a href="index.html">خانه</a> &rsaquo; آمادگی مصاحبه</div>
<h1>&#129309; آمادگی مصاحبه &mdash; راهنمای عمومی</h1>
<p class="tagline">رزومه تو را به مصاحبه می‌رساند؛ مصاحبه تو را استخدام می‌کند.</p>
<h2>&#128220; ساختار مصاحبه‌های استاندارد</h2>
<table class="simple">
  <tr><th>مرحله</th><th>چه چیزی سنجیده می‌شود</th><th>چطور آماده شوی</th></tr>
  <tr><td>غربالگری رزومه (۷ ثانیه!)</td><td>تطابق سریع</td><td>رزومه سفارشی‌سازی‌شده</td></tr>
  <tr><td>مصاحبه رفتاری ساختاریافته</td><td>رهبری اضطراری، فروتنی فکری، وجدان کاری</td><td>۵–۷ داستان STAR واقعی</td></tr>
  <tr><td>مصاحبه فنی / نمونه‌کار</td><td>حل مسئله، عمق، تصمیم‌ها</td><td>«چرا»ی تصمیمات فنی‌ات را توضیح بده</td></tr>
  <tr><td>طراحی سیستم (ارشد)</td><td>معماری، تریدآف</td><td>DDIA بخوان؛ تمرین با دوست</td></tr>
  <tr><td>مصاحبه فرهنگی</td><td>Googleyness</td><td>داستان‌هایی که «ما» را نشان دهد</td></tr>
</table>
<h2>&#128161; فرمول STAR</h2>
<div class="callout gold"><div class="tag">Situation &bull; Task &bull; Action &bull; Result</div>
<p class="small"><b>موقعیت</b> کوتاه، <b>وظیفه</b> شفاف، <b>اقدام</b> با «من»، <b>نتیجه</b> با عدد. گوگل دقیقاً با همین ساختار «رهبری اضطراری» و «توانایی شناختی» را می‌سنجد (Work Rules!).</p></div>
<h2>&#10067; سؤالات رفتاری پرتکرار</h2>
<ul class="small">
  <li>«مثالی از حل مسئله تحلیلی دشوار» &mdash; توانایی شناختی</li>
  <li>«وقتی بدون اختیار رسمی جلو آمدی» &mdash; رهبری اضطراری</li>
  <li>«وقتی با داده جدید نظرت را عوض کردی» &mdash; فروتنی فکری</li>
  <li>«شکستی که از آن یاد گرفتی» &mdash; خودآگاهی</li>
  <li>«تضاد با همکار/مدیر و راه حلش» &mdash; همکاری</li>
</ul>
<h2>&#128176; مذاکره پیشنهاد شغلی</h2>
<ul class="small">
  <li>تحقیق کن: بازه حقوقی (Levels.fyi، Glassdoor)، هزینه زندگی، مزایا.</li>
  <li>اولین عدد را تو نگو؛ «بر اساس ارزش و بازار، انتظارم در محدوده X است.»</li>
  <li>کل جبران خدمت را ببین: پایه + بونوس + سهام + یادگیری + انعطاف.</li>
  <li>مؤدب، شفاف و مطمئن مذاکره کن؛ مذاکره حرفه‌ای نشانه بلوغ است.</li>
</ul>
<h2>&#9989; چک‌لیست شب قبل مصاحبه</h2>
<ul class="check small">
  <li>رزومه‌ام را خط‌به‌خط بلدم؛ هر عدد قابل توضیح است</li>
  <li>۵ داستان STAR مرور شده</li>
  <li>درباره شرکت تحقیق کرده‌ام</li>
  <li>۳ سؤال هوشمندانه آماده کرده‌ام</li>
  <li>محیط/اینترنت/وسایل چک شده</li>
  <li>خواب کافی — عملکرد شناختی به خواب گره خورده</li>
</ul>
</div>

<div class="b-en" dir="ltr">
<div class="crumbs"><a href="index.html">Home</a> &rsaquo; Interview Prep</div>
<h1>&#129309; Interview Prep &mdash; General Guide</h1>
<p class="tagline">The resume gets you the interview; the interview gets you the job.</p>
<h2>&#128220; Standard interview structure</h2>
<table class="simple">
  <tr><th>Stage</th><th>What is assessed</th><th>How to prepare</th></tr>
  <tr><td>Resume screen (7 seconds!)</td><td>Fast relevance match</td><td>Tailored resume per posting</td></tr>
  <tr><td>Structured behavioral interview</td><td>Emergent leadership, intellectual humility, conscientiousness</td><td>5&ndash;7 real STAR stories</td></tr>
  <tr><td>Technical / work-sample interview</td><td>Problem solving, depth, decisions</td><td>Explain the &ldquo;why&rdquo; behind your technical choices</td></tr>
  <tr><td>System design (senior)</td><td>Architecture, trade-offs</td><td>Read DDIA; practice with a friend</td></tr>
  <tr><td>Culture interview</td><td>Googleyness</td><td>Stories that show &ldquo;we&rdquo;, not just &ldquo;I&rdquo;</td></tr>
</table>
<h2>&#128161; The STAR formula</h2>
<div class="callout gold"><div class="tag">Situation &bull; Task &bull; Action &bull; Result</div>
<p class="small">Brief <b>situation</b>, clear <b>task</b>, actions in first person, <b>result</b> with numbers. This is exactly how Google assesses cognitive ability and emergent leadership (Work Rules!).</p></div>
<h2>&#10067; Common behavioral questions</h2>
<ul class="small">
  <li>&ldquo;An analytically difficult problem you solved&rdquo; &mdash; cognitive ability</li>
  <li>&ldquo;When you stepped up without formal authority&rdquo; &mdash; emergent leadership</li>
  <li>&ldquo;When new data changed your mind&rdquo; &mdash; intellectual humility</li>
  <li>&ldquo;A failure you learned from&rdquo; &mdash; self-awareness</li>
  <li>&ldquo;A conflict and how you resolved it&rdquo; &mdash; collaboration</li>
</ul>
<h2>&#128176; Negotiating the offer</h2>
<ul class="small">
  <li>Research: salary bands (Levels.fyi, Glassdoor), cost of living, benefits.</li>
  <li>Don&rsquo;t name the first number; &ldquo;based on market and the value I bring, I&rsquo;m targeting the X range.&rdquo;</li>
  <li>Look at total compensation: base + bonus + equity + learning + flexibility.</li>
  <li>Negotiate politely and confidently &mdash; professional negotiation signals maturity.</li>
</ul>
<h2>&#9989; Night-before checklist</h2>
<ul class="check small">
  <li>I know my resume line by line; every number is explainable</li>
  <li>5 STAR stories reviewed</li>
  <li>Researched the company</li>
  <li>3 smart questions prepared</li>
  <li>Environment/internet/gear checked</li>
  <li>Good sleep &mdash; cognitive performance depends on it</li>
</ul>
</div>
"""
    return shell("آمادگی مصاحبه", "Interview Prep", body, "راهنمای مصاحبه", "Interview guide")
