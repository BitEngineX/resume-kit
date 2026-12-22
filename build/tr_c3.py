# -*- coding: utf-8 -*-
# Translations for networks & infrastructure track (5 roles).
TR = {

# ============================ NETWORK ============================
'network': {
 'teaser_en': 'Designing, running and troubleshooting enterprise networks &mdash; with globally recognized certs.',
 'fit': ('مناسب کسانی که از فهمیدن «چطور بسته‌ها حرکت می‌کنند» لذت می‌برند و ذهن عیب‌یاب روشمند دارند. اگر شبکه، امنیت و اتوماسیون برایتان جذاب است و گواهی‌نامه‌های معتبر را دوست دارید، مهندسی شبکه مسیر پایدار و کم‌رقیب شماست.',
  'For people who enjoy understanding &ldquo;how packets move&rdquo; with methodical troubleshooting minds. If networking, security and automation attract you and you like recognized certifications, network engineering is a stable, less-crowded path.'),
 'resume_fa': {
  'headline':'مهندس شبکه | CCNP، BGP، SD-WAN، اتوماسیون شبکه',
  'summary':'مهندس شبکه با <strong>۷+ سال</strong> تجربه در شبکه‌های سازمانی و سرویس‌دهنده. کاهش <strong>۵۷٪</strong> MTTR حوادث، تحویل SD-WAN در ۴۰ سایت با <strong>صفر downtime کسب‌وکار</strong> و اتوماسیون ۶۸٪ وظایف تغییر با Python/Ansible.',
  'skills_fa':['شبکه','امنیت و لبه','اتوماسیون','عملیات'],
  'exp':[
   {'t':'مهندس ارشد شبکه','b':[
    'طراحی و استقرار SD-WAN در <strong>۴۰ سایت</strong> بدون downtime کسب‌وکار؛ کاهش ۲۳٪ هزینه WAN و بهبود میانگین ۳۱٪ تأخیر اپلیکیشن‌ها.',
    'اتوماسیون ۶۸٪ وظایف تغییر دوره‌ای (Ansible + Python)؛ کاهش <strong>۴۴٪</strong> حوادث مرتبط با تغییر.',
    'رهبری بازطراحی peering با BGP با دو upstream؛ کاهش packet loss مسیرهای بین‌المللی از ۱.۸٪ به <strong>۰.۲٪</strong>.']},
   {'t':'مهندس شبکه','b':[
    'بازمعماری شبکه فروشگاه‌ها (بخش‌بندی + NAC با 802.1X) برای ۱۱۰ فروشگاه؛ عبور از ممیزی PCI با <strong>صفر یافته شبکه</strong>.',
    'ساخت مانیتورینگ شبکه (SNMP + telemetry جریانی + Grafana)؛ کاهش زمان تشخیص از ۴۲ به <strong>۹ دقیقه</strong>.']},
   {'t':'مهندس جونیور شبکه','b':[
    'پشتیبانی LAN/WAN با ۳۰۰+ دستگاه؛ حل <strong>۱,۲۰۰+ تیکت</strong> با امتیاز رضایت ۹۶٪.']}],
  'projbrief':[{'n':'NetLab-as-Code','d':'آزمایشگاه شبکه تکرارپذیر با یک دستور (۱۲ توپولوژی) — اطمینان از آزمایشگاه به تولید'}],
  'edu':[{'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Sohrab started in Tehran with network tickets (1,200 of them!); there he learned real troubleshooting. Then he realized a network engineer without automation skills will be replaced &mdash; so he spiced his work with Python and Ansible. Today he leads 40-site SD-WAN. Sohrab&rsquo;s pattern: get certified, but never forget &ldquo;automation + lab&rdquo;.',
  'whys':['Networking is valued by &ldquo;certification credibility + real troubleshooting&rdquo;; the resume highlights both.',
    'Network automation (Python/Ansible) is the modern engineer&rsquo;s differentiator &mdash; rare career capital (Newport).',
    'NetLab-as-Code is both a learning asset and an interview-ready &ldquo;personal lab&rdquo; showcase.'],
  'path':[
   {'phase':'Phase 0 &mdash; Networking basics','dur':'0&ndash;3 months','items':['CCNA material and exam &mdash; TCP/IP, switching, routing basics.','Packet Tracer/GNS3: build every concept in the lab.']},
   {'phase':'Phase 1 &mdash; Routing &amp; security','dur':'3&ndash;6 months','items':['OSPF/BGP, advanced VLAN/STP, QoS; CCNP Enterprise track.','Firewalls and VPN (Palo Alto/Fortinet); deep Wireshark.']},
   {'phase':'Phase 2 &mdash; Automation &amp; SDN','dur':'3&ndash;5 months','items':['Network Python (Netmiko/NAPALM), Ansible; Git for configs.','SD-WAN, VXLAN/EVPN concepts; build NetLab-as-Code.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume with MTTR/availability/cost; certifications up top.','Interview practice: live troubleshooting (packet loss, BGP scenarios).','Tailor per Enterprise/SP/Security posting.']}],
  'build':{'NetLab-as-Code':['Install containerlab; recreate a 4-router BGP topology from a diagram.','Ansible roles for base config, BGP, ACLs; template everything.','Validation tests (batfish or CLI assertions) + failure scenarios.','12 topology presets + tutorial README with &ldquo;break it, fix it&rdquo; exercises.']},
  'stars':[{'q':'Worst network outage you solved?','a':'<b>STAR:</b> intermittent outages across 40 sites at peak with no clear pattern (S). With Wireshark and streaming telemetry I found a BGP routing-loop from an upstream change (A). The config was fixed with route-filter policy; packet loss fell 1.8%&rarr;0.2% (R).'},
   {'q':'Why network automation?','a':'Across 110 stores, config drift between sites caused incidents. Automation + CI drift detection made changes repeatable instead of suspicious; change-related incidents fell 44%.'}],
  'check':['Active personal network lab (NetLab/GNS3)','Up-to-date certifications','Availability/MTTR numbers in resume','Automation skills (even basic)','PDF checked'],
  'dont':['Don&rsquo;t list protocols without troubleshooting experience','Don&rsquo;t confuse &ldquo;knowledge&rdquo; with a certificate &mdash; interviews are scenario-based','Don&rsquo;t downplay change risk &mdash; managers&rsquo; main concern','Don&rsquo;t copy vendor datasheets; write your own role'],
  'books':['<span class="l">Network Warrior</span> &mdash; Gary Donahue','<span class="l">Computer Networks</span> &mdash; Tanenbaum',
    '<span class="l">Network Programmability and Automation</span> &mdash; O&rsquo;Reilly','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'آزمایشگاه شبکه تکرارپذیر: توپولوژی‌های BGP/EVPN/SD-WAN با یک دستور بالا می‌آیند (containerlab + Ansible). کانفیگ‌ها تمپلیت‌های Ansible‌اند — همان الگوهای اتوماسیون تولیدی.'],
  'qa':[ [('چرا sandbox فروشنده‌ها نه؟','sandbox برای امتحان خوب است؛ مهارت واقعی از طراحی، خراب کردن و اتوماسیون توپولوژی خودت می‌آید. و artifactهای Ansible مستقیم به تولید منتقل می‌شوند.'),
    ('رایج‌ترین مشکل شبکه که اتوماسیون حذفش می‌کند؟','drift کانفیگ VLAN/interface بین سایت‌ها — قاتل خاموش. تشخیص drift در CI حالا پیش از کاربران هشدار می‌دهد.')]]},

},
# ============================ SYSADMIN ============================
'sysadmin': {
 'teaser_en': 'The backbone of IT operations: servers, virtualization, backup and automation.',
 'fit': ('مناسب کسانی که از «نگه داشتن چیزها در حال اجرا» رضایت می‌گیرند و ذهن عملیاتی دارند. اگر از لینوکس/ویندوز، مجازی‌سازی و اتوماسیون لذت می‌برید و به مستندسازی اهمیت می‌دهید، مدیریت سیستم دروازه ورود پایدار به IT است.',
  'For people who find satisfaction in &ldquo;keeping things running&rdquo; with an operations mindset. If Linux/Windows, virtualization and automation excite you and you value documentation, systems administration is a stable gateway into IT.'),
 'resume_fa': {
  'headline':'مدیر سیستم / سرور | لینوکس، ویندوز سرور، VMware، اتوماسیون',
  'summary':'مدیر سیستم با <strong>۸+ سال</strong> تجربه در نگهداری ۵۰۰+ سرور قابل‌اتکا و امن. اتوماسیون پچ و بکاپ با صرفه‌جویی <strong>۱۴ ساعت/هفته</strong>، دستیابی به <strong>۹۹.۹۵٪</strong> uptime زیرساخت و رهبری مهاجرت VMware به KVM با کاهش هزینه لایسنس <strong>۴۷ هزار پوند/سال</strong>.',
  'skills_fa':['سیستم‌ها','اتوماسیون','قابلیت اطمینان','امنیت'],
  'exp':[
   {'t':'مدیر ارشد سیستم','b':[
    'مدیریت <strong>۵۰۰+ سرور</strong> (لینوکس/ویندوز) با uptime اندازه‌گیری‌شده ۹۹.۹۵٪؛ ساخت stack مانیتورینگ (Zabbix &rarr; Prometheus/Grafana) با کاهش <strong>۵۲٪</strong> نویز هشدار.',
    'اتوماسیون پچ، تأیید بکاپ و تخصیص حساب (Ansible + PowerShell)؛ صرفه‌جویی <strong>۱۴ ساعت/هفته</strong>.',
    'رهبری مهاجرت ۱۸۰ ماشین مجازی از VMware به KVM بدون downtime غیرمنتظره؛ کاهش <strong>۴۷ هزار پوند/سال</strong> هزینه لایسنس.']},
   {'t':'مدیر سیستم','b':[
    'مدیریت Active Directory برای ۹۰۰ کاربر؛ بازسازی OU/GPO با کاهش <strong>۳۸٪</strong> تیکت‌های قفل/گذرواژه.',
    'پیاده‌سازی استراتژی بکاپ 3-2-1 با تمرین‌های ماهانه بازیابی؛ بازیابی ۳ سیستم بحرانی از باج‌افزار ۲۰۱۹ با <strong>کمتر از ۴ ساعت</strong> از دست رفتن داده.']},
   {'t':'تکنسین پشتیبانی IT','b':[
    'پردازش <strong>۲,۵۰۰+ تیکت</strong>؛ نگارش پایگاه دانش داخلی (۶۰ مقاله) که تیکت‌های تکراری را نصف کرد.']}],
  'projbrief':[{'n':'ServerSentinel','d':'تشخیص drift + تأیید خودکار بازیابی بکاپ — چون بکاپ تست‌نشده، تخیل است'}],
  'edu':[{'d':'کارشناسی فناوری اطلاعات','n':''}],
 },
 'guide_en': {
  'story':'Farid started with support tickets and learned &ldquo;systems are reliable when they are rebuildable&rdquo;. During the 2019 ransomware attack, his team lost under 4 hours of data thanks to monthly restore drills. That experience shaped his path: reliability as culture. Farid&rsquo;s pattern: take documentation and restore drills seriously &mdash; the &ldquo;boring&rdquo; work that saves jobs.',
  'whys':['Sysadmins sell &ldquo;reliability&rdquo;; the resume quantifies uptime, recovery and savings &mdash; not server lists.',
    'The ransomware + recovery story is a real example of &ldquo;conscientiousness and ownership&rdquo; (Bock&rsquo;s Googleyness).',
    'ServerSentinel solves every ops team&rsquo;s pain: an untested backup is not a backup.'],
  'path':[
   {'phase':'Phase 0 &mdash; Linux &amp; Windows','dur':'0&ndash;3 months','items':['Linux from basics to admin (LPIC-1/RHCSA material); Bash.','Windows Server and Active Directory basics; applied networking.']},
   {'phase':'Phase 1 &mdash; Professional ops','dur':'3&ndash;5 months','items':['Monitoring (Zabbix/Prometheus), logging, backup &amp; recovery (restic/Veeam).','Virtualization (KVM/VMware); storage basics.','Home lab: 3 VMs with Ansible.']},
   {'phase':'Phase 2 &mdash; Automation &amp; security','dur':'3&ndash;5 months','items':['Ansible + PowerShell/Bash automation; CIS hardening.','Build ServerSentinel.','ITIL basics (incident/problem/change).']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume with uptime/recovery/savings; certifications.','Interview practice: disaster-recovery and server-troubleshooting scenarios.','Tailor per Linux/Windows/Cloud-ops posting.']}],
  'build':{'ServerSentinel':['Inventory collector (SSH/WinRM) with declarative baseline YAML.','Drift reporting (diffs) + Prometheus metrics.','Backup restore-test harness (restore in isolation, run checks, tear down).','Compliance snapshot export + runbook example in README.']},
  'stars':[{'q':'The ransomware recovery story?','a':'<b>STAR:</b> in 2019 file servers got ransomware (S). Per the 3-2-1 plan and monthly restore drills, we recovered from the last clean snapshot (A). Under 4 hours of data lost and business resumed same day (R). Drills then became team culture.'},
   {'q':'Your biggest optimization?','a':'Migrating 180 VMs from VMware to KVM with zero unexpected downtime &mdash; &pound;47k/year saved. The key: phased migration + tested rollback per phase.'}],
  'check':['HomeLab exists and you can show it','Real recovery experience (even lab) documented','Certifications','Genuine scripting ability','PDF checked'],
 'dont':['Don&rsquo;t write &ldquo;I have backups&rdquo; without restore experience','Don&rsquo;t list OSes without impact','Don&rsquo;t hide downtimes in interviews &mdash; how you handled them matters','Don&rsquo;t treat documentation as trivial &mdash; it is what hires you'],
  'books':['<span class="l">The Linux Command Line</span> &mdash; William Shotts','<span class="l">UNIX and Linux System Administration Handbook</span> &mdash; Nemeth et al.',
    '<span class="l">The Practice of System and Network Administration</span> &mdash; Limoncelli','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'ابزار سلامت سرور: بررسی drift کانفیگ نسبت به baseline، تست‌های بازیابی خودکار بکاپ و snapshot انطباق (CIS) برای ممیزی. ویژگی کلیدی: بازیابی خودکار — بکاپی که هرگز بازیابی نشود، داستان است.'],
  'qa':[ [('چطور صادقانه بکاپ را تأیید می‌کنی؟','بازیابی در محیط ایزوله + تست‌های کارکردی (سرویس‌ها بالا، کوئری‌های داده درست). job سبز بکاپ، مدرک نیست؛ بازیابی موفق، مدرک است.'),
    ('مدیریت config drift؟','حالت مطلوب را اعلان کن (Ansible/baseline)، diff هفتگی گزارش بده، تغییرات عمدی از change control بگذرد. drift شرور نیست — drift نامرئی شرور است.')]]},

},
# ============================ CLOUD ============================
'cloud': {
 'teaser_en': 'Architecting and running cloud platforms: AWS/Azure/GCP, IaC and cost optimization.',
 'fit': ('مناسب کسانی که می‌خواهند زیرساخت را به‌صورت کد و مقیاس‌پذیر بسازند. اگر معماری ابری، امنیت و اقتصاد (FinOps) برایتان جذاب است و از حل مسائل چندبعدی لذت می‌برید، مهندسی ابری پرتقاضاترین مسیر زیرساخت امروز است.',
  'For people who want to build infrastructure as code, at scale. If cloud architecture, security and economics (FinOps) attract you and you enjoy multi-dimensional problems, cloud engineering is infrastructure&rsquo;s most in-demand path today.'),
 'resume_fa': {
  'headline':'مهندس ابری (AWS) | Terraform، کوبرنتیز، FinOps',
  'summary':'مهندس ابری با <strong>۵+ سال</strong> تجربه در طراحی و اجرای پلتفرم‌های AWS. تحویل landing zone چندحسابی برای <strong>۳ سازمان</strong>، کاهش <strong>۹۶ هزار پوند/سال</strong> هزینه ابر با FinOps و دستیابی به SLO ۹۹.۹۹٪ در پلتفرم پرداخت.',
  'skills_fa':['هسته AWS','IaC و تحویل','قابلیت اطمینان و هزینه','امنیت'],
  'exp':[
   {'t':'مهندس ابری','b':[
    'طراحی landing zone چندحسابی AWS (Organizations، SCP، شبکه) که به استاندارد <strong>۳ خط محصول</strong> تبدیل شد.',
    'اجرای برنامه فین‌اپس: right-sizing، savings plans و چرخه حیات storage؛ کاهش <strong>۹۶ هزار پوند/سال (۲۶٪)</strong> در حالی که ترافیک ۴۰٪ رشد کرد.',
    'مهندسی استراتژی DR (pilot-light با RTO ۲ ساعت/RPO ۱۵ دقیقه) با اعتبارسنجی game-day فصلی؛ عبور از ممیزی SOC 2 با صفر یافته ابری.']},
   {'t':'مهندس جونیور ابری','b':[
    'مهاجرت ۵۵ workload به AWS (چارچوب 6R) با Terraform؛ صفر قطعی غیرمنتظره در پنجره‌های مهاجرت.',
    'ساخت pipeline استانداردسازی AMI طلایی؛ کاهش زمان ساخت محیط از ۲ روز به <strong>۳۵ دقیقه</strong>.']},
   {'t':'تکنسین زیرساخت IT','b':[
    'اجرای سرورها/VMware درون‌سازمانی؛ شروع مسیر ابری با رهبری مهاجرت آزمایشی ۸ اپ داخلی به EC2.']}],
  'projbrief':[{'n':'LandingZone3000','d':'landing zone آماده تولید AWS با Terraform — امنیت سطح سازمان در <strong>۲ ساعت</strong>'}],
  'edu':[{'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Shiva started with on-prem servers at CityNet and led her first pilot migration of 8 apps; there she fell in love with cloud. At NorthCloud she migrated 55 workloads, and at Helix she ran the FinOps program (26% cost cut with 40% traffic growth). Shiva&rsquo;s pattern: cloud is not just &ldquo;services&rdquo; &mdash; secure and economical architecture is the core skill.',
  'whys':['Cloud is defined by &ldquo;architecture + cost + compliance&rdquo;; the resume quantifies all three (&pound;96k saved, RTO/RPO, SOC 2).',
    'AWS certifications genuinely carry hiring weight in this path (like CKA in DevOps).',
    'LandingZone3000 is &ldquo;repeatable work&rdquo; &mdash; the best portfolio type for a cloud engineer.'],
  'path':[
   {'phase':'Phase 0 &mdash; Infrastructure basics','dur':'0&ndash;3 months','items':['Networking and Linux basics; virtualization concepts.','AWS Cloud Practitioner material with hands-on free tier.']},
   {'phase':'Phase 1 &mdash; Practical AWS','dur':'3&ndash;5 months','items':['VPC, EC2, S3, RDS, deep IAM (SAA material).','Terraform: write your whole lab as IaC.','CI/CD with GitHub Actions.']},
   {'phase':'Phase 2 &mdash; Specialization','dur':'3&ndash;5 months','items':['EKS/ECS, Lambda, Organizations and SCP; Well-Architected.','FinOps: analyze your real bills.','Build LandingZone3000.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume with architecture/cost/compliance numbers; SA Pro/Security certs.','Interview practice: whiteboard cloud architecture.','Tailor per Solutions/Platform/FinOps posting.']}],
  'build':{'LandingZone3000':['Organizations + account factory (Terraform modules).','SCP guardrails + IAM identity center wiring.','Centralized logging (CloudTrail, Config) + networking baseline.','CI validation pipeline + architecture docs with decision records.']},
  'stars':[{'q':'How did you cut 26% cloud cost without quality loss?','a':'<b>STAR:</b> the AWS bill grew 25% yearly with no cost ownership (S). I ran a FinOps program: mandatory tags, showback, rightsizing, non-prod scheduling (A). &pound;96k/year saved while traffic grew 40% (R).'},
   {'q':'Worst cloud security mistake you saw?','a':'A public S3 bucket from a bad template &mdash; &ldquo;default settings&rdquo; again. Now my landing zone has SCPs that choke such access in the cradle.'}],
  'check':['Real cloud lab (even low monthly cost)','At least one valid AWS cert','Real IaC (Terraform), not click-ops','Understanding of billing and cost','PDF checked'],
 'dont':['Don&rsquo;t list AWS services without architecture &mdash; &ldquo;I know S3&rdquo; is not a skill','In design interviews, ask about constraints first &mdash; it signals maturity','Don&rsquo;t exaggerate migrations; state your exact role','Don&rsquo;t treat security as &ldquo;someone else&rsquo;s job&rdquo; &mdash; at minimum take IAM seriously'],
  'books':['<span class="l">AWS Well-Architected Framework</span> (free)','<span class="l">Terraform: Up &amp; Running</span> &mdash; Yevgeniy Brikman',
    '<span class="l">Cloud FinOps</span> &mdash; J.R. Storment','<span class="l">Designing Data-Intensive Applications</span> &mdash; Kleppmann']},
 'pfa': {'abstracts':[
   'landing zone چندحسابی AWS با Terraform: ساختار سازمان، گاردریل SCP، لاگ‌گیری متمرکز، baseline شبکه و account vending — قابل استقرار در یک روز نه یک فصل. امنیت پیش‌فرض، بهتر از انعطاف پیکربندی‌شدنی.'],
  'qa':[ [('چرا اعلانی به‌جای قابل‌پیکربندی؟','landing zone وقتی هر تیمی شخصی‌سازی‌اش کند به drift می‌رسد. پیش‌فرض‌های امن-در-ساخت بهتر از آزادی‌ای‌اند که بعدها بد پیکربندی شود؛ escape hatch مستند دارم.'),
    ('بزرگ‌ترین اشتباه هزینه ابری؟','محیط‌های بدون تگ و غیرتولیدی که ۲۴/۷ می‌چرخند. راه‌حل: فرهنگ (showback) + اتوماسیون (زمان‌بندی) — معمولاً ۱۵ تا ۲۵٪ صرفه‌جویی قبل از هر تغییر معماری.')]]},

},
# ============================ CYBER ============================
'cyber': {
 'teaser_en': 'Defending organizations: monitoring, incident response and threat hunting.',
 'fit': ('مناسب کسانی که ذهن کارآگاهی و اخلاق قوی دارند و از «شکار تهدید» لذت می‌برند. اگر شبکه/سیستم‌ها را می‌فهمید، در بحران آرام می‌مانید و می‌خواهید مدافع باشید نه مهاجم، امنیت سایبری با کمبود جهانی نیرو، مسیر امن شماست.',
  'For people with a detective mind and strong ethics who enjoy &ldquo;hunting threats&rdquo;. If you understand networks/systems, stay calm in crises and want to be a defender (not an attacker), cybersecurity &mdash; with its global talent shortage &mdash; is your secure path.'),
 'resume_fa': {
  'headline':'تحلیلگر امنیت سایبری (SOC) | SIEM، پاسخ به حادثه، شکار تهدید',
  'summary':'تحلیلگر SOC با <strong>۵+ سال</strong> تجربه در دفاع از محیط‌های سازمانی. کاهش <strong>۶۱٪</strong> زمان تشخیص، اتوماسیون <strong>۴۰٪</strong> تریاژ هشدارهای Tier-1 و رهبری پاسخ به ۳۰+ حادثه از جمله کمپین فیشینگ هدفمند با ۴۰۰ کاربر.',
  'skills_fa':['تشخیص و پاسخ','اتوماسیون','تهاجمی/دفاعی','فرایند'],
  'exp':[
   {'t':'تحلیلگر SOC (Tier 2)','b':[
    'کاهش زمان تشخیص از ۳.۲ ساعت به <strong>۷۵ دقیقه</strong> (۶۱٪-) با بازسازی قوانین تشخیص مپ‌شده به MITRE ATT&CK و تیون هشدارهای پرسروصدا.',
    'اتوماسیون تریاژ Tier-1 برای ۸ کلاس هشدار با playbookهای SOAR؛ کاهش <strong>۴۰٪</strong> حجم تریاژ دستی.',
    'رهبری پاسخ به کمپین فیشینگ هدفمند (۴۰۰ کاربر، جمع‌آوری credential)؛ مهار در <strong>۴۷ دقیقه</strong>، صفر تصرف حساب پس از پاسخ.']},
   {'t':'تحلیلگر SOC (Tier 1)','b':[
    'تریاژ ۵۰+ هشدار/روز با بهبود فصلی دقت اسکالیشن؛ نگارش ۳۰ قانون تشخیص پذیرفته‌شده توسط تیم.',
    'ساخت گردش کار گزارش فیشینگ برای ۱,۸۰۰ کارمند؛ تبدیل گزارش‌های کاربران به منبع تشخیص شماره یک.']},
   {'t':'کارآموز امنیت IT','b':[
    'اجرای اسکن آسیب‌پذیری و پیگیری رفع برای ۲۵۰ دارایی؛ پاک‌سازی بک‌لاگ CVE بحرانی در <strong>۶ هفته</strong>.']}],
  'projbrief':[{'n':'HuntBook','d':'کتابخانه ۴۲ شکار تهدید مبتنی بر فرضیه — مپ‌شده به MITRE ATT&CK با قوانین تشخیص'}],
  'edu':[{'d':'کارشناسی مهندسی کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Omid started at Zenith Telecom triaging 50 alerts daily and realized most analyst time was spent on &ldquo;noise queues&rdquo;; that is when he decided to write his own rules and kill the noise. Today at Aegis he has cut MTTD by 61% and published HuntBook. Omid&rsquo;s pattern: a good defender understands the attacker and versions their rules like code.',
  'whys':['Cybersecurity is measured by &ldquo;MTTD/MTTR + ATT&CK coverage&rdquo;; the resume speaks exactly that language.',
    'HuntBook demonstrates the &ldquo;threat hunting discipline&rdquo; SOC teams are hungry for.',
    'The phishing-campaign story (47-minute containment, zero takeovers) is &ldquo;emergent leadership&rdquo; in action.'],
  'path':[
   {'phase':'Phase 0 &mdash; Networks &amp; systems','dur':'0&ndash;3 months','items':['Networking (TCP/IP, DNS, HTTP) and deep Linux/Windows &mdash; no security without these.','Security+ material; security fundamentals.']},
   {'phase':'Phase 1 &mdash; Real SOC','dur':'3&ndash;6 months','items':['SIEM with a home lab (Security Onion / ELK); write queries.','Practice MITRE ATT&CK mapping.','Analyze phishing campaigns in the lab (harming no one).']},
   {'phase':'Phase 2 &mdash; Hunting &amp; response','dur':'3&ndash;5 months','items':['Incident response (NIST); forensics basics.','SOAR/Python automation; detection-as-code.','Build HuntBook.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Resume with MTTD/MTTR/coverage; CySA+/GCIH.','Interview practice: analyze an incident scenario (timeline, IOCs, actions).','Tailor per SOC/IR/Threat Intel posting.']}],
  'build':{'HuntBook':['Pick 5 common ATT&CK techniques; write hunt hypotheses.','Sigma rules + Elastic queries for each; run in your home SIEM lab.','Result templates (found/no-find) + noise estimates.','Expand to 42 hunts; README index by ATT&CK tactic.']},
  'stars':[{'q':'How did you handle the 400-user phishing campaign?','a':'<b>STAR:</b> a fake &ldquo;IT&rdquo; email with a credential harvester got reported (S). I was incident commander; extracted IOCs, revoked sessions, forced password resets (A). Contained in 47 minutes, zero account takeovers; a matching detection rule followed (R).'},
   {'q':'How do you cut alert noise?','a':'Scientific discipline: every rule needs a known false-positive profile. I removed/tuned 200 noisy rules; MTTD improved because analysts reached real signals.'}],
  'check':['Home SIEM lab (Security Onion/ELK)','You genuinely know MITRE ATT&CK','Valid certification (CySA+/GCIH/Security+)','Legal/ethical boundaries respected','PDF checked'],
  'dont':['Don&rsquo;t claim without a lab &mdash; SOC interviews are practical','In interviews explain method, not tool lists','Don&rsquo;t leak real incidents of past employers','Don&rsquo;t write &ldquo;hacker&rdquo; without professional/ethical context'],
  'books':['<span class="l">The Practice of Network Security Monitoring</span> &mdash; Richard Bejtlich','<span class="l">Blue Team Handbook</span> &mdash; Don Murdoch',
    '<span class="l">Incident Response &amp; Computer Forensics</span> &mdash; Mandiant','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'کتابخانه شکار تهدید: ۴۲ شکار مبتنی بر فرضیه، هرکدام با منبع داده، کوئری (Sigma + native)، پروفایل نویز و دنباله تشخیص. نتایج منفی هم منتشر می‌شوند — برای تیم‌ها حافظه سازمانی می‌سازند.'],
  'qa':[ [('عملکرد SOC را صادقانه چطور می‌سنجی؟','MTTD/MTTR با caveats (سوگیری تشخیص)، دقت هشدار و پوشش ATT&CK. از vanity metric مثل تعداد هشدار بپرهیز؛ ۲۰۰ قانون پرسروصدا را کشتم و MTTD بهتر شد.'),
    ('قانون تشخیص خوب چه شکلی است؟','سیگنال پرقدرت، پروفایل false-positive شناخته‌شده، مپ‌شده به ATT&CK با playbook پاسخ. قانون بدون playbook فقط نویز با جاه‌طلبی است.')]]},

},
# ============================ HELP DESK ============================
'helpdesk': {
 'teaser_en': 'The gateway into IT: user support, troubleshooting and building a professional base.',
 'fit': ('بهترین دروازه ورود به IT بدون نیاز به مدرک فنی پیشرفته. اگر صبور هستید، از حل مشکل مردم لذت می‌برید و می‌خواهید از پایه شروع کنید و رشد کنید (به سمت sysadmin، cloud یا security)، پشتیبانی فنی مسیر شماست.',
  'The best gateway into IT without an advanced technical degree. If you are patient, enjoy solving people&rsquo;s problems and want to start from the base and grow (toward sysadmin, cloud or security), IT support is your path.'),
 'resume_fa': {
  'headline':'مهندس پشتیبانی IT | Help Desk، پشتیبانی کاربران، ServiceNow',
  'summary':'مهندس پشتیبانی IT با <strong>۴+ سال</strong> تجربه در ارائه پشتیبانی سریع و انسانی. حل <strong>۴,۲۰۰+ تیکت</strong> با ۹۷٪ رضایت، کاهش <strong>۳۴٪</strong> زمان میانگین حل با کار دانش‌نامه‌ای و اتوماسیون onboarding برای ۳۰+ استخدام/ماه.',
  'skills_fa':['پشتیبانی','فنی','خدمات','رشد'],
  'exp':[
   {'t':'مهندس پشتیبانی IT','b':[
    'حل ~۶۵ تیکت/هفته با CSAT ۹۷٪؛ بهبود نرخ حل تماس اول از ۶۱٪ به <strong>۷۸٪</strong> پس از بازسازی پایگاه دانش.',
    'کاهش <strong>۳۴٪</strong> زمان میانگین حل با نگارش ۴۵ runbook و معرفی چک‌لیست تریاژ مرحله‌ای.',
    'اتوماسیون onboarding کاربران (PowerShell + تمپلیت MDM) برای <strong>۳۰+ استخدام/ماه</strong>؛ کاهش زمان آماده‌سازی از ۳ ساعت به ۲۵ دقیقه.']},
   {'t':'تکنسین Help Desk','b':[
    'پردازش <strong>۲,۸۰۰+ تیکت</strong> (سخت‌افزار، M365، شبکه) با میانگین امتیاز خدمات ۴.۸ از ۵.',
    'رهبری نوسازی شبکه دفتر (Wi-Fi 6، ۸۰ کاربر) با صفر قطعی کسب‌وکار در کات‌آور آخر هفته.']},
   {'t':'کارآموز پشتیبانی IT','b':[
    'تصویرگیری و استقرار <strong>۲۲۰ لپ‌تاپ</strong>؛ ساخت برگه ردیابی دارایی که بعداً به CMDB تبدیل شد.']}],
  'projbrief':[{'n':'FixBook','d':'پایگاه دانش پشتیبانی IT (۴۵ runbook) — کاهش زمان حل <strong>۳۴٪</strong>'}],
  'edu':[{'d':'کارشناسی فناوری اطلاعات','n':''}],
 },
 'guide_en': {
  'story':'Tina started with laptop imaging (220 devices!); her real growth began when she wrote a runbook for every repeated issue. 45 guides cut ticket resolution time 34% and turned her from &ldquo;phone answerer&rdquo; into &ldquo;support systems builder&rdquo;. Tina&rsquo;s pattern: in any job, build something that stays after you.',
  'whys':['Help desk is the &ldquo;entry gate&rdquo;; the resume emphasizes &ldquo;problem solving + automation + satisfaction&rdquo; to show growth potential.',
    'Numbers like 4,200 tickets and 97% satisfaction are exactly what support managers want (Bock&rsquo;s X&ndash;Y&ndash;Z).',
    'FixBook shows &ldquo;level-one work&rdquo; can be engineering &mdash; growth from within.'],
  'path':[
   {'phase':'Phase 0 &mdash; IT foundations','dur':'0&ndash;2 months','items':['CompTIA A+ (hardware, Windows, troubleshooting); networking basics.','Build a home lab: one Windows, one Linux, one router.']},
   {'phase':'Phase 1 &mdash; Organizational skills','dur':'2&ndash;4 months','items':['Microsoft 365 and Active Directory (lab with Windows Server).','ServiceNow/Jira (trial); ITIL 4 concepts.','PowerShell basics for automation.']},
   {'phase':'Phase 2 &mdash; Service &amp; docs','dur':'2&ndash;4 months','items':['Build FixBook (start with 10 real runbooks).','Communication skills: explaining technical things to non-technical people.','MDM and asset management concepts.']},
   {'phase':'Phase 3 &mdash; Market','dur':'1&ndash;2 months','items':['Resume with CSAT/resolution time/ticket counts; certifications.','Interview practice: live troubleshooting (&ldquo;user&rsquo;s internet is down; where do you start?&rdquo;).','Growth goal: SysAdmin/Cloud in 18 months.']}],
  'build':{'FixBook':['Collect 10 real issues (even lab ones); write runbooks.','Triage decision trees per symptom category.','User-facing how-to guides (plain language, screenshots).','Publish with MkDocs; add PowerShell snippets where automation fits.']},
  'stars':[{'q':'How do you handle an angry user?','a':'<b>STAR:</b> a manager was furious &mdash; her presentation started in 20 minutes and video failed (S). I acknowledged the impact first, then step-by-step troubleshooting with a clear ETA (A). Fixed in 6 minutes and she sent a thank-you email (R); I later wrote the conference runbook.'},
   {'q':'How did you cut resolution time 34%?','a':'45 runbooks + tiered triage checklists: repeated tickets went from &ldquo;blind searching&rdquo; to &ldquo;running a guide&rdquo;. FCR rose 61%&rarr;78% &mdash; documentation is this job&rsquo;s best investment.'}],
  'check':['Home IT lab (even small)','A+/ITIL/M365 certifications','At least 10 real runbooks (FixBook)','Soft skills: patience and communication (interviews assess them)','PDF checked'],
  'dont':['Don&rsquo;t treat help desk as a &ldquo;worthless temp job&rdquo; &mdash; it is IT&rsquo;s biggest gateway','Don&rsquo;t write just &ldquo;phone support&rdquo;; highlight automation and documentation','Never forget patience &mdash; these interviews are behavioral','Don&rsquo;t exaggerate technical skill; live troubleshooting interviews exist'],
  'books':['<span class="l">The Practice of System and Network Administration</span> &mdash; Limoncelli','<span class="l">CompTIA A+ Study Guide</span>',
    '<span class="l">How to Win Friends and Influence People</span> &mdash; Dale Carnegie','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'پایگاه دانش پشتیبانی: درخت تصمیم تریاژ، runbook‌های گام‌به‌گام و راهنمای کاربری ساده — ساختاریافته طوری که Tier-1 بدون اسکالیت حل کند. هر تیکتی که دو بار حل شود، یعنی شکست مستندسازی.'],
  'qa':[ [('با کاربر عصبانی چه می‌کنی؟','ابتدا اثر را تأیید می‌کنم («می‌فهمم که این کارتان را متوقف کرده»)، سپس گام‌های روشن و ETA. خشم یک داده است: تکرارش معمولاً یعنی شکست فرایند.'),
    ('چه زمانی اسکالیت می‌کنی؟','وقتی runbook می‌گوید، یا بعد از دو فرضیه شکست‌خورده — با یادداشت تحویل کامل. اسکالیت زودهنگام با یادداشت خوب، بهتر از قهرمان‌بازی وقت‌کش است.')]]},
},
}
