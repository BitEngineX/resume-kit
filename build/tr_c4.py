# -*- coding: utf-8 -*-
# Translations for hardware & embedded track (4 roles).
TR = {

# ============================ HARDWARE DESIGN ============================
'hardware': {
 'teaser_en': 'Digital and analog board design &mdash; the profession of physical computing.',
 'fit': ('مناسب کسانی که از فیزیک الکترونیک و ساختن تخته‌های واقعی لذت می‌برند. اگر به PCB، FPGA و اسیلوسکوپ علاقه دارید و حوصلهٔ دقت و صبر را دارید، طراحی سخت‌افزار حرفه‌ای کم‌رقیب و پرطرفدار برای عاشقان سخت‌افزار است.',
  'For people who enjoy electronics physics and building real boards. If PCBs, FPGAs and oscilloscopes attract you and you have the patience for precision, hardware design is a low-competition, beloved profession for hardware enthusiasts.'),
 'resume_fa': {
  'headline':'مهندس طراحی سخت‌افزار | PCB، FPGA، طراحی آنالوگ/دیجیتال',
  'summary':'مهندس سخت‌افزار با <strong>۷+ سال</strong> تجربه در طراحی تخته‌های الکترونیکی از مفهوم تا تولید. تحویل ۱۴ طرح PCB با ۹۲٪ تسلیم‌های first-pass، طراحی تغذیه‌ای با بهبود <strong>۴.۲ واحد درصدی</strong> بازدهی و کاهش <strong>۵۵٪</strong> انتشار EMI در محصول صنعتی.',
  'skills_fa':['طراحی دیجیتال','آنالوگ/تغذیه','آزمایش و اعتبارسنجی','تولید'],
  'exp':[
   {'t':'مهندس ارشد سخت‌افزار','b':[
    'طراحی ۱۴ برد در سه نسل محصول (فرکانس تا ۱.۲ گیگاهرتز) با نرخ تسلیم first-pass ۹۲٪؛ صرفه‌جویی تخمینی ~۲۱ هزار پوند هزینه‌های چرخش.',
    'طراحی مبدل تغذیه ۲۰۰ واتی (بهینه‌سازی پخش حرارت + قدرت)؛ بهبود <strong>۴.۲ واحد درصدی</strong> بازدهی و کاهش ۱۱ درجه دمای اوج.',
    'رهبری ممیزی EMI با اصلاح پوشش و فیلتر؛ کاهش <strong>۵۵٪</strong> تشعشع رادیویی و عبور از تستهای CE اولین بار.']},
   {'t':'مهندس طراحی سخت‌افزار','b':[
    'طراحی مبدل ADC دقیق (۱۶ بیت) با اندازه‌گیری‌شده ENOB ۱۴.۱ در تمام دماهای عملیاتی؛ تحویل ۴ برد FPGA با زمان‌بندی closure در همان دور اول.',
    'مدیریت ارتباط با تولیدکننده EMS؛ کاهش <strong>۴۰٪</strong> خرابی مونتاژ با اصلاح طرح DFM.']},
   {'t':'مهندس تست سخت‌افزار','b':[
    'ساخت بستر تست خودکار (LabVIEW + bed-of-nails) برای ۹ محصول؛ کاهش زمان تست از ۲۲ دقیقه به <strong>۳ دقیقه</strong>.']}],
  'projbrief':[{'n':'TinyScope','d':'اسیلوسکوپ USB باز (۱۰۰ مگاهرتز) با سخت‌افزار و firmware مستند — آموزش از طریق ساختن'}],
  'edu':[{'d':'کارشناسی مهندسی الکترونیک','n':''}],
 },
 'guide_en': {
  'story':'Babak&rsquo;s childhood was full of solder and dead circuits; in university he realized designing &ldquo;correct in the first round&rdquo; boards is a learnable art. At Aron he did 14 boards with a 92% first-pass rate. Babak&rsquo;s pattern: hardware rewards the patient &mdash; every board is a masterclass.',
  'whys':['Hardware is validated by &ldquo;results and numbers&rdquo; (first-pass rate, efficiency, EMI) &mdash; exactly what this resume does.',
    'From testing to design is a realistic hardware entry pattern.',
    'TinyScope is a complete physical project (schematic, PCB, firmware, enclosure) &mdash; pure portfolio currency.'],
  'path':[
   {'phase':'Phase 0 &mdash; Electrical foundations','dur':'0&ndash;3 months','items':['Circuit theory (analog/digital); applied mathematics.','Practical electronics: build real circuits (The Art of Electronics).']},
   {'phase':'Phase 1 &mdash; CAD &amp; PCB','dur':'3&ndash;5 months','items':['KiCad/Altium; design a 2-layer board from schematic to fabrication.','Fabrication and assembly of your own project; experience the whole cycle.']},
   {'phase':'Phase 2 &mdash; Specialization','dur':'3&ndash;6 months','items':['FPGA (VHDL/Verilog) or precision analog design (Horowitz &amp; Hill).','EMC/EMI and thermal design; test instrumentation (oscilloscope, VNA).','Build TinyScope.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Portfolio with photos, schematic, test results and (most importantly) failures.','Interview practice: design + debug scenarios (clean the whiteboard).','Tailor per digital/analog/FPGA/EMC posting.']}],
  'build':{'TinyScope':['Front-end design (attenuator, op-amp, ADC); simulate in LTspice.','2-layer KiCad PCB with EMC care; order and assemble.','FPGA signal averaging, USB streaming, host-side plot.','Housing (laser-cut/acrylic); full docs with measured results.']},
  'stars':[{'q':'How did you achieve 92% first-pass success?','a':'<b>STAR:</b> early boards kept needing respins for EMC or thermal issues (S). I added pre-fabrication checklists (power/thermal/EMC) and reviews with test engineers (A). First-pass success hit 92%, saving ~&pound;21k in respins (R).'},
   {'q':'A board debugging story?','a':'An intermittent ADC noise failure: two weeks of systematic debugging (hypothesis &rarr; measurement &rarr; elimination) traced it to a bad decoupling capacitor. Learned: debug like a scientist, not with guesswork.'}],
  'check':['A real fabricated board (photos and files)','Failure stories included (debugging is this job&rsquo;s main skill)','Basic EMC awareness','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t present simulation as &ldquo;tested&rdquo; &mdash; real measurements matter','Don&rsquo;t skip failures &mdash; they are your experience','Don&rsquo;t say &ldquo;designed X&rdquo; if you only did part &mdash; state scope','Don&rsquo;t overload the resume with datasheets; write outcomes'],
  'books':['<span class="l">The Art of Electronics</span> &mdash; Horowitz &amp; Hill','<span class="l">High-Speed Digital Design</span> &mdash; Howard Johnson',
    '<span class="l">EMC for Product Designers</span> &mdash; Tim Williams','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'اسیلوسکوپ USB بازساخته‌شده از صفر: مسیر سیگنال آنالوگ، ADC ۱۰۰MS/s، میانگین‌گیری روی FPGA و استریم USB. کل تخته، شماتیک و firmware مستند و متن‌باز است — درس الکترونیک به‌صورت پروژه.'],
  'qa':[ [('چرا اسیلوسکوپ تجاری نخرم؟','می‌توانی؛ این برای یادگیری است. طراحی جلوی آنالوگ دقیق، EMC و firmware سیگنال را می‌آموزد — و در مصاحبه نشان می‌دهی چرخه کامل ساخت را زندگی کرده‌ای.'),
    ('دشوارترین بخش پروژه؟','جلوی آنالوگ: noise floor و bandwidth باید با هم بسازند. چند بار redesign کردم تا ENOB قابل‌قبول به دست آمد — شکست‌ها بخشی از مستندات‌اند.')]]},

},
# ============================ EMBEDDED ============================
'embedded': {
 'teaser_en': 'Microcontrollers, RTOS and firmware &mdash; the soul of smart devices.',
 'fit': ('مناسب کسانی که در مرز سخت‌افزار و نرم‌افزار هیجان‌زده می‌شوند. اگر دوست دارید با محدودیت‌های واقعی حافظه و توان کار کنید، RTOS یاد بگیرید و firmware بنویسید که سال‌ها در محصول بماند، مهندسی نهفته مسیر شماست.',
  'For people excited at the hardware/software boundary. If you like working with real memory and power constraints, learning RTOS and writing firmware that lives in products for years, embedded engineering is your path.'),
 'resume_fa': {
  'headline':'مهندس سیستم‌های نهفته | C/C++، STM32، RTOS، طراحی کم‌مصرف',
  'summary':'مهندس نهفته با <strong>۵+ سال</strong> تجربه در firmware صنعتی و مصرفی. دستیابی به مصرف استنباطی <strong>۳.۱ میکروآمپر</strong> (۲۳ ماه عمر باتری)، رهبری صنعتی‌سازی ۳ محصول BLE با تولید <strong>۴۰۰ هزار+ دستگاه</strong> در سال و کاهش <strong>۶۸٪</strong> حوادث میدانی با سیستم تشخیص و به‌روزرسانی OTA.',
  'skills_fa':['firmware','کم‌مصرف','سیستم‌ها','تولید'],
  'exp':[
   {'t':'مهندس ارشد نهفته','b':[
    'دستیابی به مصرف استنباطی ۳.۱ میکروآمپر در طراحی حسگر صنعتی؛ عمر باتری اندازه‌گیری‌شده <strong>۲۳ ماه</strong> (هدف: ۱۸ ماه) با افزودن حالت‌های deep-sleep و FIFO DMA.',
    'رهبری firmware سه محصول BLE از نمونه‌سازی تا تولید انبوه (<strong>۴۰۰ هزار+ دستگاه/سال</strong>)؛ گذراندن صدوری CE/FCC در اولین تلاش.',
    'طراحی زیرساخت به‌روزرسانی OTA (image دوتایی + rollback + bootloader امن)؛ کاهش <strong>۶۸٪</strong> حوادث میدانی مرتبط با firmware.']},
   {'t':'مهندس firmware','b':[
    'پیاده‌سازی پشته پروتکل سفارشی (Modbus + CAN) روی STM32؛ بهبود ۳ برابری توان عملیاتی در بار نمونه‌برداری بالا.',
    'ساخت HIL تست جامع (۸۰۰+ تست خودکار روی سخت‌افزار شبیه‌سازی‌شده)؛ کاهش <strong>۷۵٪</strong> باگ‌های رسیده به آزمایشگاه تأیید.']},
   {'t':'مهندس جونیور نهفته','b':[
    'نوشتن درایورهای I2C/SPI/UART برای ۱۲ حسگر؛ ساخت ابزار تست داخلی با پایتون که زمان تأیید دستی را نصف کرد.']}],
  'projbrief':[{'n':'PowerPulse','d':'چارچوب اندازه‌گیری دقیق مصرف نهفته (nA&ndash;mA) — پروفایل‌گیری انرژی را علمی کرد'}],
  'edu':[{'d':'کارشناسی مهندسی برق/کامپیوتر','n':''}],
 },
 'guide_en': {
  'story':'Mehdi loved Arduino in high school; at Aron Industries he faced real constraints &mdash; a device that had to live 18 months on a coin cell. That challenge taught him deep-sleep design, DMA and low-power thinking. Today he has shipped 3 BLE products (400k+ devices/year). Mehdi&rsquo;s pattern: embedded is the art of constraints &mdash; learn to love them.',
  'whys':['Embedded is proven with &ldquo;measurable constraints&rdquo;: &micro;A, battery life, field incidents &mdash; numbers that prove real-device work.',
    'The OTA story (68% fewer field incidents) shows product thinking, not just coding.',
    'PowerPulse turns &ldquo;low-power skill&rdquo; into a demonstrable tool.'],
  'path':[
   {'phase':'Phase 0 &mdash; C &amp; microcontrollers','dur':'0&ndash;3 months','items':['Professional C (pointers, memory, volatile); basic digital electronics.','STM32/ESP32: GPIO, UART, I2C, SPI, timers, interrupts.']},
   {'phase':'Phase 1 &mdash; RTOS &amp; architecture','dur':'3&ndash;5 months','items':['FreeRTOS: tasks, queues, semaphores; event-driven design.','Communication protocols (Modbus/CAN); HAL/LL layering.','Test-driven firmware (Unity/CppUTest).']},
   {'phase':'Phase 2 &mdash; Specialization','dur':'3&ndash;5 months','items':['Low-power design (sleep modes, clock management); build PowerPulse.','Bootloaders and OTA; security fundamentals (secure boot).','RTOS/ARM Cortex-M debugging at register level.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Portfolio with real boards, measured numbers and scope per project.','Interview practice: C debugging, pointer questions, RTOS design.','Tailor per IoT/consumer/automotive/industrial posting.']}],
  'build':{'PowerPulse':['INA219/current-shunt board + op-amp ranges (nA&ndash;mA).','Firmware for logging and test-pattern execution (deep-sleep, active, radio).','PC host app with real-time graph and anomaly detection.','Energy budget calculator; publish as open hardware + docs.']},
  'stars':[{'q':'How did you hit 23 months of battery life?','a':'<b>STAR:</b> the sensor device missed its 18-month target (11 months measured) (S). Profiled with PowerPulse: RTC timer wakeups and idle peripherals were eating current (A). Deep-sleep states + FIFO DMA hit 3.1&micro;A sleep &mdash; 23 months measured (R).'},
   {'q':'A hard debugging story?','a':'Intermittent crashes in a production BLE device &mdash; stack overflow in an ISR. With a hardware watchdog, coredumps and logic analyzer I fixed it in a week; then I made coredump collection standard across the fleet.'}],
  'check':['A real board with real firmware (not just simulator)','Measured numbers (power, timing, memory)','Clear project scope (what you did vs team)','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t equate Arduino with embedded engineering &mdash; move to professional toolchains','Don&rsquo;t list protocols without real experience','Don&rsquo;t exaggerate low-power claims &mdash; interviewers measure with meters','Don&rsquo;t present &ldquo;I wrote some code&rdquo; &mdash; write &ldquo;I shipped a product&rdquo;'],
  'books':['<span class="l">Making Embedded Systems</span> &mdash; Elecia White','<span class="l">The Definitive Guide to ARM Cortex-M</span> &mdash; Joseph Yiu',
    '<span class="l">Test Driven Development for Embedded C</span> &mdash; James Grenning','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'ابزار اندازه‌گیری مصرف firmware: سخت‌افزار shunt چنددامنه‌ای، ثبت رویداد و مقایسه پروفایل‌های انرژی بین buildها. با PowerPulse می‌توان هر تصمیم firmware را با هزینه انرژی‌اش سنجید.'],
  'qa':[ [('چرا پروفایل انرژی اهمیت دارد؟','۲۰٪ پاور یعنی عمر باتری کمتر یا باتری بزرگ‌تر و گران‌تر. با ابزار دقیق، تیم دیگر حدس نمی‌زند — تصمیم‌ها با عدد گرفته می‌شوند.'),
    ('خواب عمیق چطور بهینه می‌شود؟','سه ستون: قطع کلاک‌ها و پریفرال‌های بیکار، مدیریت هوشمند منابع بیدارکننده (RTC/GPIO)، و اندازه‌گیری مداوم. ادعا بدون اندازه‌گیری، حدس است.')]]},

},
# ============================ FPGA ============================
'fpga': {
 'teaser_en': 'Digital design with VHDL/Verilog &mdash; the world of reconfigurable computing.',
 'fit': ('مناسب کسانی که از تفکر موازی و سخت‌افزار قابل‌پیکربندی لذت می‌برند. اگر به VHDL/Verilog، سیگنال‌های پرسرعت و شتاب‌دهنده‌های سخت‌افزاری علاقه دارید، طراحی FPGA مسیر کم‌رقیب، دقیق و درخشان است.',
  'For people who enjoy parallel thinking and reconfigurable hardware. If VHDL/Verilog, high-speed signals and hardware accelerators attract you, FPGA design is a low-competition, precise, brilliant path.'),
 'resume_fa': {
  'headline':'مهندس FPGA | VHDL، Verilog، طراحی دیجیتال پرسرعت',
  'summary':'مهندس FPGA با <strong>۵+ سال</strong> تجربه در طراحی دیجیتال و پردازش سیگنال سخت‌افزاری. تحویل شتاب‌دهنده سیگنال با <strong>۹ برابر</strong> توان عملیاتی نسبت به پردازش نرم‌افزاری، دستیابی به closure زمان‌بندی در <strong>۳۸۰ مگاهرتز</strong> و ۲۴/۷ کار پایدار در استقرارهای صنعتی.',
  'skills_fa':['زبان‌های HDL','معماری','ابزارها','سیستم‌ها'],
  'exp':[
   {'t':'مهندس ارشد FPGA','b':[
    'طراحی شتاب‌دهنده سیگنال پردازش real-time (Xilinx Zynq) با <strong>۹ برابر</strong> توان عملیاتی و تأخیر ثابت میکروثانیه‌ای نسبت به پیاده‌سازی نرم‌افزاری.',
    'دستیابی به closure زمان‌بندی در <strong>۳۸۰ مگاهرتز</strong> (هدف: ۳۰۰) با بازمعماری pipeline و محدودسازی مسیرهای بحرانی در ابزار Vivado.',
    'طراحی IP core پروتکل سفارشی (AXI4-Stream + DMA) با پذیرفته‌شدن به‌عنوان IP استاندارد داخلی برای ۳ تیم.']},
   {'t':'مهندس FPGA','b':[
    'پیاده‌سازی سیستم multichannel data-acquisition روی Artix-7؛ ۱۶ کانال هم‌زمان با jitter کمتر از ۱۰۰ پیکوثانیه.',
    'ساخت testbench خودکار (cocotb + شبیه‌ساز گیت‌لول)؛ کاهش <strong>۷۰٪</strong> باگ‌های کشف‌شده پس از synthesis.']},
   {'t':'مهندس جونیور FPGA','b':[
    'طراحی بلوک‌های کمکی (FIFO، arbiters، clock-domain crossing)؛ اجرای ۲۰۰+ تست regression خودکار در CI.']}],
  'projbrief':[{'n':'StreamCore','d':'هسته پردازش جریان سیگنال باز روی Artix-7 — ۹ برابر سریع‌تر از نرم‌افزار'}],
  'edu':[{'d':'کارشناسی مهندسی برق','n':''}],
 },
 'guide_en': {
  'story':'Parsa fell in love with Verilog in a university digital design course; the professor said &ldquo;hardware thinks in parallel&rdquo; and that sentence set his path. At Aron he designed an accelerator 9x faster than software, and at SkyCore he reached 380MHz timing closure. Parsa&rsquo;s pattern: FPGA is for people who like thinking in parallel &mdash; and documenting every cycle.',
  'whys':['FPGA skill is proven by &ldquo;frequency, throughput and reliability&rdquo; &mdash; the resume is written in exactly those numbers.',
    'StreamCore is a complete project (RTL, testbench, real board) &mdash; showcase-worthy.',
    'FPGA has a deep but narrow talent market; documented portfolios get hired faster.'],
  'path':[
   {'phase':'Phase 0 &mdash; Digital fundamentals','dur':'0&ndash;3 months','items':['Digital design (FSM, pipeline, memory); Verilog/VHDL.','Simulate with Icarus Verilog/ModelSim.']},
   {'phase':'Phase 1 &mdash; RTL &amp; verification','dur':'3&ndash;5 months','items':['Synthesizable RTL principles (CDC, timing); testbench with cocotb/UVM.','FPGA design flow (Vivado/Quartus); implement real boards.']},
   {'phase':'Phase 2 &mdash; Architecture','dur':'3&ndash;6 months','items':['SoC concepts (Zynq, AXI, DMA); DSP in hardware (filtering, FFT).','Timing closure and area optimization; security/encryption.','Build StreamCore.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Portfolio with frequency/throughput numbers and waveforms.','Interview practice: RTL design, FSM, timing analysis.','Tailor per telecom/embedded-DSP/accelerator posting.']}],
  'build':{'StreamCore':['Pipeline architecture in RTL with simulation testbenches.','AXI4-Stream interface + DMA to DRAM; cocotb integration tests.','Timing constraints; optimize closure to 380MHz.','Real board measurement + comparison benchmarks vs software (README).']},
  'stars':[{'q':'How did you get 9x speedup?','a':'<b>STAR:</b> software signal processing missed real-time deadlines (S). I designed a pipeline architecture in RTL with dataflow optimization (A). 9x throughput with microsecond-constant latency and stable 24/7 operation (R).'},
   {'q':'How do you handle timing closure?','a':'With constraints and discipline: register retiming, pipelining critical paths, targeted placement. I raised 300MHz&ndash;&gt;380MHz with three targeted iterations, documented in the repo.'}],
  'check':['A real FPGA design (board or documented simulation)','Timing/throughput numbers in resume','Understanding of verification (testbench)','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t present simulation-only as &ldquo;deployed&rdquo;','Don&rsquo;t write &ldquo;VHDL/Verilog&rdquo; without real projects','Don&rsquo;t exaggerate frequencies &mdash; interviewers ask for timing reports','Don&rsquo;t ignore CDC &mdash; interviewers&rsquo; favorite question'],
  'books':['<span class="l">The Zynq Book</span> (free)','<span class="l">RTL Design with SystemVerilog</span>',
    '<span class="l">Digital Design and Computer Architecture</span> &mdash; Harris &amp; Harris','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'هسته پردازش جریان سیگنال روی Artix-7: pipeline داده‌ای عمیق، اینترفیس AXI4-Stream و DMA به DRAM؛ با تست‌های cocotb و benchmark واقعی روی برد. جزئیات RTL و محدودسازی زمان‌بندی مستند است.'],
  'qa':[ [('چرا ۹ برابر و نه بیشتر؟','۹ برابر سقف بهینه‌سازی معماری pipeline و پهنای باند DRAM است؛ ادعاهای بزرگ‌تر بدون benchmark قابل‌دفاع نیست. کل جزئیات محدودسازی در README.'),
    ('تست‌نویسی RTL چطور انجام می‌شود؟','testbench cocotb با test caseهای تصادفی و مرجع نرم‌افزاری؛ هر ورودی مقایسه می‌شود. verification نیمی از پروژه است — ادعای ۹ برابر بدون آن، حدس است.')]]},

},

# ============================ ROBOTICS ============================
'robotics': {
 'teaser_en': 'Hardware, software and intelligence combined: robots, sensors and connected devices.',
 'fit': ('مناسب کسانی که نمی‌خواهند فقط یک تخصص داشته باشند — سخت‌افزار، نرم‌افزار و هوش را با هم ترکیب می‌کنند. اگر از رباتیک، حسگرها و دستگاه‌های متصل هیجان‌زده می‌شوید و دوست دارید سیستم‌های خودمختار بسازید، مهندسی رباتیک و IoT مسیر چندتخصصی شماست.',
  'For people who refuse a single discipline &mdash; combining hardware, software and intelligence. If robotics, sensors and connected devices excite you and you want to build autonomous systems, robotics/IoT engineering is your multi-disciplinary path.'),
 'resume_fa': {
  'headline':'مهندس رباتیک و اینترنت اشیا | ROS، سیستم‌های نهفته، حسگرها',
  'summary':'مهندس رباتیک/IoT با <strong>۶+ سال</strong> تجربه در ساخت سیستم‌های خودمختار و دستگاه‌های متصل. بهبود نرخ موفقیت ناوبری ربات به <strong>۹۴٪</strong>، تحویل پلتفرم مدیریت ناوگان برای <strong>۳۲۰ دستگاه</strong> و کاهش <strong>۴۹٪</strong> توقف‌های غیرمنتظره با نگهداری پیش‌بینانه.',
  'skills_fa':['رباتیک','نهفته/IoT','سیستم‌ها','عملیات'],
  'exp':[
   {'t':'مهندس رباتیک','b':[
    'بهبود نرخ موفقیت ناوبری خودمختار از ۷۸٪ به <strong>۹۴٪</strong> با فیوژن حسگری (LiDAR + IMU + بینایی) و بازطراحی planner در ROS 2؛ ۱,۲۰۰+ مأموریت میدانی واقعی.',
    'ساخت سیستم شبیه‌سازی (Gazebo + scenarioهای تصادفی)؛ کاهش <strong>۶۵٪</strong> زمان تست میدانی و تست ایمنی قبل از استقرار.',
    'طراحی کنترل‌کننده سطح پایین موتور با تأخیر <strong>زیر ۲ میلی‌ثانیه</strong>؛ حذف نوسان‌های حرکتی در بارهای متغیر.']},
   {'t':'مهندس IoT','b':[
    'تحویل پلتفرم مدیریت ناوگان دستگاه‌ها (MQTT + edge gateway) برای <strong>۳۲۰ دستگاه</strong> با uptime ۹۹.۹٪؛ نظارت سلامت و به‌روزرسانی OTA.',
    'کاهش <strong>۴۹٪</strong> توقف‌های غیرمنتظره با نگهداری پیش‌بینانه (مدل‌های ساده روی داده‌های لرزش/دما).']},
   {'t':'توسعه‌دهنده جونیور نهفته','b':[
    'نوشتن درایور حسگر و firmware برای ۹ برد مبتنی بر STM32؛ ساخت ابزار کالیبراسیون خودکار.']}],
  'projbrief':[{'n':'FleetOps-IoT','d':'مدیریت ناوگان از کارخانه تا داشبورد — gateway، OTA و نگهداری پیش‌بینانه'}],
  'edu':[{'d':'کارشناسی مهندسی کامپیوتر','n':'تمرکز: رباتیک و نهفته'},
   {'d':'کارشناسی ارشد رباتیک','n':'Distinction'}],
 },
 'guide_en': {
  'story':'Arman was the kid who took apart every robot; at university he learned robotics is 30% algorithms and 70% &ldquo;the rest&rdquo; &mdash; sensors, timing, real-world mess. His navigation system hit 94% only after he fused LiDAR with vision and rethought the planner. Arman&rsquo;s pattern: build real robots, measure in the field, and never trust the simulator alone.',
  'whys':['Robotics/IoT is proven by &ldquo;field numbers&rdquo;: navigation success, fleet uptime, prevented downtime &mdash; the resume leads with those.',
    'FleetOps-IoT is a complete system (device &rarr; gateway &rarr; cloud &rarr; dashboard) &mdash; exactly what IoT teams need.',
    'Multi-disciplinary profiles (embedded + ROS + cloud) are rare &mdash; deep career capital (Newport).'],
  'path':[
   {'phase':'Phase 0 &mdash; Embedded + programming','dur':'0&ndash;3 months','items':['C/C++ and Python; microcontrollers (STM32/ESP32).','Electronics basics: sensors, buses (I2C/SPI/UART).']},
   {'phase':'Phase 1 &mdash; ROS &amp; robotics','dur':'3&ndash;6 months','items':['ROS 2: nodes, topics, services, TF; Gazebo simulation.','Navigation (Nav2), SLAM basics; sensor fusion concepts.','Build a real robot (even a small one) and measure it.']},
   {'phase':'Phase 2 &mdash; IoT &amp; production','dur':'3&ndash;5 months','items':['MQTT, edge gateways, OTA updates; cloud IoT platforms.','Reliability in the field: watchdogs, offline queues, telemetry.','Build FleetOps-IoT.']},
   {'phase':'Phase 3 &mdash; Market','dur':'2&ndash;3 months','items':['Portfolio with field data (success rates, uptime) + videos.','Interview practice: robotics/IoT system design + debugging.','Tailor per Robotics/IoT/Autonomy posting.']}],
  'build':{'FleetOps-IoT':['ESP32 gateway + MQTT telemetry (health, sensors) to a time-series DB.','OTA update system (signed images, rollback).','Dashboard: fleet map, device health, alert rules.','Predictive-maintenance model (vibration/temperature) + field case study in README.']},
  'stars':[{'q':'How did you reach 94% navigation success?','a':'<b>STAR:</b> the robot missed 22% of autonomous missions in the field (S). I fused LiDAR + IMU + camera and rewrote the planner around dynamic obstacles (A). Success hit 94% across 1,200+ real missions (R); the simulator + random scenarios made it repeatable.'},
   {'q':'A device failure in the field?','a':'A gateway kept dropping offline &mdash; watchdog resets masked a memory leak. I added coredumps and telemetry, found the leak in a driver buffer, and made watchdog reporting standard across the fleet.'}],
  'check':['A real robot/device with field measurements','ROS 2 + embedded experience (not just tutorials)','System thinking (device to cloud)','Real contact details','PDF checked'],
  'dont':['Don&rsquo;t present simulator-only results as field-tested','Don&rsquo;t claim &ldquo;AI robot&rdquo; &mdash; state sensors, algorithms and success rates','Don&rsquo;t ignore safety &mdash; robots interact with the physical world','Don&rsquo;t hide failures &mdash; field data includes them'],
  'books':['<span class="l">Programming Robots with ROS</span> &mdash; O&rsquo;Kane et al.','<span class="l">Probabilistic Robotics</span> &mdash; Thrun et al.',
    '<span class="l">Making Embedded Systems</span> &mdash; Elecia White','<span class="l">Work Rules!</span> &mdash; Bock']},
 'pfa': {'abstracts':[
   'پلتفرم مدیریت ناوگان IoT: از کارخانه تا داشبورد — gateway مبتنی بر ESP32، telemetry از طریق MQTT، به‌روزرسانی OTA امضاشده با rollback، و مدل نگهداری پیش‌بینانه روی داده‌های لرزش/دما. ۳۲۰ دستگاه واقعی، ۴۹٪ توقف کمتر.'],
  'qa':[ [('چرا OTA با امضا و rollback؟','دستگاه میدانی بدون به‌روزرسانی امن، بدهی فنی است. اما به‌روزرسانی بدون rollback قمار است — یک firmware بد می‌تواند کل ناوگان را زمین‌گیر کند. rollback خودکار، اعتماد تیم عملیات را می‌سازد.'),
    ('نگهداری پیش‌بینانه با مدل ساده؟','بله — لرزش/دما + قواعد ساده یا مدل‌های درختی کوچک روی خود دستگاه/gateway. پیچیدگی کمتر = قابل اشکال‌زدایی در میدان؛ ۴۹٪ توقف کمتر با همین مدل «ساده» به دست آمد.')]]},
},
}
