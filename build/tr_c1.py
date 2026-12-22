# -*- coding: utf-8 -*-
# Translations for software track (8 roles): FA resume + EN guide + FA portfolio bits.
TR = {

# ============================ BACKEND ============================
'backend': {
 'teaser_en': 'High-throughput systems, APIs and event-driven architecture with Python/Go.',
 'fit': ('مناسب کسانی که از ساختن سیستم‌های قابل‌اتکا و مقیاس‌پذیر لذت می‌برند؛ نه رابط کاربری رنگارنگ، بلکه موتورخانه محصول. اگر معماری، دیتابیس و پرفورمنس شما را کنجکاو می‌کند و حاضرید مسئولیت پول/داده کاربران را بپذیرید، این مسیر برای شماست.',
  'For people who enjoy building reliable, scalable systems &mdash; not flashy UIs but the engine room. If architecture, databases and performance fascinate you, and you can carry responsibility for users&rsquo; money and data, this path fits.'),
 'resume_fa': {
  'headline':'مهندس ارشد بک‌اند | پایتون، Go، Kafka، AWS',
  'summary':'مهندس ارشد بک‌اند با <strong>۷+ سال</strong> تجربه در ساخت پلتفرم‌های پرداخت و داده با ترافیک بالا. تأخیر API را <strong>۷۲٪</strong> و هزینه زیرساخت را <strong>سالانه ۵۲ هزار پوند</strong> کاهش دادم؛ رهبری بازمعماری رویدادمحور با ظرفیت <strong>۱۲ هزار تراکنش/دقیقه</strong>.',
  'skills_fa':['زبان‌ها','داده و پیام‌رسانی','ابری و DevOps','شیوه‌ها'],
  'exp':[
   {'t':'مهندس ارشد بک‌اند','b':[
    'بازمعماری موتور تسویه از مونولیت همزمان به سرویس‌های رویدادمحور Go روی Kafka؛ کاهش تأخیر p95 از <strong>۱.۹ ثانیه به ۵۲۰ میلی‌ثانیه</strong> در <strong>۱۲ هزار تراکنش/دقیقه</strong>.',
    'رهبری مهاجرت بدون توقف از PostgreSQL به Aurora برای پایگاه‌داده <strong>۴.۲ ترابایتی</strong>؛ روال dual-write من به استاندارد شرکت برای مهاجرت‌های بعدی تبدیل شد.',
    'کاهش <strong>۲۸٪</strong> هزینه AWS (ماهانه <strong>۴.۲ هزار پوند</strong>) با right-sizing و سیاست‌های چرخه حیات S3؛ ارائه playbook فین‌اپس به ۳۰+ مهندس.',
    'مربی‌گری ۴ مهندس تا ارتقای شغلی؛ معرفی بازبینی طراحی مبتنی بر RFC که توسط هر ۶ اسکواد بک‌اند پذیرفته شد و بازکاری‌ها را ~۳۵٪ کم کرد.']},
   {'t':'مهندس بک‌اند','b':[
    'ساخت API دریافت چندمستاجری (Python/FastAPI) با ظرفیت <strong>۴۰ هزار رویداد/ثانیه</strong> و در دسترس بودن <strong>۹۹.۹۵٪</strong> در دو سال.',
    'کاهش <strong>۶۱٪</strong> حوادث on-call با لاگ ساخت‌یافته، ردیابی توزیع‌شده و ۱۴ runbook؛ کاهش MTTR از <strong>۴۷ به ۱۸ دقیقه</strong>.',
    'معرفی تست قرارداد مصرف‌کننده (Pact) بین ۵ سرویس؛ کاهش ~۵۰٪ باگ‌های یکپارچه‌سازی رسیده به staging.']},
   {'t':'توسعه‌دهنده جونیور','b':[
    'اتوماسیون تطبیق موجودی شبانه با پایتون؛ جایگزینی <strong>۳ ساعت</strong> کار دستی اکسل با یک job چهاردقیقه‌ای برای ۱۱ فروشگاه.',
    'تحویل <strong>۲۳ endpoint REST</strong> برای اپ وفاداری با <strong>۱۴۰ هزار کاربر فعال ماهانه</strong>.']}],
  'projbrief':[{'n':'SettleKit','d':'موتور دفترداری دوطرفه Go با تسویه exactly-once — بنچمارک <strong>۸ هزار تراکنش/ثانیه</strong>'},
   {'n':'TraceLite','d':'UI ردیابی توزیع‌شده تک‌باینری با مصرف <strong>کمتر از ۵۰MB رم</strong>'}],
  'edu':[{'d':'کارشناسی علوم کامپیوتر','n':'پایان‌نامه: پردازش جریانی زیر skew'},
   {'d':'کارشناسی ارشد مهندسی نرم‌افزار','n':'Distinction'}],
 },
 'guide_en': {
  'story':'Arman started at a small shop in Manchester; his first automation (removing 3 hours of manual work) taught him that &ldquo;code is a tool for solving people&rsquo;s problems&rdquo;. At Vantage Analytics he learned what reliable systems really mean (61% fewer on-call incidents), and at Helix Payments he led event-driven architecture. The key to his path: every step built &ldquo;career capital&rdquo; (Newport) &mdash; from simple automation to payment-system architecture. You can start from wherever you are; the path is not linear, but the pattern is the same.',
  'whys':['Every bullet uses the <b>X&ndash;Y&ndash;Z</b> formula (Bock): accomplishment + comparison (1.9s&rarr;520ms) + method (Kafka/Go) &mdash; not just &ldquo;responsible for API development&rdquo;.',
    'The top summary delivers numeric value in 30 words (HBR&rsquo;s 20&ndash;30-word rule); that is what a recruiter sees in the first 7 seconds.',
    'Two open-source projects with full READMEs are exactly the &ldquo;evidence&rdquo; Schmidt &amp; Hunter name as the strongest hiring predictor.',
    'Skills are grouped, not a long list &mdash; making the 7.4-second scan easy (Ladders study).'],
  'path':[
   {'phase':'Phase 0 &mdash; Foundations','dur':'0&ndash;2 months','items':[
    'Go deep on Python or Go: data structures, typing, testing (<span class="l">The Pragmatic Programmer</span>).',
    'Git + Linux + command line; code daily (LeetCode Easy/Medium).',
    'SQL up to window functions and normalized design.']},
   {'phase':'Phase 1 &mdash; Web &amp; data','dur':'2&ndash;4 months','items':[
    'HTTP, REST/JSON, auth; build three real APIs with FastAPI or net/http.',
    'PostgreSQL: modeling, indexes, transactions; Redis for caching.',
    'Testing: unit + integration; build your first project with CI.']},
   {'phase':'Phase 2 &mdash; Infrastructure &amp; scale','dur':'4&ndash;8 months','items':[
    'Docker + AWS (S3, EC2/ECS, RDS); Terraform basics. Do a real deployment.',
    'Kafka or RabbitMQ: producer/consumer patterns, idempotency.',
    '<span class="l">Designing Data-Intensive Applications</span> (Kleppmann) &mdash; the key book of this path.']},
   {'phase':'Phase 3 &mdash; Projects &amp; market','dur':'4&ndash;6 months','items':[
    'Build SettleKit and TraceLite per the portfolio page; publish them.',
    '2&ndash;4 pull requests in relevant open-source projects (even small ones).',
    'Rewrite your resume with X&ndash;Y&ndash;Z; mock interviews; review <span class="l">Cracking the Coding Interview</span>.',
    'Tailor the resume per posting (mirror the ad&rsquo;s keywords).']}],
  'build':{'SettleKit':['Design the data model on paper first: accounts/entries/transactions and the invariants.',
    'Command API with idempotency keys; property-based tests for the accounting rules.',
    'Benchmark and put the number in the README; then Docker + CI + docker-compose demo.',
    'The &ldquo;design decisions&rdquo; section is the most important part of the README &mdash; what interviewers read.'],
   'TraceLite':['Write a simple OTLP receiver storing spans in SQLite.',
    'React trace-waterfall UI &mdash; virtualized for 10k spans.',
    'Service-dependency graph and slowest-endpoints dashboard.',
    'Ship as a single binary via go:embed; screenshots in README.']},
  'stars':[{'q':'Why did you move from monolith to event-driven?','a':'<b>STAR:</b> payment settlement had 1.9s p95 latency at peak (S). The goal was sub-600ms with zero downtime (T). I re-architected the engine into Go services with Kafka and managed the cutover with dual-write (A). p95 hit 520ms and the migration playbook became the company standard (R).'},
   {'q':'A mistake you learned from?','a':'<b>STAR:</b> my first database-migration attempt caused 12 minutes of downtime; I accepted that simulated testing was insufficient (intellectual humility). I added full-migration rehearsal, which later protected two more migrations without incidents (R).'}],
  'check':['Every number on the resume is explainable in interviews (know its source)','GitHub/Portfolio links live and READMEs updated',
    'Zero typos (Bock: typos = rejection)','One page for under 8 years of experience; reverse-chronological',
    'A 30-word summary at top','Posting keywords in context &mdash; not stuffing','PDF exported and links checked','Contact details replaced (this persona is fictional)'],
  'dont':['Never list untested skills (they surface in technical interviews)','No fake numbers or achievements &mdash; the first red line of <i>Work Rules!</i>',
    'No hollow adjectives like &ldquo;team player&rdquo; (HBR)','No photo, age, marital status or reference list (Harvard)',
    'Don&rsquo;t send the same resume everywhere','Don&rsquo;t headline half-done projects (3&ndash;5 complete ones win)'],
  'books':['<span class="l">Designing Data-Intensive Applications</span> &mdash; Martin Kleppmann','<span class="l">Cracking the Coding Interview</span> &mdash; Gayle Laakmann McDowell',
    '<span class="l">Work Rules!</span> &mdash; Laszlo Bock','<span class="l">The Pragmatic Programmer</span> &mdash; Hunt &amp; Thomas','<span class="l">So Good They Can\'t Ignore You</span> &mdash; Cal Newport']},
 'pfa': {'abstracts':[
   'موتور دفترداری دوطرفه با تضمین exactly-once: دستورات idempotent، ژورنال فقط‌افزودنی و تطبیق قطعی. طراحی برای «پول هرگز نباید دوبار شمرده یا گم شود» — الگوی واقعی فین‌تک.',
   'جمع‌کننده و بیننده تریس تک‌باینری: دریافت OTLP، ذخیره در SQLite و مصورسازی گراف وابستگی سرویس‌ها. برای تیم‌های کوچکی که stack نظارتی کامل نمی‌خواهند.'],
  'qa':[ [('چرا فقط‌افزودنی به‌جای به‌روزرسانی موجودی؟','حسابرسی و بازپخش‌پذیری: هر موجودی از تاریخچه قابل محاسبه است؛ trade-off: مدل‌های خواندنی باید مشتق شوند.'),
    ('چطور با همزمانی روی یک حساب کنار آمدی؟','قفل سطح ردیف با ترتیب قطعی قفل‌گذاری + انزوای serializable در مسیر داغ؛ بنچمارک‌ها در ریپو.')],
   [('چرا SQLite برای تریس؟','تمرکز صادقانه: برای تیم‌های ۲ تا ۱۵ نفره، zero-ops بر مقیاس‌پذیری می‌چربد؛ حد تست‌شده ~۵ میلیون اسپن.'),
    ('سخت‌ترین باگ؟','clock skew بین سرویس‌ها که ترتیب اسپن را خراب می‌کرد؛ با ترکیب timestamp و ترتیب منطقی در UI حل شد — داستانی عالی برای مصاحبه.')]]},

},
# ============================ FRONTEND ============================
'frontend': {
 'teaser_en': 'React/TypeScript, web accessibility and performance; interfaces users love.',
 'fit': ('مناسب کسانی که هم چشم زیبایی‌شناسی دارند هم ذهن فنی؛ کسانی که از اینکه میلیون‌ها نفر روزانه با کارشان تعامل می‌کنند انرژی می‌گیرند. اگر جزئیات پیکسل‌ها و سرعت لود صفحه هر دو برایتان مهم است، فرانت‌اند انتخاب شماست.',
  'For people with both an aesthetic eye and an engineering mind &mdash; energized by millions interacting with your work daily. If pixel details and page-load speed both matter to you, frontend is your choice.'),
 'resume_fa': {
  'headline':'مهندس ارشد فرانت‌اند | React، TypeScript، پرفورمنس وب',
  'summary':'مهندس ارشد فرانت‌اند با <strong>۶+ سال</strong> تجربه در ساخت اپ‌های دسترس‌پذیر و سریع. امتیاز Lighthouse را از <strong>۵۴ به ۹۲</strong> رساندم، نرخ تبدیل چک‌اوت را <strong>۱۸٪</strong> افزایش دادم و دیزاین‌سیستمی ساختم که <strong>۴ تیم محصول</strong> از آن استفاده می‌کنند.',
  'skills_fa':['زبان‌ها و فریم‌ورک‌ها','استایل و دیزاین‌سیستم','کیفیت و پرفورمنس','شیوه‌ها'],
  'exp':[
   {'t':'مهندس ارشد فرانت‌اند','b':[
    'بازسازی جریان چک‌اوت با React/TypeScript و server components؛ افزایش نرخ تبدیل <strong>۱۷.۶٪</strong> و کاهش LCP از <strong>۳.۴ به ۱.۲ ثانیه</strong> در موبایل.',
    'ارتقای امتیاز Lighthouse سایت از <strong>۵۴ به ۹۲</strong> با pipeline تصویر، کداسپلیتینگ مسیر و رفع مشکلات INP؛ کاهش نرخ پرش ارگانیک <strong>۱۱٪</strong>.',
    'رهبری دیزاین‌سیستم (۲۸ کامپوننت، Storybook، تست رگرسیون بصری) با پذیرش <strong>۴ تیم محصول</strong>؛ کاهش ~۳۰٪ زمان ساخت UI برای قابلیت‌های جدید.',
    'راه‌اندازی ممیزی دسترس‌پذیری (WCAG 2.2 AA)؛ رفع <strong>۶۳</strong> نقض بحرانی و اجباری کردن پشتیبانی صفحه‌کلید/screen reader در تعریف «تمام‌شده».']},
   {'t':'مهندس فرانت‌اند','b':[
    'مهاجرت فروشگاه قدیمی jQuery (۱۲۰ هزار خط) به Vue 3 به‌صورت تدریجی و بدون توقف قابلیت‌ها؛ تحویل <strong>۱۹ انتشار</strong> هنگام مهاجرت.',
    'کاهش <strong>۴۱٪</strong> حجم باندل (۱.۱MB &rarr; ۶۴۰KB فشرده) با tree-shaking و lazy routes؛ بهبود ۱.۴ ثانیه‌ای time-to-interactive.']},
   {'t':'توسعه‌دهنده وب جونیور','b':[
    'تحویل <strong>۲۳ وب‌سایت کلاینتی</strong> (WordPress/React) با میانگین امتیاز SEO لighthouse <strong>۹۶</strong>.',
    'ساخت استارتر کیت کامپوننت داخلی که راه‌اندازی پروژه جدید را از ۲ روز به <strong>۳ ساعت</strong> رساند.']}],
  'projbrief':[{'n':'A11yKit','d':'ابزار دسترس‌پذیری React با اجرای CI — <strong>۲.۴ هزار star</strong>، ۲۴ قانون lint مپ‌شده به WCAG'},
   {'n':'WebVitals Dashboard','d':'داشبورد RUM خودمیزبان با معیارهای p75 میدانی و <strong>صفر اسکریپت شخص ثالث</strong>'}],
  'edu':[{'d':'کارشناسی مهندسی نرم‌افزار','n':'جزو ۵٪ برتر دوره'},
   {'d':'نانودگری فرانت‌اند (Udacity)','n':''}],
 },
 'guide_en': {
  'story':'Sara started at a small web agency; shipping 23 client sites gave her speed and adaptability. The turning point came when she realized &ldquo;a beautiful site is not enough &mdash; a fast, accessible one runs the business&rdquo;. That insight drove her toward performance and accessibility, and her open-source project (A11yKit) shows exactly that focus. Sara&rsquo;s pattern: build tools, publish them, and add a &ldquo;rare skill&rdquo; (Newport) to your career capital with every project.',
  'whys':['The summary hooks with three numbers (92 Lighthouse, 18% conversion, 4 teams) &mdash; exactly HBR&rsquo;s advice: concrete results over adjectives.',
    'Projects show &ldquo;specialization + impact&rdquo; (T-shape): an accessibility tool + a performance dashboard &mdash; two real product-team pain points.',
    'Every bullet is a &ldquo;marketing document&rdquo; (HBR): a user/business problem solved, not a tech list.',
    'Bold job titles and numbers feed the F-shaped reading pattern (Ladders study).'],
  'path':[
   {'phase':'Phase 0 &mdash; Web foundations','dur':'0&ndash;2 months','items':[
    'Semantic HTML, modern CSS (Flex/Grid), JavaScript to promises/async; practice daily.',
    'Build small sites with plain HTML/CSS/JS first (no framework) to understand the machinery.']},
   {'phase':'Phase 1 &mdash; React &amp; modern stack','dur':'2&ndash;5 months','items':[
    'React + TypeScript + Next.js; state management, routing, testing (Jest/RTL).',
    'Accessibility: learn WCAG 2.2 (A11yProject) and apply in every project.',
    '<span class="l">Refactoring UI</span> (Wathan) for design instinct.']},
   {'phase':'Phase 2 &mdash; Professionalism','dur':'3&ndash;5 months','items':[
    'Performance: Core Web Vitals, bundle analysis, Lighthouse CI; get your own site to 90+.',
    'Playwright E2E; Storybook and design systems.',
    'Build A11yKit and WebVitals Dashboard.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;4 months','items':[
    'Live portfolio + X&ndash;Y&ndash;Z resume; every project with a live demo link.',
    'Practice frontend interviews (greenfield build, medium algorithms, debugging real code).',
    'Tailor per posting (reflect each ad&rsquo;s React/Vue/Angular).']}],
  'build':{'A11yKit':['Start with 5 practical hooks (focus trap, live region, reduced motion) and test each.',
    'Build the ESLint plugin starting with the rules you violate most.',
    'Playwright runner in CI with a demo site of intentional violations.',
    'Docs with before/after examples &mdash; the docs ARE the product.'],
   'WebVitals Dashboard':['web-vitals collector snippet + storage endpoint.',
    'p75 aggregation queries per route/device in ClickHouse.',
    'Dashboard with budget alerts (e.g., LCP &gt; 2.5s).',
    'One-command docker-compose deploy + README screenshot tour.']},
  'stars':[{'q':'How did you make performance a team culture?','a':'<b>STAR:</b> mobile checkout had 3.4s LCP and the team blamed the server (S). I collected field (RUM) data showing 70% was frontend (T/A). Performance budgets went into the PR template; within two quarters LCP hit 1.2s and conversion rose 17.6% (R).'},
   {'q':'A design-vs-engineering disagreement?','a':'<b>STAR:</b> the designer wanted a heavy animation that would hurt INP (S). Instead of saying no, I built three implementations with cost/benefit and we chose via A/B data; both design and metrics won (R).'}],
  'check':['Live demo link for every project (not just repo)','Portfolio site Lighthouse &gt; 90','Tests written and green in CI',
    'Accessibility: keyboard and screen-reader tested','Contact details replaced','Zero typos','30-word summary with numbers','PDF checked'],
  'dont':['Don&rsquo;t list UI libraries just to fill space &mdash; depth beats breadth','No heavy graphics in the resume itself (simple layout, Ladders rule)',
    'Don&rsquo;t present unmodified tutorial projects as masterpieces','Don&rsquo;t stay silent on accessibility &mdash; it is your differentiator','Don&rsquo;t claim &ldquo;expert&rdquo; without project evidence'],
  'books':['<span class="l">Refactoring UI</span> &mdash; Adam Wathan &amp; Steve Schoger','A11yProject &amp; MDN accessibility guides',
    '<span class="l">Cracking the Coding Interview</span> (algorithms)','<span class="l">Work Rules!</span> &mdash; Laszlo Bock','<span class="l">Don\'t Make Me Think</span> &mdash; Steve Krug']},
 'pfa': {'abstracts':[
   'ابزار دسترس‌پذیری React: هوک‌های focus trap/live region، پلاگین ESLint با ۲۴ قانون و تست‌های Playwright که نقض‌های بحرانی را در CI متوقف می‌کنند. فلسفه: دسترس‌پذیری باید با ماشین اجرا شود، نه حافظه.',
   'داشبورد RUM خودمیزبان برای Core Web Vitals واقعی کاربران: جمع‌آوری web-vitals، تجمیع p75 در ClickHouse و هشدار بودجه. داده میدانی، نه آزمایشگاهی.'],
  'qa':[ [('چرا اجرای دسترس‌پذیری در CI به‌جای ممیزی دستی؟','ممیزی دستی مقیاس‌پذیر نیست و بی‌صدا regression می‌شود؛ اتوماسیون ۸۰٪ نقض‌های مکانیکی را می‌گیرد.'),
    ('دسترس‌پذیری در ویجت‌های پیچیده؟','الگوهای WAI-ARIA + تأیید با ابزارهای کمکی واقعی (VoiceOver، NVDA) — ابزار خودکار به‌تنهایی قابلیت استفاده را نمی‌سنجد.')],
   [('چرا p75 و نه میانگین؟','میانگین، دم رنج‌کشیده را پنهان می‌کند؛ خود گوگل برای Core Web Vitals از p75 استفاده می‌کند.'),
    ('مقایسه با ابزارهای تجاری؟','ابزارهای تجاری غنی‌تر ولی گران و سنگین‌اند؛ این ابزار کوچک و هدفمند است — دانستن اینکه چه چیزی نسازیم هم مهارت است.')]]},

},
# ============================ FULLSTACK ============================
'fullstack': {
 'teaser_en': 'End-to-end product ownership: from database to UI &mdash; startups&rsquo; favorite profile.',
 'fit': ('مناسب کسانی که می‌خواهند مالک کامل یک قابلیت باشند: از دیتابیس تا دکمه‌ای که کاربر می‌زند. اگر هم کد بک‌اند هم UI برایتان جذاب است و حوصلهٔ سروکار داشتن با کسب‌وکار را دارید، فول‌استک مسیر شماست — محبوب‌ترین پروفایل استارتاپ‌ها.',
  'For people who want full feature ownership: from the database to the button the user clicks. If both backend code and UI excite you, and you can stomach business context, full-stack is your path &mdash; startups&rsquo; favorite profile.'),
 'resume_fa': {
  'headline':'مهندس فول‌استک | Node.js، React، PostgreSQL، AWS',
  'summary':'مهندس فول‌استک با <strong>۶ سال</strong> تجربه در مالکیت end-to-end قابلیت‌های محصول در استارتاپ‌ها. ساخت پلتفرم B2B از <strong>صفر تا یک</strong> (اکنون <strong>۱.۴ میلیون پوند ARR</strong>)، کاهش <strong>۴۸٪</strong> زمان بارگذاری صفحه و تبدیل انتشار از هفتگی به <strong>درخواستی</strong>.',
  'skills_fa':['فرانت‌اند','بک‌اند','ابری و تحویل','شیوه‌های محصول'],
  'exp':[
   {'t':'مهندس فول‌استک','b':[
    'مالکیت ساخت محصول B2B از صفر تا یک (Next.js + NestJS + PostgreSQL) که اکنون <strong>۱.۴ میلیون پوند ARR</strong> از ۳۸ مشتری دارد.',
    'کاهش <strong>۴۸٪</strong> زمان بارگذاری میانه (۲.۹ &rarr; ۱.۵ ثانیه) با تنظیم SSR، pipeline تصویر و batching کوئری؛ افزایش ۱۲٪ تبدیل آزمایشی به پولی.',
    'ساخت سیستم صورتحساب + دسترسی‌ها (Stripe) با webhookهای idempotent؛ حذف ~۶ ساعت/هفته عملیات دستی مالی.',
    'معرفی feature flag و توسعه مبتنی بر trunk؛ تناوب انتشار از هفتگی به <strong>درخواستی</strong> با صفر rollback در ۸ ماه.']},
   {'t':'مهندس نرم‌افزار','b':[
    'ساخت UI زمان‌بندی (React) و API (Node.js) برای پزشکان با <strong>۳,۲۰۰ کاربر</strong>؛ کاهش ۲۲٪ زمان تکمیل وظیفه در تست‌های کاربردپذیری.',
    'طراحی pipeline لاگ ممیزی مطابق الزامات حکمرانی داده NHS؛ عبور از اولین ممیزی خارجی با <strong>صفر یافته</strong>.']},
   {'t':'توسعه‌دهنده جونیور','b':[
    'تحویل <strong>۱۴ وب‌سایت و اپ کوچک</strong> برای کسب‌وکارهای محلی؛ نگه‌داشت ۱۰۰٪ مشتریان در ۱۲ ماه.']}],
  'projbrief':[{'n':'FeatureFlow','d':'سرویس feature flag متن‌باز با ارزیابی محلی <strong>کمتر از ۳ میلی‌ثانیه</strong> و رد کامل تغییرات'}],
  'edu':[{'d':'کارشناسی علوم کامپیوتر','n':'First Class'}],
 },
 'guide_en': {
  'story':'Daniel started with small freelance jobs in Leeds &mdash; 14 projects for local businesses. There he learned a product is not just code; customer satisfaction means responsible delivery. At Meridian Health Tech he met NHS data-governance constraints, and at Orbit Labs he owned a 0&rarr;1 product end-to-end. Daniel&rsquo;s pattern for you: build complete end-to-end skill first, then claim product ownership &mdash; &ldquo;control demands capital&rdquo; (Newport).',
  'whys':['X&ndash;Y&ndash;Z at its best: &ldquo;0&rarr;1 product + &pound;1.4M ARR&rdquo; &mdash; a number that stops any recruiter.',
    'Frontend/backend skills + &ldquo;product ownership&rdquo; is exactly the T-shape startups want.',
    'FeatureFlow solves a real small-team problem &mdash; the &ldquo;craftsman mindset&rdquo; (Newport) in action.'],
  'path':[
   {'phase':'Phase 0 &mdash; Complete basics','dur':'0&ndash;3 months','items':[
    'HTML/CSS/JS + one backend language (Node or Python) + SQL; connect all three in one small project.',
    'Git, dev environment, command line; HTTP and REST fundamentals.']},
   {'phase':'Phase 1 &mdash; Modern frameworks','dur':'3&ndash;6 months','items':[
    'React + Next.js and NestJS/Express; layered architecture, unit/e2e tests.',
    'Auth (JWT/session), test payments (Stripe test mode), state management.']},
   {'phase':'Phase 2 &mdash; Cloud &amp; delivery','dur':'3&ndash;4 months','items':[
    'Real deployment on AWS/Vercel; CI/CD, Docker; simple monitoring.',
    'Build FeatureFlow &mdash; the flagship project of this path.']},
   {'phase':'Phase 3 &mdash; Product &amp; market','dur':'2&ndash;4 months','items':[
    'Ship one small real product (even 10 real users = resume gold).',
    'X&ndash;Y&ndash;Z resume; practice interviews focused on &ldquo;product design + technical&rdquo;.',
    'Tailor per posting (startups want ownership; big firms want depth).']}],
  'build':{'FeatureFlow':['Flag model + admin API with full audit log.',
    'TypeScript SDK with local evaluation and cache.',
    'React dashboard: rollout percentages, targeting rules, kill switch.',
    'docker demo with sample app; load-test the SDK and publish numbers.']},
  'stars':[{'q':'How did you take a 0&rarr;1 product to revenue?','a':'<b>STAR:</b> the startup had an MVP but no customers (S). I took end-to-end technical ownership and ran 26 customer interviews (T/A). The workflow feature was redesigned; the product reached 38 customers and &pound;1.4M ARR (R).'},
   {'q':'Why build feature flags yourself?','a':'Budget and customer-data privacy. But the fuller answer: building it taught me flags are a socio-technical tool &mdash; half deployment safety, half team confidence to ship fast.'}],
  'check':['One product/project with real users (even small)','All links live','Numbers explainable','Product-design practice (feature prioritization)','PDF and formatting checked','Real contact details substituted'],
  'dont':['Don&rsquo;t show breadth without depth &mdash; own at least one deep area','Don&rsquo;t headline unmodified tutorial projects','Don&rsquo;t exaggerate product ownership (behavioral interviews expose it)','Don&rsquo;t clutter: 1&ndash;2 pages suffice'],
  'books':['<span class="l">The Lean Startup</span> &mdash; Eric Ries','<span class="l">Designing Data-Intensive Applications</span> &mdash; Kleppmann',
    '<span class="l">Cracking the Coding Interview</span>','<span class="l">Work Rules!</span>','<span class="l">So Good They Can\'t Ignore You</span>']},
 'pfa': {'abstracts':[
   'سرویس feature flag خودمیزبان: rollout درصدی، هدف‌گیری کاربر، kill switch فوری. SDK با ارزیابی محلی (کمتر از ۳ms) و لاگ ممیزی کامل — «چه کسی این را ساعت ۲ شب روشن کرد؟» یک کوئری درجه‌یک است.'],
  'qa':[ [('چرا به‌جای متغیر محیطی؟','env var نیاز به deploy دارد و rollout درصدی/هدف‌گیری ندارد؛ flagها deploy را از release جدا می‌کنند.'),
    ('چطور از بدهی flag جلوگیری می‌کنی؟','تاریخ انقضا + گزارش هفتگی flagهای کهنه؛ در تیم قبلی‌ام ۳۱ flag در یک کوارتر حذف شد.')]]},

},
# ============================ MOBILE ============================
'mobile': {
 'teaser_en': 'Flutter/React Native and native apps &mdash; an evergreen market on mobile.',
 'fit': ('مناسب کسانی که می‌خواهند محصولشان در جیب مردم باشد و از کار روی دستگاه واقعی لذت می‌برند. اگر به جزئیات تجربه موبایل (لمس، آفلاین، باتری، اعلان) حساسید و حاضرید چرخه انتشار استور را تحمل کنید، موبایل مسیر شماست.',
  'For people who want their product in users&rsquo; pockets and enjoy real-device work. If you care about mobile UX details (touch, offline, battery, notifications) and can handle store release cycles, mobile is your path.'),
 'resume_fa': {
  'headline':'مهندس موبایل | Flutter، React Native، Swift',
  'summary':'مهندس موبایل با <strong>۵+ سال</strong> تجربه در انتشار اپ‌های Flutter و React Native با <strong>۵۰۰ هزار+ نصب</strong>. کاهش <strong>۷۴٪</strong> نرخ کرش، بهبود <strong>۴۱٪</strong> زمان اجرای سرد و ارتقای امتیاز استور از <strong>۳.۶ به ۴.۷</strong>.',
  'skills_fa':['موبایل','کیفیت و انتشار','اتصالات بک‌اند','شیوه‌ها'],
  'exp':[
   {'t':'مهندس موبایل','b':[
    'بازسازی کیف پول مشتریان با Flutter (<strong>۵۰۰ هزار+ نصب</strong>)؛ کاهش <strong>۴۱٪</strong> زمان اجرای سرد (۳.۲ &rarr; ۱.۹ ثانیه) با بارگذاری معوق و تنظیم isolate.',
    'کاهش نرخ کرش از <strong>۲.۱٪ به ۰.۵۵٪</strong> (۷۴٪-) با ریتم منظم triage در Sentry و مهاجرت null-safety.',
    'ارتقای امتیاز Play Store از <strong>۳.۶ به ۴.۷</strong> با حلقه بازخورد درون‌برنامه‌ای و رفع ۱۰ مشکل برتر گزارش‌شده در دو چرخه انتشار.']},
   {'t':'توسعه‌دهنده React Native','b':[
    'تحویل اپ فروش میدانی (offline-first با sync SQLite) برای <strong>۲۴۰ ویزیتور</strong>؛ کاهش ۲۸٪ زمان ثبت سفارش.',
    'ساخت کتابخانه کامپوننت مشترک iOS/Android که زمان ساخت صفحه جدید را از ۲ روز به ~۴ ساعت رساند.']},
   {'t':'توسعه‌دهنده جونیور اندروید','b':[
    'توسعه ۳ اپ Kotlin (سفارش غذا، وفاداری) با مجموع <strong>۱۸۰ هزار نصب</strong>؛ مالک ماژول پرداخت.']}],
  'projbrief':[{'n':'OfflineSync','d':'لایه sync آفلاین مبتنی بر CRDT برای Flutter/RN — ساخته‌شده برای بازارهای کم‌اتصال، <strong>۱.۱ هزار star</strong>'}],
  'edu':[{'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Nima started in Tehran with food-delivery apps and saw that a large share of his users had weak connectivity &mdash; that very problem became his specialty: mobile that survives network loss. Moving to London, he applied his skill at larger scale (a wallet with half a million installs). Nima&rsquo;s pattern: find a real problem, go deep, and turn it into a rare skill with an open-source project.',
  'whys':['Mobile-specific, tangible numbers: installs, crash rate, store rating &mdash; exactly what mobile hirers understand.',
    'OfflineSync solves low-connectivity market problems &mdash; &ldquo;impact + specialization&rdquo; in one project.',
    'Exact job title and grouped skills win the first 7 seconds (Ladders).'],
  'path':[
   {'phase':'Phase 0 &mdash; Foundations','dur':'0&ndash;2 months','items':['One language: Dart (Flutter) or Kotlin/Swift; OOP and state basics.','Mobile project structure, page lifecycle, emulator/real device.']},
   {'phase':'Phase 1 &mdash; Real app','dur':'3&ndash;5 months','items':['Build a complete app: auth, list, detail, offline mode, push.','State management (Bloc/Redux), unit and UI tests.','Internal release (TestFlight/Play Internal) &mdash; experience the release cycle.']},
   {'phase':'Phase 2 &mdash; Mobile professionalism','dur':'3&ndash;5 months','items':['Performance: profiling, cold start, battery; Crashlytics/Sentry.','Mobile accessibility (TalkBack/VoiceOver).','Build OfflineSync or equivalent.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;4 months','items':['At least one real app on a store (or public beta).','Resume with store numbers; tailor per Flutter/RN/native posting.','Interview practice: mobile architecture, state management, offline scenarios.']}],
  'build':{'OfflineSync':['Design the local change log on SQLite.','Delta sync protocol with retry/backoff; test flaky networks.','CRDT merge for supported types + conflict-inspector UI.','Flutter + RN bindings, sample app on 2G emulator, GIF README.']},
  'stars':[{'q':'How did you cut crash rate by 74%?','a':'<b>STAR:</b> the wallet app had 2.1% crash rate and 3.6 rating (S). I instituted a weekly Sentry triage ritual, null-safety migration and rewrote 12 crash-heavy modules (T/A). Crash hit 0.55% and rating 4.7 (R).'},
   {'q':'Challenges of offline-first apps?','a':'The worst bug is silent user-data loss. That is why CRDT and chaos testing: in interviews I walk through the trade-offs in detail.'}],
  'check':['At least one installable/accessible app (store link or TestFlight)','Install and crash numbers explainable','Short video/GIF of the app in portfolio','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t list 20 libraries without real apps','Don&rsquo;t exaggerate ownership of team apps','Don&rsquo;t use cluttered graphic resume templates (ATS + 7-second rule)','Don&rsquo;t present copied course exercises as &ldquo;personal projects&rdquo;'],
  'books':['<span class="l">Flutter in Action</span> / <span class="l">React Native in Action</span>','<span class="l">High Performance Mobile Apps</span> &mdash; Garg',
    '<span class="l">Cracking the Coding Interview</span>','<span class="l">Work Rules!</span>']},
 'pfa': {'abstracts':[
   'موتور sync برای اپ‌های موبایل در بازارهای کم‌اتصال: نوشتن local-first، sync دلتایی پس‌زمینه و ادغام CRDT تا کاربر هرگز داده از دست ندهد. آفلاین حاشیه نیست؛ واقعیت روزانه میلیون‌ها کاربر است.'],
  'qa':[ [('چرا CRDT و نه سرور به‌عنوان حقیقت مطلق؟','کاربران میدانی ساعت‌ها آفلاین کار می‌کنند؛ مدل‌های server-wins کار آن‌ها را بی‌صدا دور می‌ریزند. هزینه CRDT (فضا) با compaction مدیریت می‌شود.'),
    ('تست رفتار آفلاین؟','ماتریس شرایط شبکه در CI (2G/3G/airplane) + تست‌های chaos که sync را وسط انتقال می‌کشند.')]]},

},
# ============================ SWE ============================
'swe': {
 'teaser_en': 'The classic software engineer role &mdash; your gateway to top companies.',
 'fit': ('مناسب کسانی که می‌خواهند پایه‌های مهندسی‌شان محکم باشد و در هر صنعتی کار پیدا کنند. اگر از الگوریتم، طراحی تمیز و کد قابل‌نگهداری لذت می‌برید و می‌خواهید دروازه ورود به بهترین شرکت‌ها را باز کنید، این نقش کلاسیک برای شماست.',
  'For people who want rock-solid engineering foundations and portability across industries. If algorithms, clean design and maintainable code excite you and you want a door into top companies, this classic role is yours.'),
 'resume_fa': {
  'headline':'مهندس نرم‌افزار | Java، Python، سیستم‌های توزیع‌شده',
  'summary':'مهندس نرم‌افزار با <strong>۴+ سال</strong> تجربه در تیم‌های پلتفرم و محصول. مالکیت میکروسرویس پرداخت با <strong>۹ میلیون پوند/ماه</strong> تراکنش، کاهش <strong>۶۸٪</strong> زمان استقرار و رشد ۳ مهندس جونیور تا استقلال.',
  'skills_fa':['مبانی','سیستم‌ها','ابزارها','حرفه‌ای‌گری'],
  'exp':[
   {'t':'مهندس نرم‌افزار','b':[
    'مالکیت میکروسرویس بازپرداخت با <strong>۹ میلیون پوند/ماه</strong> تراکنش؛ ۶ ماه بدون حادثه severity-1 با تست قرارداد و rollout مرحله‌ای.',
    'کاهش <strong>۶۸٪</strong> زمان استقرار (۴۲ &rarr; ۱۳ دقیقه) با موازی‌سازی pipeline CI و حذف تست‌های ناپایدار.',
    'مربی‌گری ۳ مهندس جونیور؛ هر سه در اولین کوارتر مستقل قابلیت منتشر کردند (میانگین: <strong>۱۱ هفته</strong>).']},
   {'t':'مهندس نرم‌افزار جونیور','b':[
    'ساخت سرویس زمان‌بندی job داخلی (Java/Kafka) با پردازش <strong>۱.۲ میلیون job/روز</strong> و ۹۹.۹٪ تکمیل.',
    'رفع دسته‌ای از باگ‌های خرابی داده (race در retry) که ~۴۰ تیکت پشتیبانی/کوارتر تولید می‌کرد؛ تیکت‌ها به زیر ۳ رسید.']},
   {'t':'کارآموز مهندسی نرم‌افزار','b':[
    'اتوماسیون تریاژ رگرسیون تست با پایتون؛ صرفه‌جویی <strong>۶ ساعت/هفته</strong> تیم QA؛ دریافت پیشنهاد همکاری دائم.']}],
  'projbrief':[{'n':'AlgoVisual','d':'مصورسازی تعاملی <strong>۳۰+ الگوریتم</strong> و ساختارداده &mdash; تسلط از طریق آموزش'}],
  'edu':[{'d':'کارشناسی علوم کامپیوتر','n':'First Class Honours'}],
 },
 'guide_en': {
  'story':'Leila struggled with a race-condition bug at DataForge and learned that a real engineer understands root causes, not just ships features. Fixing that bug (40 tickets/quarter down to 3) became her first big resume line. Today she owns a payments service and has grown three juniors. Leila&rsquo;s pattern: go deep, take ownership, and make teaching part of your job.',
  'whys':['The classic SWE role emphasizes solid foundations: algorithms, design, quality &mdash; exactly what big firms test in structured interviews.',
    'Bullets show &ldquo;ownership&rdquo; (&pound;9M/month wallet, zero severity-1 incidents) &mdash; Bock&rsquo;s &ldquo;emergent leadership&rdquo; in action.',
    'AlgoVisual builds skill AND shows teaching/communication &mdash; two criteria at once.'],
  'path':[
   {'phase':'Phase 0 &mdash; Core knowledge','dur':'0&ndash;3 months','items':['One language (Java or Python) to advanced level; data structures &amp; algorithms (CLRS or CCI).','Networking basics, OS, Git. Daily practice.']},
   {'phase':'Phase 1 &mdash; Professional engineering','dur':'3&ndash;6 months','items':['Serious testing (TDD), code review, design patterns.','Build a layered service with database and message queue.','CS50 / <span class="l">The Pragmatic Programmer</span>.']},
   {'phase':'Phase 2 &mdash; Distributed systems','dur':'3&ndash;6 months','items':['Kafka, Redis, microservices; <span class="l">Designing Data-Intensive Applications</span>.','Build AlgoVisual; contribute to open source.']},
   {'phase':'Phase 3 &mdash; Hiring','dur':'2&ndash;4 months','items':['Full CCI review; weekly mock interviews.','X&ndash;Y&ndash;Z resume; tailor per posting.','Behavioral practice with STAR stories.']}],
  'build':{'AlgoVisual':['Implement 10 core algorithms in pure TS with tests.','Canvas step-renderer with play/pause/step controls.','Complexity cards + pseudocode sync; add 20 more algorithms.','Deploy + share with study groups; collect feedback.']},
  'stars':[{'q':'Tell me about the race condition you fixed','a':'<b>STAR:</b> ~40 support tickets per quarter from data corruption in retries (S). I added locking and rewrote retry logic with idempotency (A). Tickets fell below 3 and the pattern spread to other services (R).'},
   {'q':'How did you grow three juniors?','a':'Weekly pair programming + right-sized task cards + fast, kind feedback. All three shipped independently in their first quarter &mdash; my best achievement so far.'}],
  'check':['Algorithms genuinely strong (test before claiming)','Projects complete and documented','Ownership experience (even small-scale) written clearly','Real contact details','PDF with no font/link issues'],
  'dont':['Don&rsquo;t write adjectives about &ldquo;teamwork&rdquo; &mdash; give examples (HBR)','Don&rsquo;t sacrifice quality for project count','Don&rsquo;t oversell the degree over real experience (grades stop mattering after 2 years &mdash; Work Rules!)','Don&rsquo;t write any number without an internal source'],
  'books':['<span class="l">Cracking the Coding Interview</span> &mdash; McDowell','<span class="l">Designing Data-Intensive Applications</span> &mdash; Kleppmann',
    '<span class="l">Clean Code</span> &mdash; Robert C. Martin','<span class="l">Work Rules!</span> &mdash; Bock','<span class="l">So Good They Can\'t Ignore You</span> &mdash; Newport']},
 'pfa': {'abstracts':[
   'مصورسازی تعاملی ۳۰+ الگوریتم (مرتب‌سازی، گراف، درخت، DP) با تحلیل پیچیدگی و کارت مرور سریع مصاحبه. ساختنش مرا مجبور کرد هر الگوریتم را واقعاً بفهمم — بهترین روش آمادگی مصاحبه.'],
  'qa':[ [('چرا مصورسازی به‌جای فقط LeetCode؟','حل مسئله یک بار از مصاحبه ردت می‌کند؛ درک عمیق مرکب می‌شود. ساخت مصورساز نیازمند اثبات درستی بود — مهارتی متفاوت و عمیق‌تر.'),
    ('کدام الگوریتم بیشتر یادت داد؟','برنامه‌نویسی پویا: دیدن پرشدن جدول سلول‌به‌سلول، «زیرمسئله‌های همپوشان» را ملموس کرد.')]]},

},
# ============================ QA ============================
'qa': {
 'teaser_en': 'Quality engineering: test automation, CI quality gates and quality culture.',
 'fit': ('مناسب کسانی که ذهن کاوشگر و شک‌ساز دارند و از «پیدا کردن راه‌های شکستن» لذت می‌برند. اگر دقیق، صبور و سیستماتیک هستید و می‌خواهید نگهبان کیفیت محصول باشید، مهندسی تست مسیر مدرن و پرتقاضای این نقش است.',
  'For people with an exploratory, skeptical mindset who enjoy finding ways things break. If you are precise, patient and systematic and want to be the guardian of product quality, QA engineering is the modern, in-demand version of this path.'),
 'resume_fa': {
  'headline':'مهندس اتوماسیون تست | Playwright، Selenium، گیت‌های کیفیت CI',
  'summary':'مهندس اتوماسیون تست با <strong>۵+ سال</strong> تجربه در تبدیل کیفیت به pipeline. اتوماسیون <strong>۷۴٪</strong> از سوئیت رگرسیون (چرخه انتشار از <strong>۵ به ۲ روز</strong>)، کاهش <strong>۵۲٪</strong> باگ‌های فرارکرده و ساخت گیت‌های کیفیت پذیرفته‌شده در سطح سازمان.',
  'skills_fa':['اتوماسیون','CI و کیفیت','فرایندها','پلتفرم‌ها'],
  'exp':[
   {'t':'مهندس اتوماسیون تست','b':[
    'اتوماسیون <strong>۷۴٪</strong> سوئیت رگرسیون (Playwright + تست API)؛ کاهش زمان تأیید انتشار از <strong>۵ به ۲ روز</strong>.',
    'معرفی گیت‌های کیفیت در CI (پوشش، بودجه flake، تست قرارداد)؛ کاهش <strong>۵۲٪</strong> باگ‌های فرارکرده نسبت به سال قبل.',
    'ساخت ربات تشخیص flake که تست‌های ناپایدار را خودکار قرنطینه می‌کند؛ کاهش نرخ flake از <strong>۱۱٪ به ۱.۸٪</strong>.']},
   {'t':'مهندس تست (دستی &rarr; اتوماسیون)','b':[
    'نوشتن اولین سوئیت E2E (Cypress، ۲۳۰ سناریو) برای محصول زمان‌بندی بالینی؛ کشف <strong>۱۹ باگ severity-2+</strong> پیش از انتشار در سال اول.',
    'ترویج shift-left: حضور در برنامه‌ریزی اسپرینت و افزودن الزامات تست‌پذیری؛ کاهش ~۴۰٪ بازکاری آیتم‌های بدتعریف‌شده.']},
   {'t':'تست‌نویس نرم‌افزار','b':[
    'تست ۳ انتشار موبایل/ماه روی ۱۲ پروفایل دستگاه؛ نگارش استراتژی ماتریس دستگاه که هنوز استفاده می‌شود.']}],
  'projbrief':[{'n':'FlakeGuard','d':'تشخیص و قرنطینه خودکار تست‌های ناپایدار — نرخ flake در استفاده واقعی از <strong>۱۱٪ به ۱.۸٪</strong>'}],
  'edu':[{'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Yasin started with manual mobile testing and got tired of the device matrix; his first automation script turned a full day of work into 20 minutes. From there his path became &ldquo;quality engineering&rdquo;: from test strategy to org-wide quality gates. Yasin&rsquo;s lesson: a good tester builds tools and changes culture &mdash; not just finds bugs.',
  'whys':['QA today is &ldquo;quality engineering&rdquo;, not manual checking; the resume deliberately emphasizes automation and engineering quality for the modern market.',
    'Numbers (74% automation, 52% fewer escaped defects) are written in product-managers&rsquo; language.',
    'FlakeGuard solves a universal CI pain &mdash; instantly &ldquo;rare and valuable&rdquo; (Newport).'],
  'path':[
   {'phase':'Phase 0 &mdash; Understanding testing','dur':'0&ndash;2 months','items':['Testing fundamentals: test types, bug lifecycle, test-case design.','Programming basics (Python) &mdash; automation is impossible without code.']},
   {'phase':'Phase 1 &mdash; Automation','dur':'2&ndash;5 months','items':['Playwright or Selenium; web E2E with page-object model.','API testing (Postman/REST Assured); SQL for data validation.','Write 50 real test cases against a demo site.']},
   {'phase':'Phase 2 &mdash; Quality engineering','dur':'3&ndash;5 months','items':['CI: run tests in GitHub Actions with quality gates.','Performance testing (k6) and contract testing (Pact).','Build FlakeGuard.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume in &ldquo;business language&rdquo; (release time, escaped defects).','Interview practice: test strategy for an imaginary product.','ISTQB Foundation/Advanced certification.']}],
  'build':{'FlakeGuard':['Pytest plugin: outcome recording, re-run policy, classification heuristics.','Quarantine mechanism + GitHub Action.','Grafana report (stability trends per team).','Docs + case-study README section with real numbers.']},
  'stars':[{'q':'How did you build a quality culture?','a':'<b>STAR:</b> teams distrusted red builds and ignored tests (S). I introduced flake budgets and automatic quarantine with weekly transparency reports (A). CI trust returned, flake fell 11%&rarr;1.8%, escaped defects dropped 52% (R).'},
   {'q':'A developer who won&rsquo;t accept a bug?','a':'Data and empathy: reproduction video, logs, and my root-cause guess &mdash; then &ldquo;shall we look together?&rdquo;. The goal is not winning; it is product quality.'}],
  'check':['At least one real automation project with numeric report','Up-to-date certifications','Resume in business language (not just tools)','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t brand yourself &ldquo;manual tester&rdquo; &mdash; the market wants quality engineers','Don&rsquo;t list tools without projects','Don&rsquo;t blame dev teams in bug descriptions (professionalism)','Don&rsquo;t shrink your real impact &mdash; write it with numbers'],
  'books':['<span class="l">Lessons Learned in Software Testing</span> &mdash; Kaner','<span class="l">Continuous Delivery</span> &mdash; Humble &amp; Farley',
    '<span class="l">Explore It!</span> &mdash; Hendrickson','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'تحلیل‌گر پایداری تست: اجرای مجدد تست‌های شکست‌خورده در انزوا، طبقه‌بندی خطا (محصول/تست/زیرساخت)، قرنطینه خودکار flake و گزارش هفتگی. تست‌های ناپایدار، اعتماد به کل سوئیت را می‌خورند.'],
  'qa':[ [('قرنطینه تست، مشکلات را پنهان نمی‌کند؟','هرگز بی‌صدا نیست: هر قرنطینه یک issue با مالک و SLA است. flake پنهان بدتر است — تیم‌ها دیگر به build قرمز توجه نمی‌کنند.'),
    ('چطور خطا را طبقه‌بندی می‌کنی؟','ترکیب سیگنال‌ها: نتیجه اجرای مجدد، امضای خطا، حساسیت زمانی و commitهای اخیر مرتبط — اکیورسی توضیح‌پذیر.')]]},

},
# ============================ DEVOPS ============================
'devops': {
 'teaser_en': 'CI/CD, Kubernetes and reliability &mdash; among the highest-paid infra paths.',
 'fit': ('مناسب کسانی که هم مهندسی دوست دارند هم عملیات؛ کسانی که از خودکارسازی کارهای تکراری و ساختن پلتفرم برای تیم‌های دیگر انرژی می‌گیرند. اگر شبکه/لینوکس/ابر برایتان جذاب است و حاضرید on-call باشید، DevOps/SRE یکی از پردرآمدترین مسیرهاست.',
  'For people who like both engineering and operations &mdash; energized by automating toil and building platforms for other teams. If networking/Linux/cloud attract you and you accept on-call, DevOps/SRE is among the best-paid paths.'),
 'resume_fa': {
  'headline':'مهندس DevOps / SRE | کوبرنتیز، Terraform، AWS، Observability',
  'summary':'مهندس DevOps/SRE با <strong>۶+ سال</strong> تجربه در اجرای پلتفرم‌های تولیدی در مقیاس بزرگ. ارتقای uptime به <strong>۹۹.۹۷٪</strong>، کاهش <strong>۶۳٪</strong> زمان بازیابی، صرفه‌جویی <strong>۷۸ هزار پوند/سال</strong> در ابر و تبدیل استقرار از ماهانه به <strong>۳۰+ در روز</strong>.',
  'skills_fa':['پلتفرم','تحویل','مشاهده‌پذیری','قابلیت اطمینان'],
  'exp':[
   {'t':'مهندس ارشد DevOps','b':[
    'بازسازی پلتفرم روی کوبرنتیز (EKS) با GitOps (ArgoCD)؛ تناوب استقرار از <strong>ماهانه به ۳۰+ در روز</strong> با rollout تدریجی.',
    'تعریف SLO و error budget برای ۱۴ سرویس؛ بهبود uptime به <strong>۹۹.۹۷٪</strong> و کاهش <strong>۶۳٪</strong> MTTR (از ۵۴ به ۲۰ دقیقه).',
    'اجرای برنامه فین‌اپس: right-sizing، spot و چرخه حیات storage؛ کاهش <strong>۷۸ هزار پوند/سال</strong> (۲۲٪) بدون افت ظرفیت.',
    'طراحی فرایند فرماندهی حادثه و رهبری ۲۰+ postmortem؛ نصف شدن نرخ تکرار حوادث بزرگ.']},
   {'t':'مهندس DevOps','b':[
    'مهاجرت ۶۰+ workload از EC2 به کانتینر با زیرساخت Terraform؛ کاهش زمان آماده‌سازی محیط از ۳ روز به <strong>۲۵ دقیقه</strong>.',
    'ساخت stack مشاهده‌پذیری (Prometheus/Grafana/OTel) برای ۴ تیم؛ کاهش <strong>۵۸٪</strong> نویز هشدارها با بازبینی کیفیت سیگنال.']},
   {'t':'مدیر سیستم','b':[
    'مدیریت ۱۲۰+ سرور لینوکس؛ اتوماسیون پچ و تأیید بکاپ با Ansible؛ حذف ~۱۰ ساعت/هفته عملیات دستی.']}],
  'projbrief':[{'n':'KubeCostLab','d':'آزمایشگاه بهینه‌سازی هزینه کوبرنتیز — آموزش <strong>۶۰+ مهندس</strong>، میانگین <strong>۳۰٪ صرفه‌جویی</strong>'}],
  'edu':[{'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Pouya wrestled with 120 Linux servers at Zenith Telecom; automating patching and backups was his first engineering &ldquo;lever&rdquo;. Then he learned modern infrastructure means &ldquo;infrastructure as code&rdquo; and moved into Kubernetes and GitOps. Today he designs SLOs and spoke at SREcon. Pouya&rsquo;s pattern: upgrade yourself from &ldquo;maintainer&rdquo; to &ldquo;platform builder&rdquo;.',
  'whys':['SRE/DevOps speaks &ldquo;reliability&rdquo;: uptime, MTTR, error budgets &mdash; exactly what engineering managers understand.',
    'CKA/AWS Pro certificates genuinely carry hiring weight in this path (unlike some tracks).',
    'KubeCostLab builds skill AND shows teaching/communication &mdash; a winning combination.'],
  'path':[
   {'phase':'Phase 0 &mdash; Linux &amp; networking','dur':'0&ndash;3 months','items':['Deep Linux (systemd, networking, Bash/Python scripting).','Networking: TCP/IP, DNS, TLS; Docker.']},
   {'phase':'Phase 1 &mdash; Cloud &amp; IaC','dur':'3&ndash;5 months','items':['AWS core (VPC, EC2, S3, IAM, RDS) with real free-tier practice.','Terraform; build repeatable environments.','CI/CD with GitHub Actions.']},
   {'phase':'Phase 2 &mdash; Kubernetes &amp; reliability','dur':'4&ndash;6 months','items':['Kubernetes (CKA curriculum); Helm, ArgoCD.','Observability: Prometheus/Grafana/OpenTelemetry; SLO design.','Build KubeCostLab; home k8s lab.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume with reliability numbers (uptime, MTTR, cost).','Interview practice: live incident troubleshooting drills.','Finish CKA/AWS certifications.']}],
  'build':{'KubeCostLab':['Terraform lab cluster with deliberately wasteful defaults.','Cost-reporting scripts (Prometheus metrics to cost model).','5 optimization modules (rightsizing, spot, autoscaling, storage, namespaces).','Workshop README with exercises and expected savings per module.']},
  'stars':[{'q':'How did you reach 99.97% uptime?','a':'<b>STAR:</b> the payments service had frequent micro-outages and no formal SLO (S). I defined SLI/SLO for 14 services and wired error budgets into release decisions (A). Uptime reached 99.97% and MTTR fell 63% (R).'},
   {'q':'Worst incident you commanded?','a':'A 40-minute midnight outage from a bad migration; I was incident commander, managed comms and divided roles. The blameless postmortem became the company template; recurrence halved.'}],
  'check':['Real k8s/cloud lab (can demo live)','Certifications','Reliability numbers in resume','Genuine willingness for on-call (be honest)','PDF checked'],
  'dont':['Don&rsquo;t list tools without real scenarios (the classic DevOps mistake)','In troubleshooting interviews don&rsquo;t guess without method &mdash; process beats answers','Don&rsquo;t gloss over on-call and incidents; honesty about hardship is professionalism','Don&rsquo;t write &ldquo;expert&rdquo; for tools you haven&rsquo;t broken and fixed'],
  'books':['<span class="l">Site Reliability Engineering</span> (Google SRE Book, free)','<span class="l">The Phoenix Project</span> &mdash; Gene Kim',
    '<span class="l">Designing Data-Intensive Applications</span> &mdash; Kleppmann','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'آزمایشگاه عملی بهینه‌سازی هزینه کوبرنتیز: کلاستر عمدتاً هدردهنده بساز، سپس با ابزارها درستش کن — rightsizing، spot، autoscaling، storage. هر ماژول با عدد قبل/بعد تمام می‌شود. فین‌اپس ۳۰٪ ابزار است و ۷۰٪ فرهنگ.'],
  'qa':[ [('چرا ریپوی کارگاه و نه ابزار SaaS؟','هدف آموزش آگاهی هزینه به مهندسان است — ابزارها عوض می‌شوند، ذهنیت می‌ماند. برگزاری کارگاه برای ۶۰+ مهندس هم مهارت ارتباطی را نشان می‌دهد.'),
    ('بزرگ‌ترین غافلگیری در بهینه‌سازی هزینه؟','محیط‌های غیرتولیدی بیکار در شب — یک سیاست زمان‌بندی به‌تنهایی ۱۸٪ صرفه‌جویی کرد. ارزان‌ترین بهینه‌سازی، خاموش کردن است.')]]},

},
# ============================ APPSEC ============================
'appsec': {
 'teaser_en': 'Security in the development lifecycle: secure SDLC, app pen-testing, DevSecOps.',
 'fit': ('مناسب کسانی که ذهن کنجکاو مهاجم دارند ولی اخلاق مدافع؛ کسانی که می‌خواهند قبل از هکرها آسیب‌پذیری‌ها را پیدا کنند. اگر هم توسعه را می‌فهمید هم امنیت را دوست دارید، این ترکیب کمیاب و بسیار پرتقاضاست.',
  'For people with an attacker&rsquo;s curiosity but a defender&rsquo;s ethics &mdash; wanting to find vulnerabilities before hackers do. If you understand development AND love security, this rare combination is in high demand.'),
 'resume_fa': {
  'headline':'مهندس امنیت نرم‌افزار | Secure SDLC، Threat Modeling، DevSecOps',
  'summary':'مهندس امنیت نرم‌افزار با <strong>۶+ سال</strong> تجربه در جاسازی امنیت در pipelineهای تحویل. کاهش <strong>۶۷٪</strong> آسیب‌پذیری‌های بحرانی، معرفی تهدیدسنجی در <strong>۹ تیم</strong> و ساخت گیت‌های امنیتی که <strong>۹۲٪</strong> مشکلات پرریسک را پیش از تولید متوقف می‌کنند.',
  'skills_fa':['امنیت اپلیکیشن','مهارت‌های تهاجمی','DevSecOps','زبان‌ها و پلتفرم‌ها'],
  'exp':[
   {'t':'مهندس امنیت نرم‌افزار','b':[
    'جاسازی گیت‌های امنیتی (SAST، SCA، secrets) در CI/CD برای ۱۱ pipeline؛ <strong>۹۲٪</strong> یافته‌های پرریسک اکنون پیش از تولید متوقف می‌شوند.',
    'رهبری کارگاه‌های تهدیدسنجی برای <strong>۹ تیم محصول</strong> (STRIDE)؛ کاهش <strong>۶۷٪</strong> آسیب‌پذیری‌های بحرانی نسبت به سال قبل.',
    'ساخت برنامه قهرمانان امنیت (۲۳ مهندس آموزش‌دیده)؛ کاهش زمان انتظار بازبینی امنیتی از ۶ روز به <strong>کمتر از ۱ روز</strong>.']},
   {'t':'تحلیلگر امنیت (مسیر AppSec)','b':[
    'انجام <strong>۴۰+</strong> تست نفوست وب/API برای کلاینت‌های فین‌تک و سلامت؛ گزارش‌های قابل‌تکرار با امتیاز وضوح ۴.۸ از ۵ از سوی توسعه‌دهندگان.',
    'توسعه چک‌لیست تست مبتنی بر OWASP که به متدولوژی استاندارد شرکت تبدیل شد.']},
   {'t':'توسعه‌دهنده جونیور','b':[
    'ساخت ابزارهای داخلی با پایتون؛ کشف و رفع یک آسیب‌پذیری IDOR در API داخلی — رویدادی که مسیر شغلی‌ام را به امنیت تغییر داد.']}],
  'projbrief':[{'n':'ThreatCanvas','d':'ابزار تهدیدسنجی مشارکتی STRIDE — تهدیدها به‌صورت آیتم بک‌لاگ خروجی می‌گیرند، <strong>۳۰+ جلسه</strong>'}],
  'edu':[{'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Hannah was first a developer until she found an IDOR vulnerability in their internal tool; that moment taught her &ldquo;security is not a feature; it is part of engineering&rdquo;. She moved into security consulting, ran 40+ penetration tests, and now embeds security into team pipelines at Helix Payments. Hannah&rsquo;s pattern: start security from within development &mdash; your dev experience is a security engineer&rsquo;s biggest advantage.',
  'whys':['Security is one of the few fields where skill evidence (pentest reports, open-source tools, OSCP) maps directly to resume lines.',
    'Bullets combine &ldquo;risk reduction + team enablement&rdquo; &mdash; the two faces of modern security.',
    'The career story (developer &rarr; security) is realistic and emulable.'],
  'path':[
   {'phase':'Phase 0 &mdash; Technical base','dur':'0&ndash;3 months','items':['Deep networking and Linux; one language (Python) to read/write real code.','OWASP Top 10 through free labs (OWASP WebGoat, Juice Shop).']},
   {'phase':'Phase 1 &mdash; Application security','dur':'3&ndash;6 months','items':['Burp Suite and web pentesting (PortSwigger Web Security Academy &mdash; free and excellent).','SAST/SCA tools (Semgrep, Trivy); secure code review.','Professional reporting: a security consultant&rsquo;s most important skill.']},
   {'phase':'Phase 2 &mdash; DevSecOps &amp; architecture','dur':'3&ndash;5 months','items':['Threat modeling (STRIDE); assess a real architecture.','Security gates in CI; policy as code.','Build ThreatCanvas.']},
   {'phase':'Phase 3 &mdash; Market','dur':'3&ndash;6 months','items':['OSCP or Security+ (based on level and budget).','Resume with numeric &ldquo;risk reduction&rdquo;; tailor per AppSec/Pentest/DevSecOps posting.','Interview practice: explain one security finding from A to Z.']}],
  'build':{'ThreatCanvas':['Component/trust-boundary diagram editor.','STRIDE rule engine mapped to components.','Markdown/Jira export with severity templates.','Realistic demo model (payment flow) + step-by-step README.']},
  'stars':[{'q':'How did you make security appealing to product teams?','a':'<b>STAR:</b> teams saw threat modeling as extra work and reports gathered dust (S). I turned threat-model output into backlog items and ran short STRIDE workshops (A). Critical bugs fell 67% and security-review wait dropped from 6 days to under 1 (R).'},
   {'q':'The IDOR that changed your path?','a':'In an internal tool, other users&rsquo; data was reachable by changing an ID. I reported it, fixed it, and volunteered to review the security of later tools &mdash; that habit became my job.'}],
  'check':['Personal security lab (Juice Shop etc.)','At least one sample pentest report (no real data leaked)','Valid, relevant certifications','You know legal/ethical limits of pentesting','PDF checked'],
  'dont':['Never pentest without authorization (it is illegal)','Don&rsquo;t name consulting clients without permission','Don&rsquo;t write &ldquo;hacker&rdquo; without professional context &mdash; the word scares HR','Don&rsquo;t present offensive skills without ethical responsibility'],
  'books':['<span class="l">The Web Application Hacker\'s Handbook</span> &mdash; Stuttard &amp; Pinto','<span class="l">Threat Modeling: Designing for Security</span> &mdash; Adam Shostack',
    '<span class="l">OWASP Testing Guide</span> (free)','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'ابزار تهدیدسنجی مشارکتی: معماری را یک‌بار بکش، چک‌لیست STRIDE برای هر کامپوننت تولید کن و الزامات امنیتی قابل اجرا به بک‌لاگ بفرست. تهدیدسنجی وقتی می‌میرد که سند شود؛ اینجا تیکت می‌شود.'],
  'qa':[ [('چرا ابزار موجود نه؟','ابزارهای موجود سنگین‌اند یا فقط دیاگرام‌اند؛ قطعه گمشده تبدیل تهدید به کار بک‌لاگ بود. build-vs-buy به من scope صادقانه یاد داد.'),
    ('چطور امنیت را به تیم محصول می‌فروشی؟','به زبان ریسک و سرعت: تهدیدسنجی در فاز طراحی ساعت‌ها هزینه دارد؛ همان نقص در تولید هفته‌ها. و هرگز شرمنده‌سازی توسعه‌دهندگان — خودم یکی بودم.')]]},
},
}
