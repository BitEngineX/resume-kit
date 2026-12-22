# Computer Engineering Resume Kit

### A free, bilingual (English / فارسی) resume kit for breaking into tech — 30 roles across 6 career tracks.

Each role comes with a **target resume**, an **owner's guide** (learning roadmap, portfolio build instructions, STAR interview stories), and a **portfolio page** you can actually build. Everything is fully bilingual: use the **فارسی / English** button in the top bar of every page.

> 🎯 **The goal is to become the person who deserves that resume — never to copy or lie.**
> Every persona, company and number is fictional and educational. Simulated projects replace fake GitHub links with *full self-build instructions*.

---

## 🚀 Quick start

- **Live site:** <https://bitenginex.github.io/resume-kit/> *(enable GitHub Pages → main → `/docs` if not active yet)*
- **Offline:** open [`docs/00-index.html`](docs/00-index.html) in your browser.

**How to use it:** pick a track → read *"Which track is for me?"* at the bottom of the category page → open the target resume → follow the owner's guide → build the portfolio projects for real.

## 📂 What's inside

| Track | Roles |
|---|---|
| 💻 Software Engineering | Backend · Frontend · Full-Stack · Mobile · SWE · QA · DevOps · AppSec |
| 📊 Data & AI | Data Scientist · Data Engineer · ML Engineer · Data Analyst · MLOps |
| 🌐 Networks & Infrastructure | Network · SysAdmin · Cloud · Cybersecurity · Help Desk |
| ⚙️ Hardware & Embedded | Hardware Design · Embedded · FPGA · Robotics/IoT |
| 🎨 Design & Creative | UI/UX · Game Development · Computer Vision/Graphics |
| 📈 Management & Architecture | Software Architect · Solutions · Project Manager · Product Manager · IT Consultant |

**Every role = 3 pages:**

1. **Target resume** (English + Persian) — a realistic, quantified model resume
2. **Owner's guide** — the story behind it, a 4-phase learning roadmap, step-by-step build instructions for each portfolio project, STAR stories for interviews, a final checklist, red lines, and a curated book list
3. **Portfolio page** — a simulated GitHub-style showcase with complete self-build instructions (no fake links, ever)

**Plus shared pages:** evidence-based resume principles · learning resources with a general track-selection guide · interview preparation.

## 🧭 Philosophy

- **Emulate, don't copy.** The resumes are targets to practice toward — "one day I truly own this resume."
- **Never lie.** Honesty is the only sustainable strategy; fabricated experience collapses in the first technical interview.
- **Evidence over opinion.** Every rule is grounded in real hiring research: TheLadders eye-tracking study (7.4 s first scan), Schmidt & Hunter's 85-year meta-analysis (work samples & structured interviews ≫ resume screening), Google's XYZ formula (Laszlo Bock, *Work Rules!*), HBR resume guidance, HBS *"Hidden Workers"* (2021), and ATS reality checks.

## 🛠 For developers

Pure static HTML + a small Python generator with **zero dependencies** (Python 3.8+):

```bash
python3 build/build.py        # regenerate into resume-kit/
python3 build/build.py docs   # regenerate the published site in-place
```

Structure:

```
docs/            the published site (00-index.html first, then numbered folders per track)
build/           generator: templates, bilingual content, per-role data & translations
resume-list.md   the official 6-track × 30-role scope list
```

## 🇮🇷 خلاصه به فارسی

**«کارخانهٔ رزومه مهندسی کامپیوتر»** — یک مجموعهٔ رایگان و دوزبانه برای ورود به بازار کار فناوری:

- **۳۰ نقش** در ۶ گرایش؛ برای هر نقش: **رزومهٔ الگو** (فارسی + انگلیسی)، **راهنمای صاحب رزومه** (نقشهٔ یادگیری ۴ مرحله‌ای، آموزش ساخت پروژه‌های نمونه‌کار، داستان‌های STAR، چک‌لیست نهایی و کتاب‌ها) و **صفحهٔ نمونه‌کار** با دستورالعمل کامل ساخت — بدون هیچ لینک جعلی.
- در انتهای هر گرایش، راهنمای **«کدام مسیر برای من است؟»** برای کسانی که می‌خواهند یک گرایش انتخاب کنند.
- همه‌چیز بر اساس پژوهش‌های واقعی استخدام نوشته شده؛ قانون طلایی: **هرگز دروغ ننویس — الگو را بساز، کپی نکن.**

## License

[MIT](LICENSE) — free to use, share and adapt. A link back is appreciated but not required.
