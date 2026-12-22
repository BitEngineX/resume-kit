# -*- coding: utf-8 -*-
# Translations for management & architecture track (5 roles).
TR = {

# ============================ ARCHITECT ============================
'architect': {
 'teaser_en': 'Designing complex systems: high-level decisions and long-term vision.',
 'fit': ('مناسب کسانی که از تصمیم‌های بزرگ و پیچیده لذت می‌برند و ذهن سیستمی دارند. اگر می‌خواهید به‌جای یک سرویس، کل سیستم را طراحی کنید و تصمیم‌هایی بگیرید که سال‌ها اثر دارد، معماری نرم‌افزار اوج مسیر فنی است.',
  'For people who enjoy big, complex decisions with systems thinking. If you want to design whole systems (not one service) and make decisions with years-long effects, software architecture is the peak of the technical path.'),
 'resume_fa': {
  'headline':'معمار نرم‌افزار (Solution/Enterprise) | معماری سیستم‌های توزیع‌شده',
  'summary':'معمار نرم‌افزار با <strong>۱۲+ سال</strong> تجربه در طراحی سیستم‌های سازمانی. طراحی معماری ۸ سرویس حیاتی با <strong>۹۹.۹۹٪</strong> availability، رهبری مهاجرت مونولیت به میکروسرویس با کاهش <strong>۴۰٪</strong> زمان انتشار و تعریف استانداردهای معماری پذیرفته‌شده در ۵ تیم.',
  'skills_fa':['معماری','سیستم‌های توزیع‌شده','رهبری فنی','حاکمیت'],
  'exp':[
   {'t':'معمار نرم‌افزار','b':[
    'طراحی معماری <strong>۸ سرویس حیاتی</strong> (میکروسرویس + event-driven) با availability ۹۹.۹۹٪ و تأخیر p99 <strong>زیر ۲۰۰ میلی‌ثانیه</strong>.',
    'رهبری مهاجرت مونولیت ۱۲ ساله به میکروسرویس (فازبندی ۱۸‌ماهه)؛ کاهش <strong>۴۰٪</strong> زمان انتشار و صفر قطعی کسب‌وکار در حین مهاجرت.',
    'تعریف استانداردهای معماری (ADRها، templateها، review process) پذیرفته‌شده در <strong>۵ تیم</strong>؛ کاهش ۵۵٪ تصمیم‌های معماری متناقض.']},
   {'t':'معمار راه‌حل','b':[
    'طراحی راه‌حل‌های فنی برای ۱۲+ مشتری سازمانی؛ نرخ پذیرش طراحی اولیه ۸۹٪.',
    'ساخت الگوهای معماری قابل استفاده مجدد (auth، پرداخت، اعلان)؛ کاهش ~۳۰٪ زمان توسعه سرویس جدید.']},
   {'t':'لید فنی','b':[
    'رهبری تیم ۸ نفره مهندسی؛ مربی‌گری ۵ مهندس ارشد که ۳ نفرشان لید شدند.',
    'طراحی و اجرای پلتفرم پرداخت با <strong>۹۹.۹۸٪</strong> uptime در اوج ترافیک جمعه سیاه (۴ برابر نرمال).']},
   {'t':'مهندس نرم‌افزار','b':[
    'پیاده‌سازی سرویس‌های هسته‌ای در DataForge؛ کار روی اولین معماری event-driven تیم.']}],
  'projbrief':[{'n':'ArchPattern','d':'کتابخانه الگوهای معماری با ADR — تصمیم‌های معماری را از بحث به سند تبدیل کرد'}],
  'edu':[{'d':'کارشناسی ارشد مهندسی نرم‌افزار','n':'Distinction'},
   {'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Kamran&rsquo;s first big project was a 12-year-old monolith that &ldquo;nobody dared touch&rdquo;; migrating it over 18 months (zero business outages) taught him that architecture is 20% design and 80% human decisions. Today he defines ADR standards for 5 teams. Kamran&rsquo;s pattern: architecture is not about drawing boxes &mdash; it is about decision-making and leading.',
  'whys':['Architecture is written in &ldquo;decisions and governance&rdquo;: availability, latency, standards &mdash; the resume leads with exactly that.',
    'The monolith-to-microservices story (zero outages, 40% faster releases) is a real &ldquo;emergent leadership&rdquo; example.',
    'ArchPattern (ADRs) shows &ldquo;decision documentation discipline&rdquo; &mdash; the key skill of a real architect.'],
  'path':[
   {'phase':'Phase 0 &mdash; Deep engineering','dur':'0&ndash;3 years','items':['Multiple real projects (backend/infra); real production incidents.','Data structures, algorithms, databases; professional experience.']},
   {'phase':'Phase 1 &mdash; Distributed systems','dur':'1&ndash;2 years','items':['<span class="l">Designing Data-Intensive Applications</span> (deep reading); CAP, consistency, queues.','System design (real designs, trade-offs documented).','Architecture patterns (microservices, event-driven, CQRS).']},
   {'phase':'Phase 2 &mdash; Leadership &amp; governance','dur':'1&ndash;2 years','items':['ADRs and decision documentation; architecture review processes.','Technical leadership (mentoring, stakeholder management).','Build ArchPattern.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume with decisions and impacts (not tool lists).','Interview practice: system design + trade-off reasoning.','Tailor per Enterprise/Solution/Platform architect posting.']}],
  'build':{'ArchPattern':['Extract 10 real architecture patterns (each with ADR: context, decision, consequences).','Reference implementation per pattern (one repo + docs).','Real trade-off analysis (when to use / not use).','Publish as open source; invite feedback and grow.']},
  'stars':[{'q':'How did you migrate the monolith with zero outages?','a':'<b>STAR:</b> a 12-year-old monolith with 300k+ lines; no one dared touch it (S). I designed an 18-month phased migration with strangler pattern + parallel runs (A). Zero business outages, release time down 40% (R).'},
   {'q':'A wrong architectural decision and its fix?','a':'I once chose microservices for a small team &mdash; operational complexity nearly killed us. We consolidated to a modular monolith: the right choice for that team size. Honest discussion of this failure has won me more interviews than successes.'}],
  'check':['Real architectural decisions with ADRs','Production incidents and lessons learned','Distributed systems knowledge (CAP, consistency)','Technical leadership experience','PDF checked'],
  'dont':['Don&rsquo;t present architecture as &ldquo;drawing boxes&rdquo; &mdash; it is decision-making and trade-offs','Don&rsquo;t choose fashionable architecture without context','Don&rsquo;t ignore &ldquo;the human side&rdquo; &mdash; architecture fails from people, not tech','Don&rsquo;t hide failed decisions &mdash; honesty is an architect&rsquo;s skill'],
  'books':['<span class="l">Designing Data-Intensive Applications</span> &mdash; Kleppmann','<span class="l">Software Architecture: The Hard Parts</span> &mdash; Ford et al.',
    '<span class="l">Fundamentals of Software Architecture</span> &mdash; Richards &amp; Ford','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'کتابخانه الگوهای معماری: ۱۰ الگو، هرکدام با ADR (context، decision، consequences) و پیاده‌سازی مرجع. تفاوت با کتاب‌ها: هر الگو در پروژه واقعی آزموده شده و «کی استفاده نکن» هم مستند است.'],
  'qa':[ [('ADR چیست و چرا مهم است؟','Architecture Decision Record: سند سبک که تصمیم، context و پیامدهایش را ثبت می‌کند. بدون ADR، تیم‌ها تصمیم‌ها را فراموش می‌کنند و دوباره بحث می‌کنند. ۵۵٪ کاهش تصمیم‌های متناقض با ADR در تجربه من.'),
    ('میکروسرویس یا مونولیت؟','بستگی به اندازه تیم، بلوغ عملیاتی و محدودیت‌ها دارد. برای تیم کوچک، مونولیت مدولار معمولاً برنده است — یک بار خودم اشتباه کردم و این را در مصاحبه صادقانه تعریف می‌کنم.')]]},

},
# ============================ SOLUTIONS ============================
'solutions': {
 'teaser_en': 'The bridge between product and customer: pre-sales, demos and customer success.',
 'fit': ('مناسب کسانی که هم فنی‌اند هم اجتماعی — یکی از کمیاب‌ترین ترکیب‌ها. اگر می‌توانید فناوری را به مشتری توضیح دهید، دمو بسازید و راه‌حل طراحی کنید، مهندسی راه‌حل مسیر پردرآمد و پرتنوع شماست.',
  'For people who are both technical and social &mdash; one of the rarest combinations. If you can explain technology to customers, build demos and design solutions, solutions engineering is your high-pay, high-variety path.'),
 'resume_fa': {
  'headline':'مهندس راه‌حل / فروش فنی | Pre-Sales، Solution Architecture، موفقیت مشتری',
  'summary':'مهندس راه‌حل با <strong>۸+ سال</strong> تجربه در فروش فنی محصولات SaaS. کمک به بستن <strong>۴.۲ میلیون پوند</strong> ARR سالانه، افزایش نرخ موفقیت دمو از ۳۲٪ به <strong>۵۸٪</strong> با چارچوب دموی نیازمحور و کاهش <strong>۴۵٪</strong> زمان راه‌اندازی مشتری.',
  'skills_fa':['فنی','فروش','ارتباطات','راه‌حل'],
  'exp':[
   {'t':'مهندس ارشد راه‌حل','b':[
    'همکاری فنی در چرخه‌های فروش سازمانی؛ کمک به بستن <strong>۴.۲ میلیون پوند ARR</strong> سالانه با نرخ موفقیت فنی ۷۱٪.',
    'ساخت چارچوب دموی نیازمحور (تست اکتشافی &rarr; دمو سفارشی &rarr; PoC)؛ افزایش نرخ موفقیت دمو از ۳۲٪ به <strong>۵۸٪</strong>.',
    'طراحی راه‌حل‌های فنی سفارشی برای ۲۸ مشتری سازمانی (یکپارچه‌سازی، SSO، migration)؛ رضایت مشتری <strong>۴.۹/۵</strong>.']},
   {'t':'مهندس راه‌حل','b':[
    'کاهش <strong>۴۵٪</strong> زمان راه‌اندازی مشتری با خودکارسازی provisioning و مستندسازی playbookها.',
    'پشتیبانی فنی از ۴۰+ فرصت فروش در فصل؛ تولید <strong>۱۲</strong> مطالعه موردی مشتری.']},
   {'t':'مشاور ابری','b':[
    'ارزیابی مهاجرت ابری برای ۱۵+ مشتری SMB؛ طراحی roadmap کاهش ریسک و هزینه با ROI شفاف.']},
   {'t':'مهندس نرم‌افزار','b':[
    'توسعه سرویس‌های سلامت در Meridian Health Tech؛ پایه فنی مسیر مشاوره-به-مشتری.']}],
  'projbrief':[{'n':'DemoForge','d':'چارچوب دموی نیازمحور — تبدیل دموهای «فیچرمحور» به گفتگوهای راه‌حل‌محور'}],
  'edu':[{'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Armin started with technical support and noticed the best salespeople were those who &ldquo;understood the customer&rsquo;s problem, not the product&rsquo;s features&rdquo;. He learned pre-sales, built a demo framework, and at Vendia took his win rate from 32% to 58%. Armin&rsquo;s pattern: if you are technical and love communication, solutions engineering is a hidden gem.',
  'whys':['Solutions engineering is defined by &ldquo;win rate + ARR + customer satisfaction&rdquo; &mdash; the resume leads with those numbers.',
    'DemoForge (needs-based demos) is a transferable, demonstrable framework.',
    'The rare &ldquo;technical + communication&rdquo; combo is deep career capital (Newport).'],
  'path':[
   {'phase':'Phase 0 &mdash; Technical base','dur':'0&ndash;6 months','items':['One technical domain (cloud/infra/software) to professional level.','APIs, databases, networking; hands-on labs.']},
   {'phase':'Phase 1 &mdash; Communication &amp; sales','dur':'3&ndash;5 months','items':['Presentation and demo skills (public speaking); SPIN/Challenger sales.','Technical writing (proposals, docs); storytelling.','Build DemoForge.']},
   {'phase':'Phase 2 &mdash; Enterprise','dur':'3&ndash;5 months','items':['PoC management; security reviews (SOC2, SSO, compliance).','Solutions architecture (integration, migration); customer success.','Enterprise sales cycles.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume with win rate/ARR/satisfaction; certifications.','Interview practice: live demo + explaining a technical concept simply.','Tailor per SE/Pre-sales/Solutions posting.']}],
  'build':{'DemoForge':['Discovery question bank (20+ per need category).','Demo templates with &ldquo;before/after&rdquo; stories per persona.','PoC success criteria templates.','Case study: convert one &ldquo;feature tour&rdquo; demo to a needs-based one (with recording).']},
  'stars':[{'q':'How did you raise demo win rate to 58%?','a':'<b>STAR:</b> demos were feature tours; win rate was 32% (S). I built DemoForge: discovery interview &rarr; custom demo &rarr; PoC with clear success criteria (A). Win rate hit 58% and ARR grew &pound;4.2M annually (R).'},
   {'q':'A customer saying &ldquo;it&rsquo;s too expensive&rdquo;?','a':'Price is usually value not understood. &ldquo;What does this cost you today?&rdquo; &mdash; 90% of the time there&rsquo;s a real cost (people, downtime, lost opportunity) they haven&rsquo;t calculated. Quantify value, then talk price.'}],
  'check':['Real technical experience (not just sales talk)','Communication evidence (talks, videos, strong writing)','Demo experience (even internal)','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t present solutions engineering as &ldquo;just sales&rdquo; &mdash; the technical depth matters','Don&rsquo;t show off tech to customers &mdash; solve problems','Don&rsquo;t hide from technical questions &mdash; &ldquo;I&rsquo;ll find out&rdquo; is a valid answer','Don&rsquo;t exaggerate win rates &mdash; references exist'],
  'books':['<span class="l">The Challenger Sale</span> &mdash; Dixon &amp; Adamson','<span class="l">SPIN Selling</span> &mdash; Neil Rackham',
    '<span class="l">Demo to Win</span> &mdash; Michael Cannon','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'چارچوب دموی نیازمحور: بانک سؤالات اکتشافی، تمپلیت‌های دمو per persona، معیارهای موفقیت PoC و ضبط دموهای نمونه. یک چارچوب قابل انتقال به هر تیم فروش فنی.'],
  'qa':[ [('چرا به‌جای «فیچر تور»؟','مشتری فیچر نمی‌خرد؛ راه‌حل می‌خرد. دموی نیازمحور ۵۸٪ برد دارد vs ۳۲٪ تور فیچر — عددی که در تجربه من تکرار شده.'),
    ('بدترین دموی عمرت؟','جعبه پرینتری که ۲۰ دقیقه بالا نیامد (واقعی!). از آن به بعد قانون «قبل از دمو تست کن» را در DemoForge گنجاندم — قوانین خوب از شکست‌ها می‌آیند.')]]},

},
# ============================ PROJECT MANAGER ============================
'projectmanager': {
 'teaser_en': 'Leading technical projects to timely, on-budget delivery.',
 'fit': ('مناسب کسانی که از نظم دادن به هرج‌ومرج لذت می‌برند و می‌توانند هم با مهندسان حرف بزنند هم با مدیران. اگر سازمان‌دهی، ارتباطات و حل تعارض برایتان طبیعی است، مدیریت پروژه مسیر پایدار و پرتقاضای شماست.',
  'For people who enjoy bringing order to chaos and can speak with both engineers and executives. If organization, communication and conflict resolution come naturally to you, project management is your stable, in-demand path.'),
 'resume_fa': {
  'headline':'مدیر پروژه فنی | Agile، Scrum، تحویل به‌موقع',
  'summary':'مدیر پروژه فنی با <strong>۹+ سال</strong> تجربه در تحویل پروژه‌های نرم‌افزاری. تحویل <strong>۲۳ پروژه</strong> با ۹۱٪ به‌موقع و در بودجه، کاهش <strong>۳۵٪</strong> زمان چرخه تحویل با بهبود فرایند Agile و مدیریت بودجه سالانه <strong>۲.۸ میلیون پوند</strong>.',
  'skills_fa':['تحویل','Agile','ارتباطات','فرایند'],
  'exp':[
   {'t':'مدیر ارشد پروژه','b':[
    'تحویل <strong>۲۳ پروژه</strong> نرم‌افزاری با نرخ ۹۱٪ به‌موقع/در بودجه؛ مدیریت بودجه سالانه <strong>۲.۸ میلیون پوند</strong>.',
    'بهبود فرایند Agile تیم (کشف موانع، WIP limits، چرخه بازخورد)؛ کاهش <strong>۳۵٪</strong> زمان چرخه تحویل.',
    'رهبری پروژه بحرانی (تأخیر ۲ ماهه ارث‌برده) با بازیابی برنامه و تحویل با ۹ روز تأخیر به‌جای ۲ ماه؛ رضایت ذینفعان ۴.۶/۵.']},
   {'t':'مدیر پروژه','b':[
    'مدیریت ۶ تیم چندتخصصی (۴۰+ نفر) در پروژه‌های هم‌زمان؛ کاهش <strong>۲۸٪</strong> وابستگی‌های blocked با dependency mapping.',
    'ساخت گزارش‌دهی اجرایی (dashboards + risk registers)؛ کاهش جلسات وضعیت از ۵ به ۲ در هفته.']},
   {'t':'هماهنگ‌کننده پروژه','b':[
    'هماهنگی ۳ پروژه زیرساختی در Zenith Telecom؛ ساخت اولین risk register تیم.']},
   {'t':'تحلیل‌گر جونیور کسب‌وکار','b':[
    'تحلیل فرایندهای کسب‌وکار و مستندسازی الزامات در CityNet؛ شروع مسیر مدیریت پروژه.']}],
  'projbrief':[{'n':'DeliveryOS','d':'سیستم عملیات تحویل (risk + dependency + report) — نجات‌دهنده پروژه‌های بحرانی'}],
  'edu':[{'d':'کارشناسی مدیریت صنعتی','n':''}],
 },
 'guide_en': {
  'story':'Leila started as Scrum Master and realized &ldquo;process without empathy is bureaucracy&rdquo;. The turning point was a 2-month-delayed project she rescued (delivered with 9 days of delay). At Helix she manages &pound;2.8M annual budgets and 23 projects. Leila&rsquo;s pattern: project management is 20% process, 80% people and communication.',
  'whys':['PMs are valued by &ldquo;on-time, budget, satisfaction&rdquo; numbers &mdash; the resume leads with 91% on-time and &pound;2.8M.',
    'The crisis-recovery story (2 months &rarr; 9 days) is a real &ldquo;leadership in crisis&rdquo; example.',
    'DeliveryOS systematizes the discipline &mdash; beyond a tool, a way of thinking.'],
  'path':[
   {'phase':'Phase 0 &mdash; Foundations','dur':'0&ndash;3 months','items':['Scrum/Agile basics (Scrum.org); applied Kanban.','Project management fundamentals (PMBOK/PRINCE2 Foundation).']},
   {'phase':'Phase 1 &mdash; Real experience','dur':'3&ndash;6 months','items':['Manage a real project (even volunteer/open-source).','Risk and dependency management; stakeholder communication.','Jira/Asana/Monday (real use).']},
   {'phase':'Phase 2 &mdash; Specialization','dur':'3&ndash;5 months','items':['Scale (SAFe/LeSS concepts); budget and capacity management.','Build DeliveryOS; data-driven reporting.','PMP/PSM II certification.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume with project numbers (scope, time, cost, satisfaction).','Interview practice: crisis scenarios and prioritization.','Tailor per Technical PM/Delivery/Program Manager posting.']}],
  'build':{'DeliveryOS':['Risk register with scoring and automated escalation rules.','Dependency map visualization (team/feature/blocker).','Executive reports (traffic-light + trend) auto-generated.','Runbook: how to rescue a delayed project (your own case study).']},
  'stars':[{'q':'How did you rescue a 2-month-delayed project?','a':'<b>STAR:</b> inherited a critical project delayed 2 months and with team morale collapsed (S). I re-scoped with the business (MVP-first), mapped dependencies and removed blockers (A). Delivered with 9 days of delay; stakeholder satisfaction 4.6/5 (R).'},
   {'q':'How do you handle a developer missing deadlines?','a':'First ask &ldquo;why&rdquo; &mdash; usually it&rsquo;s hidden dependency or unclear scope, not laziness. I remove the blocker, or re-scope. Punishment culture produces hidden delays; psychological safety produces honest forecasts.'}],
  'check':['Real project numbers (on-time %, budget, satisfaction)','Certifications (PSM/CSM/PMP)','One real crisis-recovery story','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t write &ldquo;I managed the project&rdquo; &mdash; write &ldquo;I delivered X with Y result&rdquo;','Don&rsquo;t reduce PM to meetings and Gantt charts','Don&rsquo;t exaggerate budget numbers &mdash; they verify','Don&rsquo;t hide failures &mdash; recovery stories are gold'],
  'books':['<span class="l">Scrum: The Art of Doing Twice the Work in Half the Time</span> &mdash; Jeff Sutherland','<span class="l">The Phoenix Project</span> &mdash; Kim et al.',
    '<span class="l">Crucial Conversations</span> &mdash; Patterson et al.','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'سیستم عملیات تحویل: risk register با امتیازدهی و escalation خودکار، نقشه وابستگی‌ها، گزارش‌های اجرایی و runbook نجات پروژه‌های بحرانی. روش‌شناسی مستندشده با مطالعه موردی واقعی.'],
  'qa':[ [('DeliveryOS چه چیزی را حل می‌کند؟','پروژه‌ها از تأخیر نمی‌میرند؛ از دیده‌نشدن ریسک می‌میرند. امتیازدهی ریسک + escalation خودکار یعنی ریسک دو هفته قبل از بحران دیده می‌شود.'),
    ('چطور برنامه تأخیرخورده را نجات می‌دهی؟','سه گام: re-scope با کسب‌وکار (MVP-first)، نقشه وابستگی و حذف blockerها، و گزارش‌دهی صادقانه هفتگی. کل جزئیات در runbook به‌صورت مطالعه موردی مستند است.')]]},

},
# ============================ PRODUCT MANAGER ============================
'productmanager': {
 'teaser_en': 'Defining the &ldquo;what&rdquo; and &ldquo;why&rdquo; of products: strategy, prioritization and impact.',
 'fit': ('مناسب کسانی که می‌خواهند تصمیم بگیرند «چه چیزی بسازیم و چرا». اگر ترکیبی از تفکر تجاری، همدلی با کاربر و درک فنی دارید و از تحلیل داده و تصمیم‌گیری سخت لذت می‌برید، مدیریت محصول مسیر تأثیرگذار شماست.',
  'For people who want to decide &ldquo;what to build and why&rdquo;. If you combine business thinking, user empathy and technical understanding, and enjoy data analysis and hard decisions, product management is your impactful path.'),
 'resume_fa': {
  'headline':'مدیر محصول (Product Manager) | استراتژی محصول، رشد، تحلیل داده',
  'summary':'مدیر محصول با <strong>۷+ سال</strong> تجربه در هدایت محصولات B2B SaaS. رهبری محصول با <strong>۲.۴ میلیون پوند ARR</strong>، افزایش <strong>۳۴٪</strong> نرخ فعال‌سازی کاربران و کاهش <strong>۴۸٪</strong> churn با بازطراحی جریان onboarding.',
  'skills_fa':['استراتژی','تحلیل','رشد','رهبری'],
  'exp':[
   {'t':'مدیر ارشد محصول','b':[
    'رهبری محصول B2B SaaS با <strong>۲.۴ میلیون پوند ARR</strong> و ۱,۲۰۰ مشتری؛ مسئول نقشه راه و استراتژی قیمت‌گذاری.',
    'رهبری بازطراحی onboarding (progressive disclosure + quick start)؛ کاهش <strong>۴۸٪</strong> churn در ۹۰ روز اول.',
    'ساخت چارچوب اولویت‌بندی (RICE + opportunity scoring)؛ کاهش <strong>۵۲٪</strong> ویژگی‌های کم‌استفاده در نقشه راه.']},
   {'t':'مدیر محصول','b':[
    'تحویل ۱۴ ویژگی اصلی با میانگین <strong>۱.۸ برابر</strong> بهبود متریک هدف؛ افزایش ۳۴٪ نرخ فعال‌سازی کاربران جدید.',
    'رهبری تحقیق کاربر (۴۰+ مصاحبه) و تحلیل رقابتی؛ کشف فرصت بازار به ارزش ۶۰۰ هزار پوند.']},
   {'t':'تحلیل‌گر محصول','b':[
    'ساخت درخت معیار محصول و داشبورد تصمیم‌گیری؛ کاهش ۳۰٪ زمان تصمیم‌گیری تیم محصول.']}],
  'projbrief':[{'n':'RoadmapKit','d':'چارچوب نقشه راه محصول (اولویت‌بندی + ارتباطات) — کاهش <strong>۵۲٪</strong> ویژگی‌های بی‌استفاده'}],
  'edu':[{'d':'کارشناسی ارشد مدیریت بازرگانی (MBA)','n':''},
   {'d':'کارشناسی مهندسی صنایع','n':''}],
 },
 'guide_en': {
  'story':'Hossein started as product analyst and built the metric tree; then he realized &ldquo;good product management is 40% saying no&rdquo;. At Helix he led a product with &pound;2.4M ARR and cut 90-day churn 48% with an onboarding redesign. Hossein&rsquo;s pattern: great PMs are data-driven and user-empathetic at once.',
  'whys':['PMs are defined by &ldquo;business impact&rdquo;: ARR, churn, activation &mdash; the resume speaks those numbers.',
    'RoadmapKit (&ldquo;saying no&rdquo; framework) shows prioritization maturity &mdash; the rarest PM skill.',
    'Analyst &rarr; PM is the most realistic PM entry path in the market.'],
  'path':[
   {'phase':'Phase 0 &mdash; Product foundations','dur':'0&ndash;3 months','items':['Product thinking (<span class="l">Inspired</span>, Cagan); business models.','Metrics (activation, retention, LTV); basic data analysis (SQL).']},
   {'phase':'Phase 1 &mdash; Research &amp; execution','dur':'3&ndash;5 months','items':['User research (interviews, surveys); A/B testing.','Roadmap building; prioritization (RICE, Kano).','Build RoadmapKit.']},
   {'phase':'Phase 2 &mdash; Strategy &amp; leadership','dur':'3&ndash;5 months','items':['Product strategy (positioning, pricing, go-to-market).','Stakeholder management; engineering/design collaboration.','Executive communication; business cases.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume with product impact (metrics, results).','Interview practice: product sense + analytical questions + case study.','Tailor per PM/Senior PM/Group PM posting.']}],
  'build':{'RoadmapKit':['Prioritization framework (RICE + opportunity scoring) with real scoring.','Roadmap templates (quarterly, theme-based) + communication guides.','Case study: kill 3 &ldquo;low-value&rdquo; features and reallocate resources (documented).','Publish as open source; grow through feedback.']},
  'stars':[{'q':'How did you cut 90-day churn 48%?','a':'<b>STAR:</b> 90-day churn was 23% and onboarding was a 9-step form (S). 40 user interviews + funnel data showed drop-off at steps 3-5 (A). Redesigned onboarding (progressive disclosure + quick start) cut churn 48% in 6 months (R).'},
   {'q':'How do you say no to a powerful stakeholder?','a':'With data and empathy: &ldquo;I understand why this matters; here&rsquo;s our data on impact&hellip;&rdquo;. With RICE scoring and the metric tree, no becomes a shared decision, not a personal one. RoadmapKit is exactly this framework.'}],
  'check':['Real product impact (metrics, results)','Both analytical and user-research skills','Strategic thinking (not just execution)','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t write &ldquo;I managed the roadmap&rdquo; &mdash; write &ldquo;I achieved X with Y impact&rdquo;','Don&rsquo;t ignore data &mdash; modern PMs are data-driven','Don&rsquo;t just execute &mdash; think strategy','Don&rsquo;t forget &ldquo;saying no&rdquo; &mdash; it is the PM&rsquo;s main skill'],
  'books':['<span class="l">Inspired</span> &mdash; Marty Cagan','<span class="l">Continuous Discovery Habits</span> &mdash; Teresa Torres',
    '<span class="l">Lean Analytics</span> &mdash; Croll &amp; Yoskovitz','<span class="l">Escaping the Build Trap</span> &mdash; Melissa Perri']},
 'pfa': {'abstracts':[
   'چارچوب نقشه راه محصول: اولویت‌بندی RICE + opportunity scoring، تمپلیت‌های ارتباطات و مطالعه موردی «ویژگی کم‌ارزش را بکش». تمرکز بر «نه گفتن» — مهارت اصلی PM.'],
  'qa':[ [('چرا RoadmapKit روی «نه گفتن» تمرکز دارد؟','چون ۴۰٪ کار PM نه گفتن است. ویژگی کم‌ارزش، منابع تیم را از فرصت‌های بزرگ می‌دزدد — با چارچوب اولویت‌بندی، نه گفتن تصمیم مشترک می‌شود.'),
    ('PM داده‌محور یا کاربرمحور؟','هر دو — و این تضاد نیست. داده «چه اتفاقی می‌افتد» را می‌گوید، تحقیق کاربر «چرا». تصمیم خوب محصول بدون هر دو ناقص است.')]]},

},
# ============================ CONSULTANT ============================
'consultant': {
 'teaser_en': 'Diagnosing, designing and delivering technology solutions for businesses.',
 'fit': ('مناسب کسانی که هم فنی‌اند هم اجتماعی و از حل مسئلهٔ کسب‌وکار لذت می‌برند. اگر می‌توانید مشکل مشتری را قبل از راه‌حل بفهمید، ROI را با خودش تعریف کنید و اجرایش کنید، مشاورهٔ IT مسیر متنوع و پرنفوذ شماست.',
  'For people who are technical and social and enjoy solving business problems. If you can understand the client&rsquo;s problem before the solution, define ROI with them and deliver it, IT consulting is your varied, influential path.'),
 'resume_fa': {
  'headline':'کارشناس / مشاور IT | استراتژی فناوری، مهاجرت ابری، اتوماسیون',
  'summary':'مشاور IT با <strong>۹+ سال</strong> تجربه در مشاوره به کسب‌وکارهای کوچک و سازمان‌ها. تحویل <strong>۴۵+ پروژه</strong> با میانگین بازگشت سرمایه <strong>۳.۱ برابر</strong> در سال اول، اتوماسیون عملیات مشتریان با صرفه‌جویی مجموع <strong>۱۲,۰۰۰ ساعت/سال</strong> و رشد نرخ همکاری مجدد به <strong>۷۸٪</strong>.',
  'skills_fa':['مشاوره','راه‌حل','تحویل','تجاری'],
  'exp':[
   {'t':'مشاور ارشد IT','b':[
    'تحویل <strong>۴۵+ پروژه مشاوره</strong> (ارزیابی، استراتژی IT، مهاجرت ابری) با میانگین بازگشت سرمایه <strong>۳.۱ برابر</strong> در سال اول (اندازه‌گیری‌شده با مشتری).',
    'اتوماسیون عملیات مشتریان (RPA/low-code، گزارش‌سازی)؛ صرفه‌جویی مجموع <strong>۱۲,۰۰۰ ساعت/سال</strong> در ۹ سازمان.',
    'محصولی‌سازی ارزیابی‌ها و مدل‌های ROI (ConsultKit)؛ رشد نرخ همکاری مجدد به <strong>۷۸٪</strong>.']},
   {'t':'مشاور IT','b':[
    'طراحی برنامه مهاجرت ابری برای ۱۲ مشتری SMB؛ کاهش میانگین ۲۹٪ هزینه زیرساخت بدون افت سرویس.',
    'برگزاری کارگاه‌های الزامات و مدیریت تغییر؛ تحویل مستندات و آموزش که نرخ پذیرش کاربران را ۸۸٪ کرد.']},
   {'t':'تحلیل‌گر سیستم‌ها','b':[
    'ارزیابی وضع موجود فناوری و نگارش business case برای ۲۰+ مشتری؛ پایه مهارت «مسئله‌فهمی قبل از راه‌حل».']},
   {'t':'پشتیبانی IT / مشاور جونیور','b':[
    'پشتیبانی فناوری کسب‌وکارهای کوچک؛ همان‌جا دیدم کسب‌وکارها چطور واقعاً از فناوری استفاده می‌کنند و چطور هدر می‌دهند.']}],
  'projbrief':[{'n':'ConsultKit','d':'جعبه‌ابزار مشاوره از ۴۵+ پروژه — ارزیابی‌ها، مدل‌های ROI، کارگاه‌ها'}],
  'edu':[{'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Saman started supporting SMBs in Tehran; there he saw how businesses really use technology (and waste it). At NorthCloud he learned cloud-migration assessments, and today he is a senior consultant. Saman&rsquo;s pattern: a good consultant understands the client&rsquo;s problem before the solution &mdash; and defines the ROI number together with the client.',
  'whys':['IT consulting is valued by &ldquo;client ROI + repeat business&rdquo; &mdash; the resume leads with exactly those (3.1x ROI, 78% repeat).',
    'ConsultKit shows a &ldquo;productized consulting process&rdquo; &mdash; the differentiator in interviews and proposals.',
    'The support &rarr; analysis &rarr; consulting path is the real entry pattern for this profession.'],
  'path':[
   {'phase':'Phase 0 &mdash; Technical base','dur':'0&ndash;6 months','items':['One technical domain (cloud/infra/systems) to working level.','Networking, cloud fundamentals (AWS Cloud Practitioner); ITIL basics.']},
   {'phase':'Phase 1 &mdash; Analysis &amp; business','dur':'3&ndash;6 months','items':['Current-state assessments; business case and ROI modeling.','Requirements workshops; process mapping.','Technical writing (proposals, executive summaries).']},
   {'phase':'Phase 2 &mdash; Consulting craft','dur':'3&ndash;6 months','items':['<span class="l">The Trusted Advisor</span> and <span class="l">The McKinsey Way</span> (deep reading).','Vendor selection; change management; build ConsultKit.','Delivery: scoping, estimation, handover discipline.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume with engagement counts, ROI numbers and repeat-business rate.','Interview practice: case walkthroughs (&ldquo;how would you assess X?&rdquo;).','Tailor per IT-consulting/digital-transformation/advisory posting.']}],
  'build':{'ConsultKit':['Assessment templates (current-state, cloud readiness, security posture) from real engagements.','ROI model spreadsheet + workshop facilitation guides.','Proposal structure library (exec summary patterns, scoping checklists).','Case study README: one engagement anonymized end-to-end (problem &rarr; assessment &rarr; ROI &rarr; delivery).']},
  'stars':[{'q':'How do you define ROI with a client?','a':'<b>STAR:</b> a client demanded a vague &ldquo;digital transformation&rdquo; with no success metric (S). I ran a 2-day workshop to define baseline costs and target numbers with them (A). We agreed on 3.1x average ROI framing; the engagement got funded and the follow-up sold itself (R).'},
   {'q':'A time your assessment surprised the client?','a':'An SMB wanted a big cloud migration; my assessment showed 60% of the value came from fixing their backup and licensing first &mdash; cheaper and faster. They saved money, hired me for the migration later. Honesty is the best business development.'}],
  'check':['Real engagement numbers (anonymized but real)','Proposal/writing samples (even internal)','Both technical and communication skills','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t present consulting as &ldquo;slide-making&rdquo; &mdash; it is problem-solving','Don&rsquo;t name clients without permission','Don&rsquo;t oversell ROI numbers &mdash; define them with the client, honestly','Don&rsquo;t skip handover docs &mdash; the next consultant is your reputation'],
  'books':['<span class="l">The Trusted Advisor</span> &mdash; Maister et al.','<span class="l">The McKinsey Way</span> &mdash; Ethan Rasiel',
    '<span class="l">Getting Naked</span> &mdash; Patrick Lencioni','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'جعبه‌ابزار مشاوره از ۴۵+ پروژه واقعی: تمپلیت‌های ارزیابی (وضع موجود، آمادگی ابری، امنیت)، مدل ROI، راهنمای کارگاه و ساختار پیشنهاد. مشاوره حرفه‌ای یعنی فرایند محصول‌گونه — نه هر بار از صفر.'],
  'qa':[ [('چرا ConsultKit و نه فقط تجربه؟','تجربه در سر آدم می‌ماند؛ ConsultKit آن را محصول می‌کند: ارزیابی‌های تکرارپذیر، ROI شفاف، تحویل منظم. همین نرخ همکاری مجدد را به ۷۸٪ رساند.'),
    ('با مشتری که «راه‌حل جادویی» می‌خواهد؟','اول مسئله را با پرسش‌های ارزیابی روشن کنم؛ معمولاً ۶۰٪ ارزش در چیز دیگری‌ست (backup، لایسنس، فرایند). صداقت در ارزیابی، بهترین بازاریابی مشاور است — تجربه واقعی من.')]]},
},
}
