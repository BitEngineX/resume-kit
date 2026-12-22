# -*- coding: utf-8 -*-
# Translations for data & AI track (5 roles).
TR = {

# ============================ DATA SCIENTIST ============================
'datascientist': {
 'teaser_en': 'Statistical modeling and ML for business decisions &mdash; the bridge between data and strategy.',
 'fit': ('مناسب کنجکاوها: کسانی که می‌خواهند بدانند «چرا»، نه فقط «چه چیزی». اگر آمار را دوست دارید ولی می‌خواهید تصمیم‌های واقعی کسب‌وکار را تغییر دهید (نه فقط مدل بسازید)، دانشمند داده مسیر شماست. ترکیب ریاضیات + تفکر تجاری + ارتباط.',
  'For the curious: people who want to know &ldquo;why&rdquo;, not just &ldquo;what&rdquo;. If you like statistics but want to change real business decisions (not just build models), data science is your path. Math + business sense + communication.'),
 'resume_fa': {
  'headline':'دانشمند داده | پایتون، استنتاج علّی، ML، آزمایش‌گری',
  'summary':'دانشمند داده با <strong>۵+ سال</strong> تجربه در تبدیل داده به تصمیم. ساخت مدل‌های churn با <strong>۸۲۰ هزار پوند/سال</strong> درآمد نگه‌داشته‌شده، اجرای <strong>۶۰+ تست A/B</strong> و ارائه مدل قیمت‌گذاری با افزایش <strong>۳.۱ واحد درصدی</strong> حاشیه سود.',
  'skills_fa':['ML و آمار','پشته داده','آزمایش‌گری','ارتباطات'],
  'exp':[
   {'t':'دانشمند داده','b':[
    'ساخت مدل پیش‌بینی churn + مدل uplift برای هدف‌گیری پیشنهادهای نگه‌داشت؛ اثر اندازه‌گیری‌شده <strong>۸۲۰ هزار پوند/سال</strong> (با holdout).',
    'رهبری فرهنگ آزمایش‌گری: طراحی و تحلیل <strong>۶۰+ تست A/B</strong>؛ جلوگیری از ۳ تصمیم انتشار که تخمیناً <strong>۲۴۰ هزار پوند</strong> زیان می‌زدند.',
    'تحویل مدل قیمت‌گذاری پویا با افزایش <strong>۳.۱ واحد درصدی</strong> حاشیه ناخالص در ۱,۲۰۰ SKU بدون افت محسوس تقاضا.']},
   {'t':'تحلیل‌گر داده &rarr; دانشمند داده','b':[
    'ساخت بخش‌بندی ارزش دوره عمر مشتری (Python/SQL) برای هدف‌گیری کمپین‌ها؛ افزایش ۲۲٪ ROI کمپین‌ها.',
    'اتوماسیون گزارش‌های هفتگی اجرایی در dbt/Looker؛ صرفه‌جویی <strong>۹ ساعت/هفته</strong> زمان تحلیلگران.']},
   {'t':'تحلیل‌گر داده جونیور','b':[
    'تحلیل الگوهای غیبت نوبت‌دهی در ۴۰ کلینیک؛ تغییر سیاست یادآوری حاصل، غیبت‌ها را <strong>۱۳٪</strong> کم کرد.']}],
  'projbrief':[{'n':'UpliftLab','d':'ابزار مدل‌سازی uplift علّی با ارزیابی صادقانه — <strong>۱.۱ هزار star</strong>'}],
  'edu':[{'d':'کارشناسی ارشد آمار','n':'Distinction'},
   {'d':'کارشناسی ریاضیات','n':''}],
 },
 'guide_en': {
  'story':'Arash started with Excel reports; his first analysis (13% fewer patient no-shows) showed data means improving real lives. Then at Zenith Telecom he moved into modeling, and at Kite Retail he learned decision-making through A/B tests &mdash; where he realized &ldquo;a good model is one that changes a decision&rdquo;. Arash&rsquo;s pattern: learn statistics deeply, but always pressure-test your impact with experiments.',
  'whys':['The data resume speaks &ldquo;decisions and impact&rdquo;, not &ldquo;models&rdquo;: &pound;820k retained &mdash; the language of business (HBR: marketing document).',
    'Experimentation skills (A/B, power analysis) plus ML is what separates professional data scientists from &ldquo;model builders&rdquo;.',
    'UpliftLab demonstrates causal thinking &mdash; the rarest data skill in the market (Newport&rsquo;s rare career capital).'],
  'path':[
   {'phase':'Phase 0 &mdash; Data foundations','dur':'0&ndash;3 months','items':['Advanced SQL + Python (pandas); analyze real public datasets.','Basic statistics: distributions, hypothesis tests, confidence intervals (<span class="l">Practical Statistics for Data Scientists</span>).']},
   {'phase':'Phase 1 &mdash; Practical ML','dur':'3&ndash;5 months','items':['scikit-learn: regression, classification, trees, validation; <span class="l">Hands-On ML</span> (Géron).','One full end-to-end model with complete pipeline.']},
   {'phase':'Phase 2 &mdash; Experimentation &amp; causality','dur':'3&ndash;5 months','items':['Experiment design, power analysis, A/B testing; run real randomized tests.','Causal inference (DiD, uplift); build UpliftLab.','Spark/dbt basics for scale.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;4 months','items':['Case studies: solve one business problem from data to recommendation.','X&ndash;Y&ndash;Z resume; practice statistical inference and ML interviews.','Tailor per Product DS / ML-heavy / Analytics-heavy posting.']}],
  'build':{'UpliftLab':['T-learner and Qini curves on synthetic data with known ground truth.','X-learner and propensity weighting; simulation tests.','Plotly report + worked marketing example notebook.','Docs + comparison benchmarks; publish.']},
  'stars':[{'q':'How did you prove the model&rsquo;s impact?','a':'<b>STAR:</b> marketing applied the churn model to all high-risk users and budget leaked (S). I designed a randomized holdout and proposed an uplift model (T/A). Retained revenue measured at &pound;820k/year with statistical confidence (R).'},
   {'q':'An A/B test that changed a decision?','a':'A test showed a &ldquo;successful&rdquo; feature raised short-term engagement but hurt retention (guardrail metrics). We stopped the ship &mdash; disciplined decisions are exactly what I tell in interviews.'}],
  'check':['Every number backed by an analysis source','At least one written case study (problem, data, method, result)','Genuinely strong Python/SQL (technical interviews exist)','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t present Kaggle boilerplate as achievements','Don&rsquo;t write p-values without effect sizes','Don&rsquo;t exaggerate &ldquo;AI&rdquo; &mdash; state accuracy with confidence intervals','Don&rsquo;t use/leak previous employers&rsquo; confidential data'],
  'books':['<span class="l">Practical Statistics for Data Scientists</span> &mdash; Bruce &amp; Bruce','<span class="l">Hands-On Machine Learning</span> &mdash; Aurélien Géron',
    '<span class="l">Trustworthy Online Controlled Experiments</span> &mdash; Kohavi et al.','<span class="l">The Effect</span> &mdash; Nick Huntington-Klein','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'ابزار مدل‌سازی uplift: متا‌لرنرهای T/X/R با ارزیابی off-policy دقیق (Qini، AUUC). برای تیم‌هایی که بودجه‌شان را روی مشتریانی هدر می‌دهند که بدون پیشنهاد هم تبدیل می‌شدند.'],
  'qa':[ [('چرا uplift و نه مدل churn؟','مدل churn می‌گوید چه کسی می‌رود؛ uplift می‌گوید چه کسی به‌خاطر پیشنهاد تو می‌ماند. هدف‌گیری اولی، بودجه را روی وفادارها و ناامیدها هدر می‌دهد.'),
    ('اثر مدل بر پول را چطور ثابت می‌کنی؟','holdout تصادفی: مدل یک گروه را هدف می‌گیرد، گروه کنترل روال عادی؛ تفاوت با بازه اطمینان، ادعای قابل‌دفاع است.')]]},

},
# ============================ DATA ENGINEER ============================
'dataengineer': {
 'teaser_en': 'Data pipelines, warehouses and reliable platforms &mdash; the backbone of every data-driven org.',
 'fit': ('مناسب کسانی که از ساختن زیرساخت قابل‌اتکا لذت می‌برند — ستون فقراتی که بقیه روی آن تحلیل می‌کنند. اگر از pipeline، دیتابیس و پاکیزگی داده خوشتان می‌آید و به‌جای هیاهوی ML از مهندسی تمیز لذت می‌برید، مهندسی داده مسیر پرتقاضای شماست.',
  'For people who enjoy building reliable infrastructure &mdash; the backbone others analyze on. If pipelines, databases and data cleanliness excite you and you prefer clean engineering over ML hype, data engineering is your in-demand path.'),
 'resume_fa': {
  'headline':'مهندس داده | پایتون، Spark، Airflow، dbt، انبارهای ابری',
  'summary':'مهندس داده با <strong>۶+ سال</strong> تجربه در ساخت پلتفرم‌های داده قابل‌اتکا. کاهش <strong>۸۱٪</strong> خرابی pipeline، صرفه‌جویی <strong>۶۱ هزار پوند/سال</strong> در هزینه انبار و تحویل دریاچه داده با <strong>۲.۳ ترابایت/روز</strong> برای ۴۰+ تحلیلگر.',
  'skills_fa':['pipelineها','انبار داده','مهندسی','قابلیت اطمینان'],
  'exp':[
   {'t':'مهندس ارشد داده','b':[
    'بازسازی لایه هماهنگ‌سازی (Airflow + dbt + تست داده)؛ کاهش <strong>۸۱٪</strong> نرخ خرابی pipeline و تقریباً صفر شدن حوادث داشبوردهای کهنه.',
    'طراحی مدل هزینه انبار و برنامه بهینه‌سازی (clustering، استراتژی materialization)؛ صرفه‌جویی <strong>۶۱ هزار پوند/سال</strong>.',
    'تحویل پلتفرم دریافت دریاچه داده با پردازش <strong>۲.۳ ترابایت/روز</strong> برای ۴۰+ تحلیلگر با SLA ۹۹.۹٪ به‌موقع.']},
   {'t':'مهندس داده','b':[
    'مهاجرت ۱۴۰ جاب EGL قدیمی (SSIS) به Spark/dbt ابری؛ کاهش زمان بچ شبانه از <strong>۷ ساعت به ۹۵ دقیقه</strong>.',
    'پیاده‌سازی قراردادهای داده بین تولیدکنندگان و مصرف‌کنندگان؛ کاهش <strong>۷۲٪</strong> حوادث اسکیمایی.']},
   {'t':'مهندس تحلیلی','b':[
    'ساخت اولین پروژه dbt (۳۰۰+ مدل) برای تحلیل سلف‌سرو؛ کاهش ~۴۵٪ درخواست‌های SQL موردی به تیم داده.']}],
  'projbrief':[{'n':'DataGate','d':'گیت‌های کیفیت داده به‌صورت کد — گرفتن <strong>۹۰٪ شکست‌های اسکیما</strong> پیش از انبار'}],
  'edu':[{'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Maryam started by building automated reports and built the first dbt project at Kite Retail; there she learned &ldquo;reliable data makes everything easier&rdquo;. At Zenith she migrated 140 legacy ETL jobs (7 hours to 95 minutes), and today she builds terabyte-scale platforms. Maryam&rsquo;s pattern: take data reliability seriously &mdash; every broken dashboard is a bad decision.',
  'whys':['Data engineering is written in &ldquo;reliability + cost&rdquo;: 81% fewer pipeline failures, &pound;61k saved &mdash; exactly data leaders&rsquo; pain points.',
    'DataGate operationalizes &ldquo;data contracts&rdquo; &mdash; one of modern data engineering&rsquo;s hottest concepts.',
    'The analyst-to-engineer path is a realistic entry pattern.'],
  'path':[
   {'phase':'Phase 0 &mdash; SQL &amp; Python','dur':'0&ndash;3 months','items':['Deep SQL (window functions, CTEs, optimization); Python for data (pandas).','Data warehouse concepts: star schema, dimensional modeling.']},
   {'phase':'Phase 1 &mdash; Modern ELT','dur':'3&ndash;5 months','items':['dbt (modeling, tests, docs); Airflow (DAG authoring).','Build one real pipeline: source &rarr; staging &rarr; models &rarr; dashboard.']},
   {'phase':'Phase 2 &mdash; Scale &amp; cloud','dur':'3&ndash;5 months','items':['Spark basics; Snowflake/BigQuery (free tier or trial).','Build DataGate; experience data contracts.','Terraform basics, Docker, CI for data.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume with SLA/volume/cost; real pipeline portfolio.','Interview practice: design a pipeline for a scenario (data-modeling whiteboard).','Databricks/SnowPro certifications.']}],
  'build':{'DataGate':['YAML check schema + runner (schema/freshness/volume).','Airflow operator + Slack notifications with deep links.','CI plugin for producer repos (contract tests).','Demo pipeline with intentionally broken data + README screenshots.']},
  'stars':[{'q':'What was hard about migrating 140 ETL jobs?','a':'<b>STAR:</b> the 7-hour nightly batch threatened morning SLAs and SSIS had become unmaintainable (S). I designed a phased migration to Spark/dbt with parallel old/new runs (A). Runtime hit 95 minutes with zero migration outages (R).'},
   {'q':'What do data contracts solve?','a':'Silent upstream schema changes breaking dashboards. Contracts make changes loud at pull-request time &mdash; 72% fewer schema incidents in my experience.'}],
  'check':['One real end-to-end pipeline (linkable)','Data modeling (star schema) explainable','SLA/volume/cost numbers in resume','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t list data tools without a real pipeline (the classic mistake)','Don&rsquo;t exaggerate data volumes &mdash; design interviews probe depth','Don&rsquo;t use past employers&rsquo; confidential data in portfolio','Don&rsquo;t write &ldquo;quality later&rdquo; &mdash; test your projects now'],
  'books':['<span class="l">Fundamentals of Data Engineering</span> &mdash; Reis &amp; Housley','<span class="l">Designing Data-Intensive Applications</span> &mdash; Kleppmann',
    '<span class="l">The Data Warehouse Toolkit</span> &mdash; Kimball','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'لایه اعتبارسنجی داده برای pipelineهای ELT: چک‌های اعلانی YAML (اسکیما، تازگی، حجم، توزیع)، هشدار Slack و پلاگین CI که تغییرات شکننده را پیش از merge متوقف می‌کند. قرارداد داده به‌صورت کد.'],
  'qa':[ [('چرا به‌جای ابزار SaaS کیفیت داده؟','ابزارهای SaaS نظارت می‌کنند؛ این در منبع با CI جلوگیری می‌کند. پیشگیری بهتر از کشف است. scope صادقانه: کمتر از Great Expectations در وسعت — و این برای تیم‌های کوچک یک مزیت است.'),
    ('بیشترین عامل خرابی داده؟','تغییرات بی‌صدای اسکیما از بالادست — ستون تغییرنام‌یافته یا nullability جدید. قراردادها این‌ها را در pull request پرسروصدا می‌کنند.')]]},

},
# ============================ ML ENGINEER ============================
'mlengineer': {
 'teaser_en': 'Models that reach production: MLOps, model serving and intelligent systems.',
 'fit': ('مناسب کسانی که هم عاشق یادگیری ماشین‌اند هم مهندسی؛ کسانی که نمی‌خواهند فقط نوت‌بوک بسازند، بلکه مدل‌هایی که میلیون‌ها درخواست سرویس می‌دهند. اگر ML را دوست دارید ولی engineering discipline هم دارید، این پردرآمدترین مسیر داده است.',
  'For people who love machine learning AND engineering &mdash; not notebook builders but shippers of models serving millions of requests. If you love ML but have engineering discipline, this is the highest-paid data path.'),
 'resume_fa': {
  'headline':'مهندس یادگیری ماشین | PyTorch، LLM، سرویس‌دهی مدل، پایتون',
  'summary':'مهندس ML با <strong>۵+ سال</strong> تجربه در رساندن مدل‌ها به تولید. ساخت موتور پیشنهادگر با افزایش <strong>۱۹٪</strong> تعامل، استقرار قابلیت‌های LLM با <strong>۸ میلیون درخواست/روز</strong> و کاهش <strong>۴۳٪</strong> هزینه استنتاج.',
  'skills_fa':['ML/یادگیری عمیق','MLOps','سرویس‌دهی','مهندسی'],
  'exp':[
   {'t':'مهندس یادگیری ماشین','b':[
    'ساخت آنسامبل تشخیص تقلب (GNN + گرادیان بوستینگ) با کاهش <strong>۳۱٪</strong> زیان تقلب در نرخ مثبت کاذب ثابت.',
    'تحویل پردازش اسناد مبتنی بر LLM (استخراج + طبقه‌بندی) با <strong>۸ میلیون درخواست/روز</strong> و تأخیر p95 <strong>۷۸۰ میلی‌ثانیه</strong>.',
    'کاهش <strong>۴۳٪</strong> هزینه استنتاج (ماهانه <strong>۳.۷ هزار پوند</strong>) با distillation، خروجی ONNX و batching پویا.']},
   {'t':'مهندس ML','b':[
    'تولیدی‌سازی موتور پیشنهادگر (embedding + مدل دوبرجه)؛ افزایش <strong>۱۹٪</strong> تعامل کاربران در تست A/B شش‌هفته‌ای.',
    'ساخت feature store و pipeline آموزش (Airflow + MLflow)؛ کاهش چرخه آزمایش‌به‌تولید از ۳ هفته به <strong>۴ روز</strong>.']},
   {'t':'دانشمند داده (تمرکز ML)','b':[
    'ساخت مدل‌های پیش‌بینی تقاضا (LightGBM) برای ۴۰۰ SKU؛ بهبود ۱۸٪ MAPE نسبت به سیستم قبلی.']}],
  'projbrief':[{'n':'LLMGuard','d':'لایه ایمنی و کیفیت برای قابلیت‌های LLM — مسدودسازی <strong>۹۶٪</strong> خروجی‌های بد در ارزیابی دمو'}],
  'edu':[{'d':'کارشناسی ارشد هوش مصنوعی','n':'Distinction'},
   {'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Kian researched retrieval-augmented generation in Edinburgh; the turning point came when his first model failed in production &mdash; drift, cost, latency. That failure made him an ML *engineer*, not just a researcher. Today he serves multi-million-request models. Kian&rsquo;s pattern: a good model is not enough &mdash; the model *system* is what matters.',
  'whys':['ML engineering is defined by &ldquo;production&rdquo;, not notebooks: inference cost, latency, shadow deployment &mdash; the real differentiator.',
    'LLM numbers (8M requests/day) + 43% cost reduction cover two of 2026&rsquo;s hottest market concerns.',
    'LLMGuard solves the &ldquo;LLM output trust&rdquo; problem &mdash; extremely rare career capital.'],
  'path':[
   {'phase':'Phase 0 &mdash; Math &amp; code','dur':'0&ndash;3 months','items':['Professional Python; applied statistics and linear algebra (3Blue1Brown + ISLR).','SQL; ML basics with scikit-learn.']},
   {'phase':'Phase 1 &mdash; Deep ML','dur':'3&ndash;6 months','items':['PyTorch; neural networks from scratch (fast.ai + CS231n).','One end-to-end vision or NLP project; practice fine-tuning.']},
   {'phase':'Phase 2 &mdash; ML engineering','dur':'3&ndash;5 months','items':['Model serving (FastAPI, ONNX), MLflow, feature-store concepts.','MLOps: model testing, drift, shadow deployment.','Build LLMGuard.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;4 months','items':['Production-focused portfolio (latency/cost/evals per project).','Interview practice: ML system design (recommendation, fraud, search).','Tailor per LLM-heavy / CV / RecSys posting.']}],
  'build':{'LLMGuard':['Guardrail pipeline (PII, jailbreak heuristics, schema validation).','Eval harness with golden dataset + CI reporting.','Prompt registry with versioning and A/B routing.','Cost-budget middleware + demo app (docs Q&A) with README case study.']},
  'stars':[{'q':'How do you trust LLM outputs?','a':'<b>STAR:</b> a document-extraction LLM shipped black-box and 4% bad outputs surfaced (S). I built an eval harness with 200 golden cases and calibrated LLM-as-judge (A). Bad outputs fell to 0.4% and prompt regression became mandatory (R).'},
   {'q':'When do you NOT use an LLM?','a':'When a rules engine or small classifier does the job: cheaper, deterministic, auditable. I once killed a proposed LLM feature with a cost/latency analysis and shipped a 30-line rules fix &mdash; technical honesty wins interviews.'}],
  'check':['Every ML system has evaluation and production numbers','You can explain cost and latency trade-offs','Projects are deployable (not just notebooks)','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t present Kaggle notebooks as &ldquo;production projects&rdquo;','Don&rsquo;t claim &ldquo;general AI&rdquo; &mdash; speak in specifics','GPU cost is real; show optimization in resume and interviews','Don&rsquo;t headline projects without evals'],
  'books':['<span class="l">Designing Machine Learning Systems</span> &mdash; Chip Huyen','<span class="l">Hands-On Machine Learning</span> &mdash; Géron',
    '<span class="l">Deep Learning</span> &mdash; Goodfellow et al.','<span class="l">Designing Data-Intensive Applications</span> &mdash; Kleppmann']},
 'pfa': {'abstracts':[
   'میان‌افزار برنامه‌های LLM: گاردریل‌های ورودی/خروجی، بررسی توهم با ارزیابی مبتنی بر مرجع، نسخه‌بندی پرامپت و بودجه هزینه per-tenant. ارسال قابلیت LLM بدون ارزیابی یعنی تحویل جعبه سیاه به مشتری.'],
  'qa':[ [('ارزیابی LLM بدون حقیقت مرجع؟','لایه‌ای: exact-match برای استخراج ساخت‌یافته، LLM-as-judge با rubric کالیبره برای متن باز، و بازبینی انسانی نمونه‌ای. هرگز یک متریک تنها.'),
    ('چه زمانی LLM استفاده نمی‌کنی؟','وقتی rules engine یا کلاسیفایر کوچک کافی است: ارزان‌تر، قطعی، قابل ممیزی. یک فیچر LLM را با تحلیل هزینه/latency کشتم و راه‌حل ۳۰ خطی ship کردم.')]]},

},
# ============================ DATA ANALYST ============================
'dataanalyst': {
 'teaser_en': 'The best entry to the data world: SQL, dashboards and decision-making with analysis.',
 'fit': ('بهترین نقطه ورود به دنیای داده — بدون نیاز به مدرک تحصیلات تکمیلی. اگر از پیدا کردن الگوها در اعداد و تعریف کردن داستان برای تصمیم‌گیرندگان لذت می‌برید، تحلیل‌گری داده مسیر شماست. مهارت‌هایش به داده‌های بزرگ‌تر هم قابل انتقال است.',
  'The best entry point to data &mdash; no advanced degree required. If you enjoy finding patterns in numbers and telling stories to decision-makers, data analysis is your path. Its skills transfer upward to bigger data roles.'),
 'resume_fa': {
  'headline':'تحلیل‌گر داده | SQL، پایتون، مصورسازی، بینش کسب‌وکار',
  'summary':'تحلیل‌گر داده با <strong>۴+ سال</strong> تجربه در همکاری با محصول و مارکتینگ. اتوماسیون گزارش‌ها با صرفه‌جویی <strong>۱۱ ساعت/هفته</strong>، کشف نشتی قیف به ارزش <strong>۳۱۰ هزار پوند/سال</strong> و ساخت داشبوردهای استفاده‌شده توسط <strong>۶۰+ ذینفع</strong>.',
  'skills_fa':['تحلیل','مصورسازی','کسب‌وکار','گردش کار'],
  'exp':[
   {'t':'تحلیل‌گر داده (محصول)','b':[
    'تشخیص نشتی پنهان قیف چک‌اوت (افت فرم دومرحله‌ای) به ارزش تخمینی <strong>۳۱۰ هزار پوند/سال</strong>؛ اصلاح ظرف ۳ هفته منتشر شد.',
    'اتوماسیون ۶ گزارش دوره‌ای (SQL + Looker)؛ صرفه‌جویی <strong>۱۱ ساعت/هفته</strong> زمان تحلیلگران.',
    'ساخت درخت معیار محصول و داشبورد اجرایی استفاده‌شده روزانه توسط <strong>۶۰+ ذینفع</strong>؛ منبع واحد حقیقت جلسات هفتگی.']},
   {'t':'تحلیل‌گر داده (مارکتینگ)','b':[
    'ساخت گزارش انتساب در ۵ کانال؛ بازتخصیص بودجه بر اساس بینش‌های incrementality؛ بهبود ۱۷٪ ROAS ترکیبی.',
    'ارائه نتایج ۳۰+ تست A/B؛ نگارش تمپلیت گزارش آزمایش تیم که هنوز استفاده می‌شود.']},
   {'t':'تحلیلگر جونیور','b':[
    'مالکیت گزارش‌های هفتگی فروش برای ۳ منطقه؛ ساخت اولین داشبورد سلف‌سرو که ۲۰+ درخواست موردی/ماه را حذف کرد.']}],
  'projbrief':[{'n':'StoryDash','d':'چارچوب داشبوردهای روایی — چارت‌هایی با بینش «خب که چه؟» درون‌ساخت'}],
  'edu':[{'d':'کارشناسی آمار','n':'First Class'}],
 },
 'guide_en': {
  'story':'Elham started with weekly sales reports and in her first year learned &ldquo;managers want answers to questions, not more dashboards&rdquo;. Her first funnel analysis found a hidden leak worth &pound;310k &mdash; the point that turned her from &ldquo;report maker&rdquo; to &ldquo;decision partner&rdquo;. Elham&rsquo;s pattern: always write the &ldquo;so what&rdquo;; data without a decision is just a table.',
  'whys':['Data analyst is the &ldquo;entry gate&rdquo;; the resume emphasizes business impact over tools &mdash; HBR&rsquo;s marketing-document rule.',
    'StoryDash showcases communication skills (the rarest analyst skill).',
    'Junior-to-product-analyst path is an emulable entry pattern without long experience.'],
  'path':[
   {'phase':'Phase 0 &mdash; SQL &amp; Excel','dur':'0&ndash;2 months','items':['Advanced SQL (window functions) &mdash; this path&rsquo;s most vital skill.','Power-user Excel/Sheets; descriptive statistics.','Google Data Analytics certificate for structure.']},
   {'phase':'Phase 1 &mdash; Analysis &amp; viz','dur':'2&ndash;4 months','items':['Tableau/Power BI/Looker; build 3 realistic dashboards.','Funnel, cohort, retention analysis; pandas basics.','Write 3 case studies (question, data, insight, recommendation).']},
   {'phase':'Phase 2 &mdash; Business impact','dur':'2&ndash;4 months','items':['A/B test readouts; metric design (metric tree).','Build StoryDash; practice executive reporting.','dbt basics and report automation.']},
   {'phase':'Phase 3 &mdash; Market','dur':'1&ndash;3 months','items':['X&ndash;Y&ndash;Z resume with money/hours/percent saved.','Interview practice: live case analysis (SQL + inference).','Tailor per Product/Marketing/Finance analytics posting.']}],
  'build':{'StoryDash':['Streamlit + Plotly template with anomaly-detection rules.','Annotation system (per-chart insight notes + auto trend summaries).','Executive PDF export; scheduled refresh.','Case-study README: one real analysis rewritten as a narrative dashboard.']},
  'stars':[{'q':'How did you find the checkout funnel leak?','a':'<b>STAR:</b> conversion had been flat-low for months and &ldquo;natural&rdquo; (S). I broke the funnel into micro-steps and split mobile/desktop (A). A hidden 2-step mobile form dropped 18% of users; the fix was worth &pound;310k/year (R).'},
   {'q':'A stakeholder demanding an instant dashboard?','a':'Check the metric tree first: 70% of &ldquo;new dashboard&rdquo; requests are new tiles on the single source of truth. That keeps delivery speed and ends dashboard wars.'}],
  'check':['Three written case studies (question &rarr; insight &rarr; recommendation)','Genuinely strong SQL (LeetCode SQL practice)','Dashboards presentable (screenshots/links)','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t list tools without insight &mdash; tool-collectors don&rsquo;t get hired','Don&rsquo;t write &ldquo;reporting responsible&rdquo;; write &ldquo;data-driven decision maker&rdquo;','Don&rsquo;t show raw tables in case studies; show the thinking','Don&rsquo;t exaggerate statistics &mdash; inference interviews exist'],
  'books':['<span class="l">Storytelling with Data</span> &mdash; Cole Nussbaumer Knaflic','<span class="l">Practical Statistics for Data Scientists</span>',
    '<span class="l">The Big Book of Dashboards</span> &mdash; Wexler et al.','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'چارچوب داشبوردهای روایی: اکثر داشبوردها عدد نشان می‌دهند؛ StoryDash روایت اضافه می‌کند — فراخوانی ناهنجاری، توضیح روند و خلاصه اجرایی آماده صدور. ذینفعان داستان را به یاد می‌سپارند، نه چارت را.'],
  'qa':[ [('آنوتیشن دستی نیست؟','نیمه‌خودکار: قوانین پیش‌نویس می‌سازند، تحلیلگر ویرایش می‌کند. عادت نوشتن «خب که چه» را تقویت می‌کند — دقیقاً تمرینی که تحلیلگران جونیور نیاز دارند.'),
    ('ذینفعی که هر هفته داشبورد جدید می‌خواهد؟','انضباط درخت معیار: اول درخواست را به درخت موجود مپ کن؛ ۷۰٪ درخواست‌ها کارت جدید در منبع واحد حقیقت می‌شوند.')]]},

},
# ============================ MLOPS ============================
'mlops': {
 'teaser_en': 'The bridge between ML and infrastructure: automating the model lifecycle from training to monitoring.',
 'fit': ('مناسب کسانی که در مرز ML و زیرساخت راحت‌اند؛ نه مدل می‌سازند نه فقط زیرساخت، بلکه پل بین این دو. اگر از خودکارسازی، پایش و پلتفرم‌سازی لذت می‌برید، MLOps نقش نوظهور و کم‌رقیب با درآمد بالاست.',
  'For people comfortable on the ML/infrastructure boundary &mdash; neither model builders nor pure ops, but the bridge between. If automation, monitoring and platforms excite you, MLOps is an emerging, low-competition, high-pay role.'),
 'resume_fa': {
  'headline':'مهندس MLOps | Kubeflow، MLflow، CI/CD برای ML، ابر',
  'summary':'مهندس MLOps با <strong>۵+ سال</strong> تجربه در صنعتی‌سازی ML. کاهش <strong>۸۵٪</strong> زمان استقرار مدل (۲ هفته &rarr; ۲ روز)، اتوماسیون بازآموزی برای <strong>۳۰+ مدل</strong> و ساخت تشخیص drift که از <strong>۴۰۰ هزار پوند</strong> تخریب خاموش جلوگیری کرد.',
  'skills_fa':['پلتفرم‌های ML','اتوماسیون','پایش','ابر و کد'],
  'exp':[
   {'t':'مهندس MLOps','b':[
    'ساخت پلتفرم استقرار ML (Kubeflow + MLflow)؛ کاهش زمان انتشار مدل از <strong>۲ هفته به ۲ روز</strong> برای ۱۲ تیم داده.',
    'اتوماسیون pipelineهای بازآموزی و ارزیابی برای <strong>۳۰+ مدل تولیدی</strong>؛ حذف تلاش دستی (~۲۵ ساعت/هفته در همه تیم‌ها).',
    'طراحی پایش drift و کیفیت که سه تخریب خاموش را در سال اول شکار کرد — تخمین <strong>۴۰۰ هزار پوند</strong> جلوگیری از زیان.']},
   {'t':'مهندس داده (مسیر پلتفرم ML)','b':[
    'ساخت pipelineهای feature store (Feast + Spark) با درستی point-in-time؛ صفر شدن حوادث training-serving skew پس از مهاجرت.',
    'استانداردسازی ردیابی آزمایش (MLflow) در ۵ تیم؛ کاهش ~۴۰٪ آزمایش‌های تکراری.']},
   {'t':'مهندس ابری','b':[
    'مدیریت زیرساخت AWS با کد (Terraform) برای ۲۰+ محیط؛ کاهش زمان آماده‌سازی از روزها به <strong>کمتر از ۱ ساعت</strong>.']}],
  'projbrief':[{'n':'DriftLens','d':'پایش drift و کیفیت مدل‌های تولیدی با هشدارهای توضیح‌پذیر — تنظیم‌شده روی <strong>کمتر از ۲٪ هشدار کاذب</strong>'}],
  'edu':[{'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Rade started with Terraform and AWS at NorthCloud; then at Vantage he saw training-serving skew with his own eyes &mdash; models silently degrading in production. That problem became his specialty: MLOps. Today he runs a platform auto-retraining 30+ models. Rade&rsquo;s pattern: infrastructure builders are rare &mdash; if you love ML but also engineering, this path is gold.',
  'whys':['MLOps is the low-competition bridge between ML and DevOps; the resume speaks &ldquo;release time + automation + prevention of silent degradation&rdquo;.',
    'DriftLens solves &ldquo;silent model failure&rdquo; &mdash; exactly what ML teams suffer from.',
    'Cloud &rarr; Data &rarr; MLOps is the realistic entry pattern for this emerging role.'],
  'path':[
   {'phase':'Phase 0 &mdash; Engineering base','dur':'0&ndash;3 months','items':['Linux, networking, Docker, Terraform; one cloud (AWS) to core level.','Python and SQL; Git/GitHub Actions.']},
   {'phase':'Phase 1 &mdash; ML &amp; data','dur':'3&ndash;5 months','items':['The ML cycle (training/eval/serve) with scikit-learn and FastAPI; MLflow.','Airflow; feature-store concepts and point-in-time correctness.']},
   {'phase':'Phase 2 &mdash; Platform &amp; monitoring','dur':'3&ndash;5 months','items':['Kubeflow/Argo; Kubernetes for ML (CKA).','Build DriftLens; practice real model monitoring.','Canary/shadow serving and model A/B.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume with &ldquo;cycle time, model count, losses prevented&rdquo;.','Interview practice: design an ML platform for a scenario.','ML Specialty / CKA certifications.']}],
  'build':{'DriftLens':['Metric engine (PSI, KS, prediction stability) over sliding windows.','Ground-truth join + quality metrics with delayed labels.','Grafana dashboards + alert rules with false-alarm budget.','Demo: inject synthetic drift into a live model and watch it get caught (recorded GIF in README).']},
  'stars':[{'q':'Why build drift monitoring yourself?','a':'<b>STAR:</b> a fraud model silently lost 12% accuracy after 4 months (S). No tool gave explainable alerts (T). I built DriftLens with a false-alarm budget and explainable alerts (A). Three silent degradations caught in year one; est. &pound;400k losses avoided (R).'},
   {'q':'Training-serving skew &mdash; what and how fixed?','a':'When training and serving compute features differently, models degrade in production. A feature store with point-in-time joins zeroed the gap &mdash; I walk the pipeline in detail in interviews.'}],
  'check':['One real ML pipeline (train &rarr; serve &rarr; monitor)','Explain drift and skew concepts','Personal k8s/cloud lab','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t reduce MLOps to &ldquo;dockerizing models&rdquo; &mdash; monitoring and retraining count','Don&rsquo;t list tools without a real cycle','Don&rsquo;t claim &ldquo;full automation&rdquo; &mdash; alerts and humans are part of the system','Don&rsquo;t call projects without monitoring complete'],
  'books':['<span class="l">Designing Machine Learning Systems</span> &mdash; Chip Huyen','<span class="l">Machine Learning Engineering</span> &mdash; Andriy Burkov',
    '<span class="l">Site Reliability Engineering</span> (Google)','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'پایش drift برای مدل‌های تولیدی: توزیع ویژگی‌ها، پایداری پیش‌بینی و کیفیت ground-truth با برچسب تأخیری؛ هشدارهای توضیح‌پذیر نه p-value خام. اکثر شکست‌های ML در تولید بی‌صدا هستند؛ مانیتورینگ سیستم ایمنی محصول است.'],
  'qa':[ [('تنظیم هشدارهای کاذب؟','بودجه هشدار (مثلاً کمتر از ۲ در هفته per model)، آستانه per feature class و دو پنجره متوالی قبل از اطلاع‌رسانی؛ بازکالیبراسیون ماهانه بازخورد حوادث.'),
    ('concept drift با برچسب تأخیری؟','سیگنال‌های زودهنگام پایداری پیش‌بینی + اتصال ground-truth به‌محض ورود + champion/challenger shadow برای اندازه‌گیری مستمر کیفیت واقعی.')]]},
},
}
