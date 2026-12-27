# -*- coding: utf-8 -*-
"""
Northgard Persian v5 — Remaining CDB translations for `building` (292 items)
and `unit` (153 items).

Rules followed:
- Logical UTF-8 Persian (no reshaping or BiDi).
- Exact item IDs and dot-field paths from en_cdb_remaining.json.
- Every ::var::, [Tag], [Tag]s, [!Tag]s, [::var::] placeholder preserved verbatim.
- Wikipedia-style naming for unique/mythological heroes & landmarks; crisp natural
  Persian for common buildings and units.
"""

CDB_V5_ENTITIES_FA = {
    "building": {
        "WoodLodge": {
            "texts.name": "کلبه هیزم‌شکن",
            "texts.desc": "روستاییان خود را به‌عنوان [Woodcutter]s بگمارید تا در این منطقه چوب گردآوری کنند.",
            "texts.plural.name": "کلبه‌های هیزم‌شکن",
        },
        "Fields": {
            "texts.name": "مزرعه",
            "texts.desc": "روستاییان خود را به‌عنوان [Farmer]s بگمارید تا در تابستان مقادیر بیشتری [Food] تولید کنند.",
            "texts.plural.name": "مزارع",
        },
        "FishermanHouse": {
            "texts.name": "کلبه ماهیگیری",
            "texts.desc": "روستاییان خود را به‌عنوان [Fisherman]s بگمارید تا حتی در زمستان نیز [Food] تولید کنند.",
            "texts.plural.name": "کلبه‌های ماهیگیری",
        },
        "OfferingWell": {
            "texts.name": "چاه پیشکش",
            "texts.desc": "به‌صورت خودکار روابط با جناح‌های بی‌طرف در مناطق مجاور را بهبود می‌بخشد و آن‌ها را کمتر نسبت به شما پرخاشگر می‌کند.",
            "texts.flavor": "همه هر از گاهی از هدیه خوششان می‌آید!",
            "texts.plural.name": "چاه‌های پیشکش",
        },
        "CarvedStoneRat": {
            "texts.name": "موش سنگی حکاکی‌شده",
            "texts.plural.name": "موش‌های سنگی حکاکی‌شده",
        },
        "ExplorerCamp": {
            "texts.name": "عمارت راه‌جو",
            "texts.flavor": "بیشتر سال خالی می‌ماند.",
            "texts.plural.name": "عمارت‌های راه‌جو",
        },
        "CaroTavern": {
            "texts.name": "شرابخانه",
            "texts.desc": "[InnKeeper02]s گمارده‌شده در این ساختمان، [Happy] را کارآمدتر افزایش می‌دهند. [Comfort] این منطقه را بالا می‌برد.",
            "texts.shortDesc": "میخانه‌داران کارآمدتر",
        },
        "Inn": {
            "texts.name": "مهمان‌سرا",
            "texts.desc": "[Comfort] همه مناطق مجاور را افزایش می‌دهد.",
            "texts.shortDesc": "افزایش زیست‌پذیری در همه مناطق مجاور",
        },
        "FoodPicker": {
            "texts.name": "پاسگاه گردآوری",
            "texts.desc": "رعایای گمارده‌شده را به [Farmer02]s تبدیل می‌کند تا [Food] فراهم کنند. همچنین حداکثر انبار غذای شما را افزایش می‌دهد.",
            "texts.plural.name": "پاسگاه‌های گردآوری",
        },
        "YardFarm": {
            "texts.name": "کشتزار",
            "texts.desc": "رعایای گمارده‌شده را به [Farmer02]s تبدیل می‌کند تا [Food] برداشت کنند. محصول فراوان تابستان آن‌ها کمبود زمستان را جبران می‌کند.",
            "texts.plural.name": "کشتزارها",
            "texts.shortDesc": "تابستان‌های پربار و زمستان‌های کم‌محصول",
        },
        "Fisigard": {
            "texts.name": "شیلات",
            "texts.desc": "رعایای گمارده‌شده را به [Fisherman02]s تبدیل می‌کند تا [Fish] صید کنند. آن‌ها در طول سال بهره‌وری متوسط اما پایداری دارند.",
            "texts.plural.name": "شیلات‌ها",
            "texts.shortDesc": "تولید پایدار در تمام طول سال",
        },
        "Buret": {
            "texts.name": "شکارگاه",
            "texts.desc": "رعایای گمارده‌شده را به [Hunter]s تبدیل می‌کند تا [Meat] فراهم کنند. بازدهی آن‌ها در زمستان اندکی کمتر است.",
            "texts.plural.name": "شکارگاه‌ها",
            "texts.shortDesc": "بازدهی اندکی کمتر در زمستان",
        },
        "WoodPicker": {
            "texts.name": "اردوگاه چوب‌بری",
            "texts.desc": "رعایای گمارده‌شده را به [Woodcutter02]s تبدیل می‌کند تا برای گرمایش و ساخت‌وساز چوب گردآوری کنند.",
            "texts.plural.name": "اردوگاه‌های چوب‌بری",
        },
        "TradeStore": {
            "texts.name": "بازارگاه",
            "texts.desc": "امکان تجارت با سایر قبایل و جناح‌ها، تولید [Money] و بهبود روابط شما را فراهم می‌کند.",
            "texts.plural.name": "بازارگاه‌ها",
            "texts.shortDesc": "تجارت با سایر جناح‌ها",
        },
        "ExpeditionPort": {
            "texts.name": "بندر دریایی",
            "texts.desc": "[Sailor02]s گمارده‌شده در این ساختمان علاوه بر [Money]، می‌توانند منابع دیگری نیز از سفرهای دریایی خود بیاورند.",
            "texts.plural.name": "بنادر دریایی",
            "texts.shortDesc": "تولید چندین منبع گوناگون",
            "props.noFameDesc": "ملوانان هنگام یورش [Money] و [Lore] غارت می‌کنند. برای بهره‌برداری از راه‌های بزرگ تجاری یک [Lighthouse] بسازید.",
        },
        "QuarryStone": {
            "texts.name": "معدن سنگ",
            "texts.desc": "رعایای گمارده‌شده را به [Miner]s تبدیل می‌کند تا [Stone]، [Iron] یا [Gemstone] استخراج کنند.",
            "texts.plural.name": "معادن سنگ",
            "editor.name": "معدن",
        },
        "BifrostRecruitGiantCamp": {
            "texts.name": "اردوگاه یوتنار (Jötnar)",
            "texts.desc": "جنگجویان یوتنار (Jötnar) را برای پیوستن به ارتش خود استخدام کنید.",
            "texts.plural.name": "اردوگاه‌های قهرمان یوتنار",
        },
        "BifrostRecruitDwarfCamp": {
            "texts.name": "اردوگاه دورف‌ها (Dwarves)",
            "texts.desc": "نیروهای دورف را برای همکاری با شما و جنگیدن در کنار ارتشتان استخدام کنید.",
            "texts.plural.name": "اردوگاه‌های دورف‌ها",
        },
        "BifrostRecruitKoboldCamp": {
            "texts.name": "اردوگاه کوبولدها (Kobolds)",
            "texts.desc": "جنگجویان کوبولد (Kobold) را برای جنگیدن در رکاب خود استخدام کنید.",
            "texts.plural.name": "اردوگاه‌های کوبولدها",
        },
        "BifrostRecruitMyrkalfarCamp": {
            "texts.name": "اردوگاه میرکالفار (Myrkálfar)",
            "texts.desc": "میرکالفار (Myrkálfar) را برای پیوستن به ارتش خود استخدام کنید.",
            "texts.plural.name": "اردوگاه‌های میرکالفار",
        },
        "MuspelheimTower": {
            "texts.name": "برج موسپلهایم (Muspelheim)",
            "texts.desc": "با تیرهای آتشین از این منطقه محافظت می‌کند.",
            "texts.plural.name": "برج‌های دفاعی",
            "upgrades.line0.desc": "حمله و مقاومت برج را به میزان ::percent:: افزایش می‌دهد.",
            "upgrades.line1.desc": "حمله و مقاومت برج را به میزان ::percent:: افزایش می‌دهد.",
        },
        "IdavollTower": {
            "texts.name": "برج ایداوول (Idavoll)",
            "texts.desc": "با تیرهای آذرخش از این منطقه محافظت می‌کند.",
            "texts.plural.name": "برج‌های دفاعی",
            "upgrades.line0.desc": "حمله و مقاومت برج را به میزان ::percent:: افزایش می‌دهد.",
            "upgrades.line1.desc": "حمله و مقاومت برج را به میزان ::percent:: افزایش می‌دهد.",
        },
        "NiflheimTower": {
            "texts.name": "برج نیفلهایم (Niflheim)",
            "texts.desc": "با تیرهای یخی از این منطقه محافظت می‌کند.",
            "texts.plural.name": "برج‌های دفاعی",
            "upgrades.line0.desc": "حمله و مقاومت برج را به میزان ::percent:: افزایش می‌دهد.",
            "upgrades.line1.desc": "حمله و مقاومت برج را به میزان ::percent:: افزایش می‌دهد.",
        },
        "NidavellirTower": {
            "texts.name": "برج نیداولیر (Nidavellir)",
            "texts.desc": "با تیرهای هراس‌آور از این منطقه محافظت می‌کند.",
            "texts.plural.name": "برج‌های دفاعی",
            "upgrades.line0.desc": "حمله و مقاومت برج را به میزان ::percent:: افزایش می‌دهد.",
            "upgrades.line1.desc": "حمله و مقاومت برج را به میزان ::percent:: افزایش می‌دهد.",
        },
        "VanaheimTower": {
            "texts.name": "برج واناهایم (Vanaheim)",
            "texts.desc": "با تیرهای گیج‌کننده از این منطقه محافظت می‌کند.",
            "texts.plural.name": "برج‌های دفاعی",
            "upgrades.line0.desc": "حمله و مقاومت برج را به میزان ::percent:: افزایش می‌دهد.",
            "upgrades.line1.desc": "حمله و مقاومت برج را به میزان ::percent:: افزایش می‌دهد.",
        },
        "MuspelheimBarricade": {
            "texts.name": "سنگر موسپلهایم (Muspelheim)",
            "texts.desc": "ساختمانی دفاعی که آسیب سوزاننده وارد می‌کند.",
            "texts.plural.name": "سنگرها",
        },
        "IdavollBarricade": {
            "texts.name": "سنگر ایداوول (Idavoll)",
            "texts.desc": "ساختمانی دفاعی که آسیب آذرخش فرود می‌آورد.",
            "texts.plural.name": "سنگرها",
        },
        "NiflheimBarricade": {
            "texts.name": "سنگر نیفلهایم (Niflheim)",
            "texts.desc": "ساختمانی دفاعی که دشمنانی را که به آن برخورد می‌کنند منجمد می‌سازد.",
            "texts.plural.name": "سنگرها",
        },
        "NidavellirBarricade": {
            "texts.name": "سنگر نیداولیر (Nidavellir)",
            "texts.desc": "ساختمانی دفاعی که دشمنانی را که به آن برخورد می‌کنند مسموم می‌سازد.",
            "texts.plural.name": "سنگرها",
        },
        "VanaheimBarricade": {
            "texts.name": "سنگر واناهایم (Vanaheim)",
            "texts.desc": "ساختمانی دفاعی که دشمنانی را که به آن برخورد می‌کنند زمین‌گیر می‌کند.",
            "texts.plural.name": "سنگرها",
        },
        "Totem": {
            "texts.name": "تندیس حکاکی‌شده",
            "texts.desc": "این سنگ‌نگاره دلاوری شما را به همه وایکینگ‌های سرزمین نشان می‌دهد!",
            "texts.plural.name": "تندیس‌های حکاکی‌شده",
        },
        "RavenLighthouse": {
            "texts.name": "فانوس دریایی",
            "texts.desc": "از بندرگاهی که به آن متصل است در برابر رویدادهای حمله کراکن (Kraken) محافظت می‌کند.",
            "texts.plural.name": "فانوس‌های دریایی",
            "editor.name": "فانوس دریایی (بندرگاه)",
        },
        "VikingWonder": {
            "texts.name": "شگفتی",
            "texts.desc": "[Wonderland] را تصرف کنید و شگفتی خود را با ::value:: [Stone] بسازید تا شکوه نفوذ خود بر این سرزمین را به همه قبایل نشان دهید.",
            "texts.flavor": "یادمانی برای شکوه مردمان شما.",
            "texts.plural.name": "شگفتی‌ها",
        },
        "VikingLoreWonder": {
            "texts.name": "یادمان خدایان",
            "texts.flavor": "نمادی از دانش و نفوذ قبیله شما.",
            "texts.plural.name": "یادمان‌های خدایان",
        },
        "OwlTitanBase": {
            "texts.name": "بذر نگهبان",
            "texts.desc": "بذر نگهبان را بکارید و منتظر رشد و بیداری آن بمانید. هرچه به مرکز جزیره نزدیک‌تر باشد، به [Lore] کمتری نیاز دارد.",
            "texts.flavor": "باور کنید، نمی‌خواهید پیامدهای این کشت را درو کنید.",
            "texts.plural.name": "بذرهای نگهبان",
        },
        "Fort": {
            "texts.name": "دژ",
            "texts.desc": "دژها به شما امکان استخدام یک [Lord] برای دفاع از منطقه را می‌دهند.",
            "texts.plural.name": "دژها",
            "upgrades.line0.desc": "[Lord] شما می‌تواند به یک منطقه مجاور برود.",
        },
        "WarriorCamp": {
            "texts.name": "اردوگاه قهرمان",
            "texts.desc": "رعایای گمارده‌شده را به [Warrior02]s تبدیل می‌کند که می‌توانند هم‌زمان به چند نیرو ضربه بزنند. سقف [Warband] شما را ::value:: افزایش می‌دهد.",
            "texts.plural.name": "اردوگاه‌های قهرمان",
            "texts.shortDesc": "آموزش قهرمانان نیرومند",
        },
        "ShieldCamp": {
            "texts.name": "اردوگاه پیاده‌نظام",
            "texts.desc": "رعایای گمارده‌شده را به [ShieldBearer02]s دفاعی تبدیل می‌کند. سقف [Warband] شما را ::value:: افزایش می‌دهد.",
            "texts.plural.name": "اردوگاه‌های پیاده‌نظام",
            "texts.shortDesc": "آموزش پیاده‌نظام دفاعی",
        },
        "ArcheryCamp": {
            "texts.name": "اردوگاه کمانداران",
            "texts.desc": "رعایای گمارده‌شده را به [Bowman]s دوربرد تبدیل می‌کند. سقف [Warband] شما را ::value:: افزایش می‌دهد.",
            "texts.plural.name": "اردوگاه‌های کمانداران",
            "texts.shortDesc": "آموزش کمانداران دوربرد",
        },
        "Reliquary": {
            "texts.name": "عتیقه‌خانه",
            "texts.desc": "[Priest]s گمارده‌شده [Faith] می‌پرورانند و می‌توانند عتیقه‌ها را کشف کنند.",
            "texts.plural.name": "عتیقه‌خانه‌ها",
            "texts.shortDesc": "ساخت عتیقه و [Faith] فراوان",
        },
        "CaroWonder": {
            "texts.name": "شگفتی",
            "texts.desc": "[Wonderland] را تصرف کنید و شگفتی خود را با ::value:: [Stone] بسازید تا شکوه نفوذ خود بر این سرزمین را به همه قبایل نشان دهید.",
            "texts.flavor": "یادمانی برای شکوه مردمان شما.",
            "texts.plural.name": "شگفتی‌ها",
        },
        "CaroLoreWonder": {
            "texts.name": "یادمان خداوند",
            "texts.flavor": "نمادی از ارادت و نفوذ قبیله شما.",
            "texts.plural.name": "یادمان‌های خداوند",
        },
        "CatapultDeployed": {
            "texts.name": "منجنیق امپراتوری",
            "texts.desc": "این منجنیق کارولنژی می‌تواند پرتابه‌ها را تا فاصله یک منطقه شلیک کند و به برج‌ها و نیروهای درون محدوده اصابت آسیب برساند.",
        },
        "Crate": {
            "texts.name": "صندوقچه",
            "texts.desc": "یک صندوقچه ساده، شاید چیزهایی داخلش باشد.",
            "franceTexts.name": "تجهیزات ماهیگیری کهنه",
            "franceTexts.desc": "این تجهیزات متروکه زمانی به ماهیگیران اجازه می‌داد جمعیت سن-ژرمن (Saint-Germain) را سیر کنند.",
        },
        "Perch": {
            "texts.name": "نشیمنگاه شاهین",
            "texts.desc": "استراحتگاهی برای نخستین [Hawk] شما.",
        },
        "Drakkar": {
            "texts.name": "دراکار (Drakkar)",
            "texts.plural.name": "دراکارها",
        },
        "Boat": {
            "texts.name": "قایق",
            "texts.plural.name": "قایق‌ها",
        },
        "CarolingianTownHallMilitary": {
            "texts.name": "ارگ",
            "texts.desc": "حداکثر سپاه شما را ۲ واحد و ظرفیت هر اردوگاه را ۱ واحد افزایش می‌دهد. اگر [Happy] به اندازه کافی بالا باشد جمعیت شما را گسترش می‌دهد.",
            "texts.plural.name": "ارگ‌ها",
        },
        "Firecamp": {
            "texts.name": "آتش اردوگاه",
        },
        "TownhallRuin": {
            "texts.name": "تالار شهر متروکه",
            "texts.desc": "این منطقه را تصرف کرده و آن را به یک تالار شهر کامل بازسازی کنید.",
        },
        "EditorTownHallSetup": {
            "texts.name": "[TownHall] --- [CarolingianTownHall]",
            "texts.desc": "جایگاه قرارگیری [TownHall] / [CarolingianTownHall]",
        },
        "CircleStone": {
            "texts.name": "حلقه سنگ‌ها",
            "texts.desc": "روستاییان خود را به‌عنوان [RuneMaster]s بگمارید. همه [!RuneMaster]s در این منطقه ::percent:: [Lore] بیشتری تولید می‌کنند.",
            "texts.flavor": "هشدار لو رفتن داستان: اودین (Odin) می‌میرد.",
            "texts.plural.name": "حلقه‌های سنگ",
            "texts.caroAdditionalDesc": "[Peon]s خود را به‌عنوان [Priest]s بگمارید. همه [!Priest]s در این منطقه ::percent:: [Faith] بیشتری تولید می‌کنند.",
            "franceTexts.name": "سنگ‌های کارناک (Carnac)",
            "franceTexts.desc": "در حالی که قبایل شمالی این سنگ‌های کهن را مطالعه می‌کنند، پادشاهی‌های جنوبی پیرامون آن‌ها بناهای مذهبی می‌سازند که تولید کارگران [Faith] و [Money] را به میزان ::percent1:: تقویت می‌کند.",
            "franceTexts.plural.name": "سنگ‌های کارناک (Carnac)",
            "franceTexts.flavor": "می‌شد با این سنگ‌ها قلعه و روستا ساخت، اما تصمیم گرفتند این شلوغی را درست کنند. چقدر مدرن.",
        },
        "Stones": {
            "texts.name": "رگه سنگ",
            "texts.desc": "می‌توانید برای استخراج [Stone] اینجا معدن بسازید.",
            "texts.plural.name": "رگه‌های سنگ",
        },
        "Wreck": {
            "texts.name": "لاشه کشتی",
            "texts.plural.name": "لاشه‌های کشتی",
        },
        "Empty": {
            "texts.name": "دشت",
            "texts.desc": "این منطقه خالی است.",
            "texts.plural.name": "دشت‌ها",
        },
        "DraculaSpawn": {
            "texts.name": "قلمرو ارل‌کینگ (Erlking)",
            "texts.desc": "با مسئولیت خودتان وارد شوید. هیچ‌کس هرگز بازنگشته تا بگوید در اینجا چه چیزی زندگی می‌کند.",
            "texts.plural.name": "قلمروهای ارل‌کینگ",
        },
        "Oasis": {
            "texts.name": "واحه",
            "texts.desc": "واحه‌ای در میانه بیابان ایداوول (Idavoll). سرشار از منابع و آکنده از نیرویی اسرارآمیز که کارایی نیروهای شاغل در آن را افزایش می‌دهد.",
            "texts.plural.name": "واحه‌ها",
        },
        "LavaTile": {
            "texts.name": "فوران گدازه",
            "texts.plural.name": "فوران‌های گدازه",
        },
        "IronDeposit": {
            "texts.name": "رگه آهن",
            "texts.desc": "می‌توانید برای استخراج سنگ [Iron] اینجا معدن آهن بسازید.",
            "texts.plural.name": "رگه‌های آهن",
        },
        "RimeSteelDeposit": {
            "texts.name": "رگه فولاد یخی",
            "texts.desc": "می‌توانید برای استخراج سنگ [RimeSteel] اینجا معدن بسازید.",
            "texts.flavor": "فلزی اسرارآمیز که تنها در سردترین محیط‌ها یافت می‌شود. گفته می‌شود تنها ماده‌ای است که می‌تواند پوسته [IceWorm] را بشکافد.",
            "texts.plural.name": "رگه‌های فولاد یخی",
        },
        "GemstoneDeposit": {
            "texts.name": "رگه گوهرسنگ",
            "texts.desc": "می‌توانید برای استخراج [Gemstone]s اینجا [Mine] بسازید.",
            "texts.plural.name": "رگه‌های گوهرسنگ",
        },
        "GoldDeposit": {
            "texts.name": "رگه طلا",
            "texts.desc": "می‌توانید برای استخراج [Money] اینجا [Mine] بسازید.",
            "texts.plural.name": "رگه‌های طلا",
        },
        "HybridDeposit": {
            "texts.name": "رگه ترکیبی",
            "texts.desc": "می‌توانید برای استخراج [Stone] و [Iron] اینجا [Mine] بسازید.",
            "texts.plural.name": "رگه‌های ترکیبی",
        },
        "Rockfall": {
            "texts.name": "ریزش سنگ",
            "texts.desc": "هر [Rockfall] تا زمان استخراج آن، تعداد جایگاه‌های قابل استفاده در منطقه را کاهش می‌دهد.",
            "texts.plural.name": "ریزش‌های سنگ",
        },
        "OblivionSpawner": {
            "texts.name": "دروازه نابودی (Oblivion Gate)",
            "texts.desc": "دشمنان نامیرا تا زمان بسته شدن این سرچشمه شر از آن بیرون می‌آیند.",
            "texts.plural.name": "دروازه‌های نابودی",
        },
        "Lake": {
            "texts.name": "دریاچه",
            "texts.desc": "مکانی عالی برای ماهیگیری.",
            "texts.plural.name": "دریاچه‌ها",
        },
        "DeerSpawner": {
            "texts.name": "آهو",
            "texts.desc": "این منطقه پر از آهوست و مکانی عالی برای شکار به شمار می‌رود.",
            "texts.plural.name": "آهوها",
        },
        "GiantCamp": {
            "texts.name": "لانه یوتنار (Jötunn Lair)",
            "texts.desc": "[GiantFaction]s این لانه‌ها را از استخوان و سنگ می‌سازند.",
            "texts.plural.name": "لانه‌های یوتنار",
            "franceTexts.name": "دهکده گایانت (Gayant)",
            "franceTexts.plural.name": "دهکده‌های گایانت",
        },
        "GiantSpawner": {
            "texts.name": "زایشگاه یوتنار (Jötunn)",
            "texts.plural.name": "زایشگاه‌های یوتنار",
        },
        "MyrkalfarFirecamp": {
            "texts.name": "آتش اردوگاه میرکالف (Myrkálf)",
            "texts.plural.name": "آتش‌های اردوگاه میرکالف",
            "franceTexts.name": "آتش اردوگاه الب (Elbe)",
            "franceTexts.plural.name": "آتش‌های اردوگاه الب",
        },
        "LightalfarFirecamp": {
            "texts.name": "آتش اردوگاه یوسالف (Ljósálf)",
            "texts.desc": "[LightalfarFaction]s اگر سودی در آن ببینند با بیگانگان تجارت می‌کنند، اما همواره منافع خود را در اولویت قرار می‌دهند.",
            "texts.plural.name": "آتش‌های اردوگاه یوسالف",
            "franceTexts.name": "آتش اردوگاه الب (Elbe)",
            "franceTexts.plural.name": "آتش‌های اردوگاه الب",
        },
        "MyrkalfarHouse": {
            "texts.name": "اردوگاه میرکالف (Myrkálf)",
            "texts.desc": "این خانه‌های ابتدایی برای [MyrkalfarFaction]s هم پناهگاه و هم پایگاه اعزام یورش هستند.",
            "texts.plural.name": "اردوگاه‌های میرکالف",
            "franceTexts.name": "لانه الب‌ها (Elbes)",
            "franceTexts.desc": "هیچ انسان زنده‌ای هرگز درون این خانه‌های شکیل را ندیده... و هیچ‌کس هم هرگز آرزوی دیدنش را نداشته است.",
            "franceTexts.plural.name": "لانه‌های الب‌ها",
        },
        "LightalfarHouse": {
            "texts.name": "اردوگاه یوسالف (Ljósálf)",
            "texts.desc": "[LightalfarFaction]s از این چادرهای ساده به‌عنوان سرپناهی در برابر گرمای بیابان استفاده می‌کنند.",
            "texts.plural.name": "اردوگاه‌های یوسالف",
            "franceTexts.name": "لانه الب‌ها (Elbes)",
            "franceTexts.desc": "هیچ انسان زنده‌ای هرگز درون این خانه‌های شکیل را ندیده... و هیچ‌کس هم هرگز آرزوی دیدنش را نداشته است.",
            "franceTexts.plural.name": "لانه‌های الب‌ها",
        },
        "MyrkalfarSpawner": {
            "texts.name": "زایشگاه میرکالف (Myrkálf)",
            "texts.plural.name": "زایشگاه‌های میرکالف",
        },
        "LightalfarSpawner": {
            "texts.name": "زایشگاه یوسالف (Ljósálf)",
            "texts.plural.name": "زایشگاه‌های یوسالف",
        },
        "KoboldHouse": {
            "texts.name": "اردوگاه کوبولد (Kobold)",
            "texts.desc": "چه کسی می‌داند چند [KoboldFaction]s در این خانه‌ها زندگی می‌کنند؟",
            "texts.plural.name": "اردوگاه‌های کوبولد",
            "franceTexts.name": "کلبه فارفاده (Farfadet)",
            "franceTexts.desc": "در زبان [KoboldFaction] واژه‌ای برای بهداشت وجود ندارد. اما برای نظم واژه‌ای هست که «آشوب» تلفظ می‌شود.",
            "franceTexts.plural.name": "کلبه‌های فارفاده",
        },
        "KoboldFirecamp": {
            "texts.name": "آتش اردوگاه کوبولد (Kobold)",
            "texts.plural.name": "آتش‌های اردوگاه کوبولد",
            "franceTexts.name": "آتش اردوگاه فارفاده (Farfadet)",
            "franceTexts.desc": "[KoboldFaction]s همه‌چیز می‌خورند، اما تا وقتی روی این آتش باز بریان نشده باشد به آن دست نمی‌زنند.",
            "franceTexts.plural.name": "آتش‌های اردوگاه فارفاده",
        },
        "KoboldSpawner": {
            "texts.name": "زایشگاه کوبولد (Kobold)",
            "texts.plural.name": "زایشگاه‌های کوبولد",
        },
        "DwarfHouse": {
            "texts.name": "غار دورف‌ها (Dwarven Grotto)",
            "texts.desc": "دورف‌ها (Dwarves) معمولاً در اصناف سازمان‌دهی می‌شوند و برای آن به معدن‌کاری و آهنگری می‌پردازند.",
            "texts.plural.name": "غارهای دورف‌ها",
            "franceTexts.name": "غار گنوم‌ها (Gnomes)",
            "franceTexts.desc": "[DwarfFaction]s ثروت‌ها را از دل زمین بیرون می‌کشند، اما دوباره همان‌ها را زیر زمین پنهان می‌کنند. هیچ منطقی ندارد.",
            "franceTexts.plural.name": "غارهای گنوم‌ها",
        },
        "DwarfFoeSpawner": {
            "texts.name": "سکونتگاه طردشدگان",
            "texts.desc": "دورف‌های طردشده این سکونتگاه موقت را ساخته‌اند تا مکانی تازه برای خانه شدن بیابند.",
            "texts.plural.name": "سکونتگاه‌های طردشدگان",
        },
        "DwarfSpawner": {
            "texts.name": "زایشگاه دورف‌ها (Dwarf)",
            "texts.plural.name": "زایشگاه‌های دورف‌ها",
        },
        "GayantCamp": {
            "texts.name": "سنگ‌افراشت‌های گایانت (Gayant)",
            "texts.desc": "با وجود پوشاک و فرهنگ ظریفشان، گایانت‌ها (Gayants) در محوطه‌سازی همچنان پایبند شیوه‌های کهن‌اند.",
            "texts.plural.name": "سنگ‌افراشت‌های گایانت",
        },
        "GayantSpawner": {
            "texts.name": "زایشگاه گایانت (Gayant)",
            "texts.plural.name": "زایشگاه‌های گایانت",
        },
        "MarmennillCove": {
            "texts.name": "خلیج مارمنیل (Marmennill)",
            "texts.desc": "گرچه برخی پس از رویارویی با این موجودات دریایی زنده مانده‌اند تا داستانش را بگویند، بسیاری دیگر با کشتی‌هایشان در این آب‌های متلاطم ناپدید شده‌اند. در رفتار با آن‌ها محتاط باشید.",
            "texts.plural.name": "خلیج‌های مارمنیل",
        },
        "MarmennillSpawner": {
            "texts.name": "زایشگاه مارمنیل (Marmennill)",
            "texts.plural.name": "زایشگاه‌های مارمنیل",
        },
        "DraugrPortal": {
            "texts.name": "دروازه درائوگر (Draugr)",
            "texts.desc": "[Death]s به‌زودی از این دروازه سرازیر می‌شوند. باید آماده شویم!",
            "texts.plural.name": "دروازه‌های درائوگر",
        },
        "Vegvisir": {
            "texts.name": "وگویسیر (Vegvisir)",
            "texts.desc": "سرعت ساخت‌وساز، تعمیر و آهنگری را به میزان ::percent:: افزایش می‌دهد.",
            "texts.plural.name": "وگویسیرها",
        },
        "ThorWrath": {
            "texts.name": "خشم ثور (Thor's Wrath)",
            "texts.desc": "مکانی کهن و پرقدرت. به نیروهای نظامی +::percent:: پاداش حمله می‌دهد.",
            "texts.flavor": "ایست! وقت چکش است!",
            "texts.plural.name": "خشم‌های ثور",
        },
        "Geyser": {
            "texts.name": "آبفشان",
            "texts.desc": "منطقه‌ای گرم و دلپذیر. در صورت تصرف، +::value::[Happy] می‌دهد و مصرف [Wood] در زمستان را ::inv_percent1:: کاهش می‌دهد.",
            "texts.plural.name": "آبفشان‌ها",
        },
        "AncientGraveyard": {
            "texts.name": "گورستان کهن",
            "texts.desc": "می‌توانید [RuneMaster]s را برای مطالعه این آرامگاه‌ها بفرستید و شاید متحدانی غیرمنتظره بیابید.",
            "texts.flavor": "برای چشمان کارآزموده آشکار است که در اینجا سِیدر (Seidr)، جادویی کهن که فریا (Freyja) به آسیر (Æsir) آموخت، به کار رفته است.",
            "texts.plural.name": "گورستان‌های کهن",
            "texts.caroAdditionalDesc": "می‌توانید [Priest]s را برای مطالعه این آرامگاه‌ها بفرستید و شاید متحدانی غیرمنتظره بیابید.",
        },
        "IceWall": {
            "texts.name": "دیوار یخی",
            "texts.plural.name": "دیوارهای یخی",
        },
        "BrokenHouse": {
            "texts.name": "خانه آسیب‌دیده",
            "texts.desc": "این منطقه را تصرف کرده و با [::unit::]s خود خانه را بگردید تا [Money] و [Wood] بیابید.",
            "texts.plural.name": "خانه‌های آسیب‌دیده",
        },
        "AsgardRunestone": {
            "texts.name": "سنگ رون آسگارد (Asgard)",
            "texts.plural.name": "سنگ‌های رون آسگارد",
        },
        "HiddenBifrost": {
            "texts.name": "بایفراست (Bifröst)",
            "texts.desc": "اکنون که آن را یافته‌اید، باید وانیرهای (Vanir) نگهبانش را شکست دهید و برای گریز آن را کاوش کنید.",
            "texts.plural.name": "بایفراست",
        },
        "Anvil": {
            "texts.name": "سندان خدایان (Anvil of Gods)",
            "texts.desc": "روستاییان خود را به‌عنوان [Smith]s بگمارید. امکان ساخت شمشیر اودین (Sword of Odin) را می‌دهد.",
            "texts.plural.name": "سندان‌های خدایان",
        },
        "MuspelheimAnvil": {
            "texts.name": "سندان خدایان (Anvil of Gods)",
            "texts.desc": "آهنگران را برای ساخت ارتقاهای قدرتمند بگمارید.",
            "texts.plural.name": "سندان‌های خدایان",
        },
        "Muspell": {
            "texts.name": "دروازه موسپل (Muspell)",
            "texts.desc": "این دروازه نورثگارد (Northgard) را به موسپلهایم (Muspelheim)، قلمرو آتش، پیوند می‌دهد. تا زمانی که کسی جرئت مهروموم کردنش را نداشته باشد [GiantFire]s از اینجا پدیدار می‌شوند.",
            "texts.flavor": "موسپلهایم (Muspelheim) جنوبی‌ترین جهان از نه جهانی است که درخت جهان ایگدراسیل (Yggdrasil) نگه می‌دارد.",
            "texts.plural.name": "دروازه‌های موسپل",
        },
        "MuspellConquest": {
            "texts.name": "دروازه موسپل (Muspell)",
            "texts.desc": "این دروازه نورثگارد (Northgard) را به موسپلهایم (Muspelheim)، قلمرو آتش، پیوند می‌دهد. [GiantFire]s تا ابد از اینجا پدیدار می‌شوند.",
            "texts.flavor": "موسپلهایم (Muspelheim) جنوبی‌ترین جهان از نه جهانی است که درخت جهان ایگدراسیل (Yggdrasil) نگه می‌دارد.",
            "texts.plural.name": "دروازه‌های موسپل",
        },
        "MuspelheimReinforcement": {
            "texts.name": "دروازه پشتیبانی موسپلهایم (Muspelheim)",
            "texts.desc": "وانیرها (Vanir) دروازه‌ای از موسپلهایم (Muspelheim) گشودند تا متحدانشان را به نبرد فرابخوانند.",
            "texts.plural.name": "دروازه‌های پشتیبانی موسپلهایم",
        },
        "NiflheimReinforcement": {
            "texts.name": "دروازه پشتیبانی نیفلهایم (Niflheim)",
            "texts.desc": "وانیرها (Vanir) دروازه‌ای از نیفلهایم (Niflheim) گشودند تا مردگان را در کنار خود بازگردانند.",
            "texts.plural.name": "دروازه‌های پشتیبانی نیفلهایم",
        },
        "IdavollReinforcement": {
            "texts.name": "دروازه پشتیبانی ایداوول (Idavoll)",
            "texts.desc": "وانیرها (Vanir) دروازه‌ای از ایداوول (Idavoll) گشودند تا ساکنانش به آن‌ها در نبرد بپیوندند.",
            "texts.plural.name": "دروازه‌های پشتیبانی ایداوول",
        },
        "NidavellirReinforcement": {
            "texts.name": "دروازه پشتیبانی نیداولیر (Nidavellir)",
            "texts.desc": "وانیرها (Vanir) دروازه‌ای از نیداولیر (Nidavellir) گشودند تا جنگجویان دورف و گولم‌ها را به خدمت بگیرند.",
            "texts.plural.name": "دروازه‌های پشتیبانی نیداولیر",
        },
        "VanaheimReinforcement": {
            "texts.name": "دروازه پشتیبانی واناهایم (Vanaheim)",
            "texts.desc": "وانیرها (Vanir) دروازه‌ای از سرزمین مادری خود برای یورش به سایر قلمروها گشودند.",
            "texts.plural.name": "دروازه‌های پشتیبانی واناهایم",
        },
        "Niflheim": {
            "texts.name": "دروازه نیفلهایم (Niflheim)",
            "texts.desc": "این دروازه ارتش‌هایی از جنگجویان یخ‌زده را احضار می‌کند. راهی برای متوقف کردنشان نیست؛ تنها باید زنده بمانید.",
            "texts.plural.name": "دروازه‌های نیفلهایم",
        },
        "Vanaheim": {
            "texts.name": "دروازه واناهایم (Vanaheim)",
            "texts.desc": "وحشی‌ترین جانوران از این دروازه بیرون می‌آیند. پیش از آنکه محاصره شوید آن را ببندید.",
            "texts.plural.name": "دروازه‌های واناهایم",
        },
        "IceWormDen": {
            "texts.name": "لانه کرم یخی",
            "texts.desc": "یک [IceWorm] می‌تواند از اینجا بیرون بیاید.",
            "texts.plural.name": "لانه‌های کرم یخی",
        },
        "SandwormDen": {
            "texts.name": "لانه گرافویتنیر (Grafvitnir)",
            "texts.plural.name": "لانه‌های گرافویتنیر",
        },
        "PillarOfGod": {
            "texts.name": "ستون شکوه",
            "texts.desc": "یک روستایی را به‌عنوان [Scholar] بگمارید تا [Fame] تولید کند.",
            "texts.plural.name": "ستون‌های شکوه",
        },
        "NidavellirBeacon": {
            "texts.name": "مشعل نور",
            "texts.desc": "خنیاگران باور دارند این‌ها بقایای نشانه‌هایی‌اند که مسافران کهن قلمروها برای گم نشدن به کار می‌بردند.",
            "texts.flavor": "برخی معتقدند نام اصلی آن «تونام» (Tönamm) بوده است.",
            "texts.plural.name": "مشعل‌های نور",
        },
        "FountainHealth": {
            "texts.name": "اورداربرون (Urdarbrunn)",
            "texts.desc": "پاداش ::percent:: در [Healing] به همه درمانگران شما می‌دهد و امکان استفاده از توانایی [Cleanse] را فراهم می‌کند.",
            "texts.plural.name": "اورداربرون",
        },
        "TallGrass": {
            "texts.name": "لاندویدی (Landvidi)",
            "texts.desc": "در علفزار بلند گم نشوید. همه نیروهای درون آن [Invisibility] می‌گیرند و از بیرون قابل شناسایی نیستند.",
            "texts.plural.name": "لاندویدی‌ها",
            "franceTexts.name": "علفزار بلند",
            "franceTexts.desc": "همه نیروهای درون آن [Invisibility] می‌گیرند و از بیرون قابل شناسایی نیستند.",
            "franceTexts.plural.name": "علفزارهای بلند",
        },
        "HidingGrass": {
            "texts.name": "علفزار بلند",
            "texts.desc": "توده‌ای انبوه از علف، عالی برای پنهان شدن از گشتی‌های مزاحم.",
            "texts.plural.name": "علفزارهای بلند",
            "franceTexts.name": "علفزار بلند",
            "franceTexts.desc": "توده‌ای انبوه از علف، عالی برای پنهان شدن از گشتی‌های مزاحم.",
            "franceTexts.plural.name": "علفزارهای بلند",
            "editor.name": "علفزار بلند بخش داستانی",
        },
        "PoisonousSwamp": {
            "texts.name": "باتلاق سمی",
            "texts.desc": "گازی سمی پخش می‌کند که به هرچه از آن می‌گذرد آسیب زده و سرعتش را کم می‌کند.",
            "texts.plural.name": "باتلاق‌های سمی",
        },
        "BrambleField": {
            "texts.name": "ناستروند (Naströnd)",
            "texts.desc": "خارهای انبوه مانع عبور هر موجودی جز چابک‌ترین انسان‌ها می‌شوند. یک [::unit::] می‌تواند آن‌ها را پاکسازی کند و پس از آن مقداری [Wood] به دست می‌آید.",
            "texts.plural.name": "ناستروندها",
            "franceTexts.name": "خارستان ابویوز (Roncier des aboyeuses)",
            "franceTexts.plural.name": "خارستان‌های ابویوز",
            "franceTexts.flavor": "می‌گویند این خارستان می‌تواند بینایی را به نابینایان بازگرداند. آنچه مسلم است این است که خارهای تیزش به‌راحتی بینایی را پس می‌گیرند.",
        },
        "BrambleFieldCampaign": {
            "texts.name": "ناستروند (Naströnd)",
            "texts.desc": "خارهای انبوه مانع عبور هر موجودی جز چابک‌ترین انسان‌ها می‌شوند.",
            "texts.plural.name": "ناستروندها",
            "editor.name": "ناستروند بخش داستانی",
        },
        "Beach": {
            "texts.name": "ساحل",
            "texts.plural.name": "سواحل",
        },
        "CeremonialBonfire": {
            "texts.name": "آتش آیینی",
            "texts.flavor": "بوی سوختن شیره درخت کاج ویژگی بارز این رویداد است.",
            "texts.plural.name": "آتش‌های آیینی",
            "franceTexts.name": "آتش سن-ژان (Saint John's Nied Fyr)",
            "franceTexts.desc": "با فرارسیدن انقلاب تابستانی، آتش نید فیر (Nied Fyr) افروخته می‌شود. همه می‌توانند با فرستادن [Wood] در ساخت آن سهیم شوند!",
            "franceTexts.plural.name": "آتش‌های سن-ژان",
            "franceTexts.flavor": "اگر نام یک قدیس رویش باشد دیگر کفرآمیز محسوب نمی‌شود.",
        },
        "SpiderDen": {
            "texts.name": "لانه عنکبوت",
            "texts.desc": "تا زمانی که این منطقه را تصرف نکنید، [Spider]s در آن پدیدار می‌شوند.",
            "texts.flavor": "احتمالاً بهتر است به این تخم‌ها دست نزنید.",
            "texts.plural.name": "لانه‌های عنکبوت",
        },
        "Barricade": {
            "texts.name": "سنگر",
            "texts.desc": "ساختمانی دفاعی که در امتداد مرز میخ کار می‌گذارد تا به همه نیروهای دشمن واردشده آسیب برساند.",
            "texts.plural.name": "سنگرها",
        },
        "FenrirStage": {
            "texts.name": "زنجیرهای فنریر (Fenrir)",
        },
        "DraculaPyre": {
            "texts.name": "آتشگاه فاسد",
            "texts.desc": "سرچشمه قدرت ارل‌کینگ (Erlking). قرن‌هاست قهرمانان شکست‌خورده‌ای را که کوشیدند او را بکشند بلعیده است. اگر مراقب نباشید، به‌زودی به آن‌ها می‌پیوندید.",
            "texts.plural.name": "آتشگاه‌های فاسد",
        },
        "NiflheimPortal": {
            "texts.name": "دروازه نیفلهایم (Niflheim)",
            "texts.desc": "این دروازه به دروازه‌ای دیگر در نقطه‌ای از قلمرو متصل است. اگر هر دو کشف شده باشند، نیروهای نظامی و کاوشگران می‌توانند از آن بگذرند؛ و اگر هر دو تصرف شده باشند، حتی غیرنظامیان نیز می‌توانند از آن عبور کنند.",
            "texts.plural.name": "دروازه‌های نیفلهایم",
        },
        "BossArena": {
            "texts.name": "میدان نبرد گولویگ (Gullveig)",
            "texts.desc": "اگر جرئتش را دارید وارد شوید...",
            "texts.plural.name": "میدان نبرد گولویگ",
        },
        "SacredStoneEco": {
            "texts.name": "سنگ فریر (Freyr)",
            "texts.plural.name": "سنگ‌های فریر",
        },
        "SacredStoneFame": {
            "texts.name": "سنگ اسکیالدما (Skjaldmö)",
            "texts.plural.name": "سنگ‌های اسکیالدما",
        },
        "SacredStoneLore": {
            "texts.name": "سنگ میمیر (Mímir)",
            "texts.plural.name": "سنگ‌های میمیر",
        },
        "SacredStoneMilitary": {
            "texts.name": "سنگ تیر (Tyr)",
            "texts.plural.name": "سنگ‌های تیر",
        },
        "MainCastle": {
            "texts.name": "دژ اصلی",
            "texts.desc": "این دژ هنگام حملات با سرسختی از خود دفاع می‌کند و برج‌وباروهای پیرامونش دفاع آن را تقویت کرده و مهاجمان را عقب می‌رانند.",
        },
        "SideCastle": {
            "texts.name": "برج‌وباروها",
            "texts.desc": "برج‌وباروها سرسختانه از دژ اصلی دفاع می‌کنند و هم‌زمان با یورش‌های بی‌امان نبرد را به سرزمین بازیکن می‌کشانند.",
        },
        "Meteor": {
            "texts.name": "سنگ گداخته",
            "texts.desc": "درخششی غیرطبیعی این سنگ را فراگرفته است. هرچه زودتر آن را استخراج کنید وگرنه با جادوی درونش روبه‌رو می‌شوید!",
            "texts.plural.name": "سنگ‌های گداخته",
        },
        "RimesteelMeteor": {
            "texts.name": "شهاب‌سنگ فولاد یخی",
            "texts.desc": "درخشش فلزی غیرطبیعی از این سنگ ساطع می‌شود. هرچه زودتر آن را استخراج کنید وگرنه با پیامدهایش روبه‌رو می‌شوید!",
            "texts.plural.name": "شهاب‌سنگ‌های فولاد یخی",
        },
        "IronMeteor": {
            "texts.name": "شهاب‌سنگ آهن",
            "texts.desc": "درخشش فلزی غیرطبیعی از این سنگ ساطع می‌شود. هرچه زودتر آن را استخراج کنید وگرنه با پیامدهایش روبه‌رو می‌شوید!",
            "texts.plural.name": "شهاب‌سنگ‌های آهن",
        },
        "VedrfolnirCrash": {
            "texts.name": "سقوط ودرفولنیر (Vedrfolnir)",
            "texts.plural.name": "سقوط‌های ودرفولنیر",
        },
        "Snowman": {
            "texts.name": "آدم‌برفی",
            "texts.desc": "آدم‌برفی ماندگار، به لطف آب‌وهوای «دلپذیر» نورثگارد (Northgard).",
            "texts.flavor": "می‌خوای یه آدم‌برفی بسازیم؟",
            "texts.plural.name": "آدم‌برفی‌ها",
        },
        "Scarecrow": {
            "texts.name": "مترسک",
            "texts.desc": "پیکره‌ای شبه‌انسانی ساخته از چوب و کهنه‌پارچه. آن‌قدر مشکوک که همه پرندگان را دور نگه می‌دارد.",
            "texts.plural.name": "مترسک‌ها",
        },
        "Carcass": {
            "texts.name": "لاشه ::animal::",
            "texts.desc": "یک [PackBrawler] یا برزرکر را برای جذب این روح و کسب [MilitaryXP] بگمارید.",
            "texts.plural.name": "لاشه‌های ::animal::",
        },
        "Yggdrasil": {
            "texts.name": "ایگدراسیل (Yggdrasil)",
            "texts.desc": "درخت جهان مورد تهدید نیروهای شر قرار گرفته است.",
            "texts.plural.name": "ایگدراسیل",
        },
        "WyvernDen": {
            "texts.name": "لانه وایورن (Wyvern)",
            "texts.desc": "با وایورن (Wyvern) بجنگید تا مقدار زیادی [Fame] و [MilitaryXP] به دست آورید.",
            "texts.flavor": "تا زمانی که وایورن (Wyvern) خوابیده همه‌چیز تحت کنترل است...",
            "texts.plural.name": "لانه‌های وایورن",
            "franceTexts.name": "تندیس‌گاه وویور (Vouivre)",
            "franceTexts.plural.name": "تندیس‌گاه‌های وویور",
            "franceTexts.flavor": "آیا کسی عامدانه [Wyvern] را اینجا گذاشته؟ یا این جانور خودش جایگاه کس دیگری را تصاحب کرده است؟",
        },
        "Helheim": {
            "texts.name": "دروازه هلهایم (Helheim)",
            "texts.plural.name": "دروازه‌های هلهایم",
            "franceTexts.name": "یون الز (Yeun Elez)",
            "franceTexts.plural.name": "یون الز",
            "franceTexts.flavor": "باور بر این است که آنکو (Ankou)، دروگر ارواح فانی، از این دروازه برای رفت‌وآمد کاری خود استفاده می‌کند.",
        },
        "ValhallaGate": {
            "texts.name": "آستانه والهالا (Valhalla)",
            "texts.desc": "دروازه‌ای که فانیان را به قهرمان، نجواها را به اسطوره، داستان‌ها را به افسانه و پیمان‌ها را به پیشگویی بدل می‌کند...",
            "texts.plural.name": "آستانه‌های والهالا",
        },
        "MagmaFlow": {
            "texts.name": "جریان گدازه",
            "texts.desc": "از گدازه مذاب این منطقه می‌توان برای ساخت سلاح‌های بسیار قدرتمند استفاده کرد.",
            "texts.plural.name": "جریان‌های گدازه",
        },
        "Volcano": {
            "texts.name": "آتشفشان",
            "texts.desc": "آتشفشانی فعال و خطرناک. مراقب [Meteor]s در حال پرواز باشید!",
            "texts.plural.name": "آتشفشان‌ها",
        },
        "IceThrone": {
            "texts.name": "مُهر والهالا (Seal of Valhalla)",
            "texts.desc": "[LichKing] با کنترل این مُهر مانع رفتن ارواح به والهالا (Valhalla) شده و آن‌ها را به‌صورت درائوگر (Draugar) بازمی‌گرداند.",
            "texts.plural.name": "مُهرهای والهالا",
        },
        "FountainBarenton": {
            "texts.name": "چشمه بارنتون (Barenton)",
            "texts.desc": "کنترل رویدادها و بلایای بعدی که بر سرزمین فرود می‌آیند را به شما می‌دهد.",
            "texts.flavor": "برخی باور دارند آب آن جنون را درمان می‌کند؛ دیگران می‌گویند باعث جنون می‌شود. بی‌تردید به دیدگاه بستگی دارد.",
        },
        "Arena": {
            "texts.name": "میدان نبرد",
            "texts.desc": "هر سال نیرومندترین جنگجویان در این میدان گرد می‌آیند تا تنها یکی باقی بماند.",
        },
        "BabyWyvernDen": {
            "texts.name": "آشیانه وایورن (Wyvern)",
            "texts.desc": "آشیانه‌ای متروکه که هنوز تخم‌هایی درونش هست. چه کسی می‌داند چه چیزی از آن بیرون خواهد آمد؟",
            "texts.flavor": "اگر به آتش زدنشان فکر می‌کنید، اصلاً پیشنهاد نمی‌کنم.",
            "texts.plural.name": "آشیانه‌های وایورن",
        },
        "WoundedBeastSpawn": {
            "texts.name": "محل سقوط پیام‌آور خدایان",
        },
        "Wonderland": {
            "texts.name": "سرزمین مقدس",
            "texts.desc": "[Wonderland] را تصرف کنید و شگفتی خود را با ::value:: [Stone] بسازید تا شکوه نفوذ خود بر این سرزمین را به همه قبایل نشان دهید.",
        },
        "KoboldKing": {
            "texts.name": "تخت پادشاه کوبولد (Kobold)",
            "texts.desc": "دوستی رایگان نیست… اما قابل خریدن است.",
            "texts.flavor": "در اعماق زمین، رعایای آبی‌پوش پادشاه کوبولد در تالار پرهیاهوی خود گرد می‌آیند. کوچک‌جثه اما تیزهوش؛ اتحاد و زیرکی آن‌ها نیرویی شگفت‌انگیز می‌آفریند.",
        },
        "FafnirDen": {
            "texts.name": "لانه ففنیر (Fafnir)",
            "texts.desc": "ففنیر (Fafnir)، اژدهای سیاه، از کوهی از طلا پاسداری می‌کند. او خراج می‌خواهد؛ نادیده‌اش بگیرید تا تالار شهرتان در خشم آتشینش بسوزد.",
        },
        "TownHallGoat": {
            "texts.name": "هیدرون (Heidrun)",
            "texts.plural.name": "هیدرون‌ها",
        },
        "TownHallStag": {
            "texts.name": "ایکتیرنیر (Eikthyrnir)",
            "texts.plural.name": "ایکتیرنیرها",
        },
        "TownHallWolf": {
            "texts.name": "فنریر (Fenrir)",
            "texts.plural.name": "فنریرها",
        },
        "TownHallBear": {
            "texts.name": "بیارکی (Bjarki)",
            "texts.plural.name": "بیارکی‌ها",
        },
        "TownHallRaven": {
            "texts.name": "هوگین و مونین (Huginn & Muninn)",
            "texts.plural.name": "هوگین و مونین‌ها",
        },
        "TownHallBoar": {
            "texts.name": "اسلیدروگتانی (Slidrugtanni)",
            "texts.plural.name": "اسلیدروگتانی‌ها",
        },
        "TownHallSnake": {
            "texts.name": "سوافنیر (Sváfnir)",
            "texts.plural.name": "سوافنیرها",
        },
        "TownHallSquirrel": {
            "texts.name": "راتاتوسکر (Ratatoskr)",
            "texts.plural.name": "راتاتوسکرها",
        },
        "TownHallDragon": {
            "texts.name": "نیدهوگ (Nidhogg)",
            "texts.plural.name": "نیدهوگ‌ها",
        },
        "TownHallHorse": {
            "texts.name": "سوادیلفاری (Svadilfari)",
            "texts.plural.name": "سوادیلفاری‌ها",
        },
        "TownHallOx": {
            "texts.name": "هیمین‌بریوتیر (Himminbrjotir)",
            "texts.plural.name": "هیمین‌بریوتیرها",
        },
        "TownHallKraken": {
            "texts.name": "لینگباکر (Lyngbakr)",
            "texts.plural.name": "لینگباکرها",
        },
        "TownHallLynx": {
            "texts.name": "بروندر و کائلین (Brundr & Kaelinn)",
            "texts.plural.name": "بروندر و کائلین‌ها",
        },
        "TownHallRat": {
            "texts.name": "دودسواگر (Dodsvagr)",
            "texts.plural.name": "دودسواگرها",
        },
        "TownHallEagle": {
            "texts.name": "هرسولگ (Hræsvelg)",
            "texts.plural.name": "هرسولگ",
        },
        "TownHallLion": {
            "texts.name": "نوستریا (Neustria)",
            "texts.plural.name": "نوستریا",
        },
        "TownHallStoat": {
            "texts.name": "کرنو (Kernev)",
            "texts.plural.name": "کرنو",
        },
        "TownHallOwl": {
            "texts.name": "وُردر (Vördr)",
            "texts.plural.name": "وُردر",
        },
        "TownHallPack": {
            "texts.name": "گارم (Garm)",
            "texts.plural.name": "گارم",
        },
        "TownHallTurtle": {
            "texts.name": "هافگوفا (Hafgufa)",
            "texts.plural.name": "هافگوفا",
        },
        "TownHallHippogriff": {
            "texts.name": "گارداریکی (Gardariki)",
            "texts.plural.name": "گارداریکی",
        },
        "TownHall01": {
            "texts.name": "کبوترخانه",
            "texts.plural.name": "کبوترخانه‌ها",
        },
        "TownHall02": {
            "texts.name": "لاگوز (Laguz)",
            "texts.plural.name": "لاگوزها",
        },
        "TownHall03": {
            "texts.name": "دنده‌های نهنگ",
            "texts.plural.name": "دنده‌های نهنگ",
        },
        "TownHall04": {
            "texts.name": "دماغه",
            "texts.plural.name": "دماغه‌ها",
        },
        "TownHall05": {
            "texts.name": "قله",
            "texts.plural.name": "قله‌ها",
        },
        "TownHall06": {
            "texts.name": "کوهنورد",
            "texts.plural.name": "کوهنوردان",
        },
        "TownHall07": {
            "texts.name": "چکمه جنگجو",
            "texts.plural.name": "چکمه‌های جنگجو",
        },
        "TownHall08": {
            "texts.name": "جادوگر رداپوش",
            "texts.plural.name": "جادوگران رداپوش",
        },
        "TownHall09": {
            "texts.name": "سنگ بنا",
            "texts.plural.name": "سنگ‌های بنا",
        },
        "TownHall10": {
            "texts.name": "پناهگاه زیرزمینی",
            "texts.plural.name": "پناهگاه‌های زیرزمینی",
        },
        "TownHall11": {
            "texts.name": "آسیاب آبی",
            "texts.plural.name": "آسیاب‌های آبی",
        },
        "TownHall12": {
            "texts.name": "بازارچه روباز",
            "texts.plural.name": "بازارچه‌های روباز",
        },
        "TownHall13": {
            "texts.name": "آبگیر",
            "texts.plural.name": "آبگیرها",
        },
        "TownHall14": {
            "texts.name": "محوطه ضیافت",
            "texts.plural.name": "محوطه‌های ضیافت",
        },
        "TownHall15": {
            "texts.name": "حیاط سنگفرش",
            "texts.plural.name": "حیاط‌های سنگفرش",
        },
        "TownHall16": {
            "texts.name": "سر گراز",
            "texts.plural.name": "سرهای گراز",
        },
        "TownHall17": {
            "texts.name": "دیدگاه",
            "texts.plural.name": "دیدگاه‌ها",
        },
        "TownHall18": {
            "texts.name": "پایه شمشیر",
            "texts.plural.name": "پایه‌های شمشیر",
        },
        "TownHall19": {
            "texts.name": "نشیمنگاه پرندگان",
            "texts.plural.name": "نشیمنگاه‌های پرندگان",
        },
        "TownHall20": {
            "texts.name": "بز کوهی",
            "texts.plural.name": "بزهای کوهی",
        },
        "TownHall21": {
            "texts.name": "تاکستان",
            "texts.plural.name": "تاکستان‌ها",
        },
        "TownHall22": {
            "texts.name": "سکو",
            "texts.plural.name": "سکوها",
        },
        "TownHall23": {
            "texts.name": "اوروز (Uruz)",
            "texts.plural.name": "اوروزها",
        },
        "TownHall24": {
            "texts.name": "کارگاه",
            "texts.plural.name": "کارگاه‌ها",
        },
        "TownHall25": {
            "texts.name": "نهنگ قاتل",
            "texts.plural.name": "نهنگ‌های قاتل",
        },
        "TownHall26": {
            "texts.name": "حوضچه کشتی‌سازی",
            "texts.plural.name": "حوضچه‌های کشتی‌سازی",
        },
        "TownHall27": {
            "texts.name": "سنگ‌دایره (Henge)",
            "texts.plural.name": "سنگ‌دایره‌ها",
        },
        "TownHall28": {
            "texts.name": "سلاح کمری",
            "texts.plural.name": "سلاح‌های کمری",
        },
        "TownHall29": {
            "texts.name": "جنگلبان",
            "texts.plural.name": "جنگلبانان",
        },
        "TownHall30": {
            "texts.name": "کنار دریاچه",
            "texts.plural.name": "کناره‌های دریاچه",
        },
        "TownHall31": {
            "texts.name": "بارگاه یارل (Jarl)",
            "texts.plural.name": "بارگاه‌های یارل",
        },
        "TownHall32": {
            "texts.name": "دم آهنگری",
            "texts.plural.name": "دم‌های آهنگری",
        },
        "TownHall33": {
            "texts.name": "حصار چوبی",
            "texts.plural.name": "حصارهای چوبی",
        },
        "TownHall34": {
            "texts.name": "تالار دوقلوها",
            "texts.plural.name": "تالارهای دوقلوها",
        },
        "TownHall35": {
            "texts.name": "بیشه چوب‌تراش",
            "texts.plural.name": "بیشه‌های چوب‌تراش",
        },
        "TownHall36": {
            "texts.name": "تخته‌سنگ شیب‌دار",
            "texts.plural.name": "تخته‌سنگ‌های شیب‌دار",
        },
        "TownHall37": {
            "texts.name": "بشکه‌سازی",
            "texts.plural.name": "بشکه‌سازی‌ها",
        },
        "TownHall38": {
            "texts.name": "داربست صعود",
            "texts.plural.name": "داربست‌های صعود",
        },
        "TownHall39": {
            "texts.name": "پیرمرد خردمند",
            "texts.plural.name": "پیرمردان خردمند",
        },
        "TownHall40": {
            "texts.name": "کشتی‌شکسته",
            "texts.plural.name": "کشتی‌شکسته‌ها",
        },
        "TownHallArtbook": {
            "texts.name": "تالار شهر کتاب هنری",
            "texts.plural.name": "تالارهای شهر کتاب هنری",
        },
        "TownHallHalloween": {
            "texts.name": "تالار شهر هالووینی",
            "texts.plural.name": "تالارهای شهر هالووینی",
        },
        "TownHallHalloween02": {
            "texts.name": "تالار شهر کمی ترسناک",
            "texts.plural.name": "تالارهای شهر کمی ترسناک",
        },
        "TownHallCarolingianHalloween": {
            "texts.name": "ترسناک",
            "texts.plural.name": "کرنو (Kernev)",
        },
        "TownHallCarolingianPopHalloween": {
            "texts.name": "ترسناک",
            "texts.plural.name": "کرنو (Kernev)",
        },
        "TownHallCarolingianMilitaryHalloween": {
            "texts.name": "ترسناک",
            "texts.plural.name": "کرنو (Kernev)",
        },
        "BifrostIdavoll": {
            "texts.name": "بایفراست (Bifröst)",
            "texts.desc": "اکنون که آن را یافته‌اید، باید وانیرهای (Vanir) نگهبانش را شکست دهید و برای گریز آن را کاوش کنید.",
            "texts.plural.name": "بایفراست",
        },
        "BifrostMuspelheim": {
            "texts.name": "بایفراست (Bifröst)",
            "texts.desc": "اکنون که آن را یافته‌اید، باید وانیرهای (Vanir) نگهبانش را شکست دهید و برای گریز آن را کاوش کنید.",
            "texts.plural.name": "بایفراست",
        },
        "BifrostNidavellir": {
            "texts.name": "بایفراست (Bifröst)",
            "texts.desc": "اکنون که آن را یافته‌اید، باید وانیرهای (Vanir) نگهبانش را شکست دهید و برای گریز آن را کاوش کنید.",
            "texts.plural.name": "بایفراست",
        },
        "BifrostNiflheim": {
            "texts.name": "بایفراست (Bifröst)",
            "texts.desc": "اکنون که آن را یافته‌اید، باید وانیرهای (Vanir) نگهبانش را شکست دهید و برای گریز آن را کاوش کنید.",
            "texts.plural.name": "بایفراست",
        },
        "Banquet01": {
            "texts.name": "استراحتگاه چوب‌بران",
            "texts.flavor": "بقایای درختستانی که اکنون به‌عنوان میزی موقت برای چوب‌بران به کار می‌رود.",
            "texts.plural.name": "استراحتگاه‌های چوب‌بران",
        },
        "Banquet02": {
            "texts.name": "صبحانه جنگجو",
            "texts.flavor": "میز و نیمکتی ساده و کاملاً کاربردی تا جنگجویان صبحانه‌شان را تند بخورند. همیشه به‌هم‌ریخته است.",
            "texts.plural.name": "صبحانه‌های جنگجو",
        },
        "Banquet03": {
            "texts.name": "«تکان‌نخور»",
            "texts.flavor": "مجموعه‌ای بسیار محکم از میز و نیمکت که در زمین پیچ شده است. به شرطی که پیچ‌هایش را باز نکنید، چندین دهه دوام می‌آورد.",
            "texts.plural.name": "«تکان‌نخورها»",
        },
        "Banquet04": {
            "texts.name": "میز یارل (Jarl)",
            "texts.flavor": "میزی مجلل با یک تخت، که تنها برای یارل (Jarl) و مهمانان برجسته گاه‌به‌گاه اوست.",
            "texts.plural.name": "میزهای یارل",
        },
        "Banquet05": {
            "texts.name": "لذت گرگ",
            "texts.flavor": "روی این میز از بس عصاره گوشت و می عسل رویش ریخته کمی چسبناک است و دقیقاً همان بو را هم می‌دهد.",
            "texts.plural.name": "لذت‌های گرگ",
        },
        "Banquet06": {
            "texts.name": "بزم دوقلوها",
            "texts.flavor": "میز و نیمکت سنگی که تاب وزن چندین وایکینگ سرمست در حال رقص را می‌آورد.",
            "texts.plural.name": "بزم‌های دوقلوها",
        },
        "gameboardReward": {
            "texts.name": "میز جنگ قبایل",
            "texts.flavor": "اینجا نقشه‌های جدی کشیده می‌شود… احتمالاً. یکی شمشیری در میز فرو کرده، پس لابد موضوع مهم است. سکه‌ها روی هم تلنبار می‌شوند، مهره‌ها بحث می‌کنند و هیچ‌کس توافق ندارد که چه کسی قبیله بز را بردارد. دیپلماسی کلاسیک نورثگارد (Northgard).",
            "texts.plural.name": "میزهای جنگ قبایل",
        },
        "Fireplace01": {
            "texts.name": "آتش نیزه‌داران",
            "texts.flavor": "جایی خلوت برای دیده‌بان‌ها و چریک‌ها تا در طبیعت نفسی تازه کنند.",
            "texts.plural.name": "آتش‌های نیزه‌داران",
        },
        "Fireplace02": {
            "texts.name": "نفرین پدر همه",
            "texts.flavor": "هنگام افروختن، این آتش ایستادگی ناتوان اودین (Odin) در برابر شعله‌های موسپل (Muspell) را به تصویر می‌کشد و هراس بر دل نشینندگان پیرامونش می‌اندازد.",
            "texts.plural.name": "نفرین‌های پدر همه",
        },
        "Fireplace03": {
            "texts.name": "گراز زرین",
            "texts.flavor": "هنگام افروختن، این آتش به گراز افسانه‌ای گولین‌بورستی (Gullinbursti) با عاج‌ها و موهای شعله‌ورش شباهت دارد.",
            "texts.plural.name": "گرازهای زرین",
        },
        "Fireplace04": {
            "texts.name": "آتش سوگواری",
            "texts.flavor": "این آتشگاه یاد وایکینگ‌هایی را گرامی می‌دارد که در خدمت شما جان باختند و اندوه و غرور را هم‌زمان در دل حاضران زنده می‌کند.",
            "texts.plural.name": "آتش‌های سوگواری",
        },
        "Fireplace05": {
            "texts.name": "آرامش میگسار",
            "texts.flavor": "دو بشکه هم‌زمان اجازه می‌دهند چند وایکینگ بدون آنکه حتی از جایشان بلند شوند عطش خود را فرو بنشانند.",
            "texts.plural.name": "آرامش‌های میگسار",
        },
        "Fireplace06": {
            "texts.name": "تنور یوتنار (Jötnar)",
            "texts.flavor": "بقایای شبه‌انسانی پیرامون این آتش بزرگ حس اعتماد چندانی به نشینندگانش نمی‌دهد، اما خب، آتش دیگر آتش است.",
            "texts.plural.name": "تنورهای یوتنار",
        },
        "Fireplace07": {
            "texts.name": "تله گُل‌ها (Gaul Trap)",
            "texts.flavor": "گرازی درسته آرام روی سیخ بالای این آتش بریان می‌شود؛ روشی که روزگاری برای جذب گُل‌های (Gauls) شکم‌پرست امتحان خود را پس داده بود.",
            "texts.plural.name": "تله‌های گُل‌ها",
        },
        "Gate01": {
            "texts.name": "آغوش کراکن (Kraken)",
            "texts.flavor": "دروازه‌ای تزئینی به شکل دو بازوی شاخک‌دار. ملوانان خرافاتی‌تر به‌سختی از گذشتن از زیر آن سر باز می‌زنند.",
            "texts.plural.name": "آغوش‌های کراکن",
        },
        "Gate02": {
            "texts.name": "آستانه دلدادگان",
            "texts.flavor": "دروازه‌ای که دلدادگان با هم از آن می‌گذرند تا به‌طور نمادین آمادگی خود برای ازدواج را نشان دهند. باور بر این است که اگر پس از آن ازدواج نکنند در روابط آینده بدشانسی می‌آورند.",
            "texts.plural.name": "آستانه‌های دلدادگان",
        },
        "Gate03": {
            "texts.name": "پسران ایوالدی (Ivaldi)",
            "texts.flavor": "چهارچوبی چوبی و حکاکی‌شده به شکل دو دورف دست بر شانه هم. معمولاً به‌عنوان ورودی تزئینی نمایشگاه صنعتگران به کار می‌رود.",
            "texts.plural.name": "پسران ایوالدی",
        },
        "Gate04": {
            "texts.name": "اژدهایان بی‌تفاوت",
            "texts.flavor": "دروازه‌ای چوبی با نقش دو اژدها که رو برگردانده‌اند. تنها جنگجویان سالخورده یا به‌شدت مجروح که دیگر توان جنگ ندارند و سلاح بر زمین می‌گذارند از آن می‌گذرند، به امید آنکه همچنان به والهول (Valhöll) راه یابند.",
            "texts.plural.name": "اژدهایان بی‌تفاوت",
        },
        "Gate05": {
            "texts.name": "دروازه نفرین‌شده",
            "texts.flavor": "جادوگران سِیدر (Seidr) پنهانی این دروازه‌های مخوف با چهره‌های انسانی حکاکی‌شده را سفارش می‌دهند تا فضول‌ها را از کارشان دور کنند، چون ناآگاهان گمان می‌کنند این نقش‌ها ارواح نفرین‌شده‌ای هستند که در چوب گرفتار شده‌اند.",
            "texts.plural.name": "دروازه‌های نفرین‌شده",
        },
        "Gate06": {
            "texts.name": "دولمن (Dolmen)",
            "texts.flavor": "این سازه‌ها قرن‌هاست پابرجایند و هیچ‌کس دقیقاً نمی‌داند سازنده‌شان که بوده. سنت همچنان ادامه دارد، هرچند کسی نمی‌داند نماد چیستند.",
            "texts.plural.name": "دولمن‌ها",
        },
        "Gate07": {
            "texts.name": "«یوتنهایمر» (Jötunnheimer)",
            "texts.flavor": "دروازه‌ای ساخته از بقایای یک جانور دریایی غول‌پیکر که معمولاً (نه همیشه) به دست یوتنار (Jötnar) ساخته می‌شود. مردم یا عاشقش می‌شوند یا از آن متنفرند و حد وسطی وجود ندارد.",
            "texts.plural.name": "«یوتنهایمرها»",
        },
        "Lighting01": {
            "texts.name": "مشعل نیزه‌داران",
            "texts.flavor": "پایه مشعلی با سلاح‌هایی تکیه‌داده و چیده‌شده پیرامونش تا در صورت حمله آماده باشند.",
            "texts.plural.name": "مشعل‌های نیزه‌داران",
        },
        "Lighting02": {
            "texts.name": "چشمک فریا (Freyja)",
            "texts.flavor": "ستونی با آتشدان بر فراز و تزئین‌شده با حلقه‌های گیاهی که باور دارند خشنودی فریا (Freyja) را جلب می‌کند.",
            "texts.plural.name": "چشمک‌های فریا",
        },
        "Lighting03": {
            "texts.name": "پرچم‌دار روشن‌ضمیر",
            "texts.flavor": "مشعلی که بیشتر به‌عنوان محل گردهمایی جنگجویان پیش از رفتن به نبرد به کار می‌رود و شجاعت و اتحاد می‌بخشد.",
            "texts.plural.name": "پرچم‌داران روشن‌ضمیر",
        },
        "Lighting04": {
            "texts.name": "چهارراه",
            "texts.flavor": "مشعلی برای روشن کردن چهارراه‌ها. ساده، اما بسیار استوار و کارآمد.",
            "texts.plural.name": "چهارراه‌ها",
        },
        "Lighting05": {
            "texts.name": "خیره اژدها",
            "texts.flavor": "ستونی با پوشش فلزی به شکل اژدها. برای تقلید از موجودی جادویی و افکندن ترس در دل دشمنان با چشمان درخشانش در تاریکی به کار می‌رود.",
            "texts.plural.name": "خیره‌های اژدها",
        },
        "Lighting06": {
            "texts.name": "«شگون بد»",
            "texts.flavor": "تنه پیچ‌خورده و خشک‌شده درختی که روزگاری باشکوه بوده و جمجمه‌هایی پای ریشه‌هایش افتاده است. شگون بسیار بدی شمرده می‌شود و بیشتر مردم نگاهشان را از آن می‌دزدند.",
            "texts.plural.name": "«شگون‌های بد»",
        },
        "Totem01": {
            "texts.name": "ستون چوبی حکاکی‌شده",
            "texts.flavor": "لبخند غرورآمیزی بر چهره اهالی شهر می‌نشاند. زوج‌های جوان با وجود ناخشنودی بزرگان، حروف اول نامشان را رویش حک می‌کنند.",
            "texts.plural.name": "ستون‌های چوبی حکاکی‌شده",
        },
        "Totem02": {
            "texts.name": "ستون سنگی حکاکی‌شده",
            "texts.flavor": "اعتمادبه‌نفس را در دل اهالی زنده می‌کند. خزه در شکاف‌هایش می‌روید و پس از باران بوی بسیار مطبوعی دارد.",
            "texts.plural.name": "ستون‌های سنگی حکاکی‌شده",
        },
        "Totem03": {
            "texts.name": "ستون آهنی حکاکی‌شده",
            "texts.flavor": "حس نیرومندی از همبستگی در اهالی برمی‌انگیزد. سازه آهن و چوب به همه یادآور می‌شود که پیروزی نیازمند تلاش همگانی است.",
            "texts.plural.name": "ستون‌های آهنی حکاکی‌شده",
        },
        "Totem04": {
            "texts.name": "ستون زرین حکاکی‌شده",
            "texts.flavor": "غرور و شکوه فراوانی به اهالی می‌بخشد. بخش‌های زرین در نور آفتاب خیره‌کننده می‌درخشند و به همه هشدار می‌دهند که گرفتار کبر و غرور نشوند.",
            "texts.plural.name": "ستون‌های زرین حکاکی‌شده",
        },
        "Totem05": {
            "texts.name": "ستون فولاد یخی حکاکی‌شده",
            "texts.flavor": "حس شکست‌ناپذیری در دل اهالی می‌افکند. سرمای شدیدی از بخش‌های فولاد یخی این یادمان ساطع می‌شود تا یادآوری کند پیروزی همواره بهایی دارد.",
            "texts.plural.name": "ستون‌های فولاد یخی حکاکی‌شده",
        },
        "AppleCrate": {
            "texts.name": "صندوق‌های سیب",
            "texts.flavor": "چندان با فرهنگ نورس همخوان نیست، اما بی‌شک خوشمزه است.",
            "texts.plural.name": "صندوق‌های سیب",
        },
        "BigBarrel": {
            "texts.name": "آغازگر جشن",
            "texts.flavor": "به سلامتی شبی فراموش‌نشدنی که فردا هیچ‌چیز از آن به یاد نخواهید آورد!",
            "texts.plural.name": "آغازگرهای جشن",
        },
        "Enclume": {
            "texts.name": "سندان",
            "texts.flavor": "می‌گویند تا آهن داغ است باید کوبید! البته بهتر است اضافه کنیم این کار را با چکش انجام دهید، نه با دست خالی.",
            "texts.plural.name": "سندان‌ها",
        },
        "fishMarmite": {
            "texts.name": "شام ماهی",
            "texts.flavor": "بوی مشکوکی از این غذا می‌آید...",
            "texts.plural.name": "شام‌های ماهی",
        },
        "fishRack": {
            "texts.name": "خشک‌کن ماهی",
            "texts.flavor": "منبعی عالی از مواد مغذی؛ و البته روشی مؤدبانه برای رساندن این پیام به همسایه‌ها که کاش اسباب‌کشی می‌کردند.",
            "texts.plural.name": "خشک‌کن‌های ماهی",
        },
        "fishTable": {
            "texts.name": "شمشیرماهی",
            "texts.flavor": "وقتی گفتم بزرگ‌ترین شمشیری را که پیدا می‌کنید بیاورید، منظورم این نبود...",
            "texts.plural.name": "شمشیرماهی‌ها",
        },
        "GooseCage": {
            "texts.name": "قفس غاز",
            "texts.flavor": "دو غاز وجود دارد؛ یکی راست می‌گوید و دیگری دروغ. پس یکی را در قفس انداختیم تا دیگر به کسی آسیب نرساند. دست‌کم امیدوارم همان غاز بدجنس در قفس باشد... چطور مطمئن شویم؟!",
            "texts.plural.name": "قفس‌های غاز",
        },
        "Meule": {
            "texts.name": "سنگ چاقوتیزکنی",
            "texts.flavor": "که فکر نمی‌کردید تبرها به‌طور جادویی تیز می‌شوند، می‌کردید؟ بالاخره یک نفر باید این کار را بکند!",
            "texts.plural.name": "سنگ‌های چاقوتیزکنی",
        },
        "pillarFire": {
            "texts.name": "شعله موسپل (Muspel)",
            "texts.flavor": "شعله‌ای جاودان برای تاباندن نور و گرما در سرمای زمستان.",
            "texts.plural.name": "شعله‌های موسپل",
        },
        "RockFace": {
            "texts.name": "تندیس‌های اودین (Odin)",
            "texts.flavor": "بازنمایی تحسین‌برانگیزی از پدر همه چیز. حیف که مستقیم به مجسمه‌ساز خیره شد و اثر قرمزی چشم افتاد.",
            "texts.plural.name": "تندیس‌های اودین",
        },
        "squidBarril": {
            "texts.name": "بشکه مشکوک",
            "texts.flavor": "جرئت داری حالا بگو این ماهی تازه نیست...",
            "texts.plural.name": "بشکه‌های مشکوک",
        },
        "stoneCross": {
            "texts.name": "صلیب سنگی",
            "texts.flavor": "جلوه‌ای از ایمان، و البته دردسری حقوقی در کمین اگر روزی بیفتد.",
            "texts.plural.name": "صلیب‌های سنگی",
        },
        "stoneSword": {
            "texts.name": "شمشیر در سنگ",
            "texts.flavor": "طبق افسانه، هر کس موفق شود شمشیر را از سنگ بیرون بکشد، باید آن را برگرداند؛ وگرنه دزدی است. شمشیر خودش که نیست!",
            "texts.plural.name": "شمشیرهای در سنگ",
        },
        "ThroneBear": {
            "texts.name": "تخت باشکوه",
            "texts.flavor": "نمایشی از قدرت و وقار. با این حال، در معرض باد و باران ماندن نمی‌تواند برای پوست خرسش خوب باشد.",
            "texts.plural.name": "تخت‌های باشکوه",
        },
        "WallPieux": {
            "texts.name": "پرچین",
            "texts.flavor": "می‌گویند آن سوی پرچین همیشه چمن سبزتر است. اما جای شما بودم سرک نمی‌کشیدم؛ تیرهایشان هم خیلی تیزتر به نظر می‌رسد.",
            "texts.plural.name": "پرچین‌ها",
        },
        "WallPieux180": {
            "texts.name": "سنگر",
            "texts.flavor": "معمولاً قرار است سنگر رو به دشمن باشد نه رو به داخل، اما خب، از دشمن خانگی هم هرگز نمی‌شود مطمئن بود.",
            "texts.plural.name": "سنگرها",
        },
        "WeaponRack": {
            "texts.name": "قفسه سلاح",
            "texts.flavor": "همیشه مقداری سلاح دم دست در تالار شهر داشته باشید. هیچ‌وقت معلوم نیست چه کسی هوس بازی با قبیله کلاغ به سرش بزند...",
            "texts.plural.name": "قفسه‌های سلاح",
        },
        "Charette01": {
            "texts.name": "گاری چوب",
            "texts.flavor": "می‌توانست خیلی به کار بیاید، حیف که اسبی برای کشیدنش نیست.",
            "texts.plural.name": "گاری‌های چوب",
        },
        "Charette02": {
            "texts.name": "گاری کاه",
            "texts.flavor": "می‌توانست خیلی به کار بیاید، حیف که اسبی برای کشیدنش نیست.",
            "texts.plural.name": "گاری‌های کاه",
        },
        "Chest01": {
            "texts.name": "صندوق اسرارآمیز",
            "texts.flavor": "حتی اگر برنده نشوید، دست‌کم از دیدن حرص خوردن دشمن وقتی پس از پاکسازی قلمروتان نمی‌تواند در آن را باز کند لذت خواهید برد.",
            "texts.plural.name": "صندوق‌های اسرارآمیز",
        },
        "Puit01": {
            "texts.name": "چاه آرزوها",
            "texts.flavor": "این چاه آرزوها همه آرزوها را برآورده می‌کند! خب، نه همه را، فقط یکی: دقیقاً آرزوی گم کردن یک سکه درون چاه.",
            "texts.plural.name": "چاه‌های آرزوها",
        },
        "Puit02": {
            "texts.name": "چاه آب شیرین",
            "texts.flavor": "منبعی بی‌پایان از آب شیرین، سکه، ابزار و چیزهای دیگری که مردم سهواً درونش انداخته‌اند.",
            "texts.plural.name": "چاه‌های آب شیرین",
        },
        "Flag01": {
            "texts.name": "پرچم بلند",
            "texts.flavor": "پرچمی مجلل و سرخ‌رنگ در اهتزاز باد... شانس آوردیم در نورثگارد (Northgard) گاو وحشی وجود ندارد.",
            "texts.plural.name": "پرچم‌های بلند",
        },
        "Flag02": {
            "texts.name": "پرچم گرد",
            "texts.flavor": "وای نه... این یکی قطعاً پرچم قرمز (هشدار) است.",
            "texts.plural.name": "پرچم‌های گرد",
        },
        "Flag03": {
            "texts.name": "پرچم مربع",
            "texts.flavor": "وای نه... این یکی قطعاً پرچم قرمز (هشدار) است.",
            "texts.plural.name": "پرچم‌های مربع",
        },
        "ColliderSquare": {
            "texts.name": "برخوردگر مربعی",
            "texts.desc": "برخوردگر مربعی نامرئی برای ایجاد یکپارچگی در عناصر تزئینی.",
            "texts.plural.name": "برخوردگرهای مربعی",
        },
        "ColliderRectangle": {
            "texts.name": "برخوردگر مستطیلی",
            "texts.desc": "برخوردگر مستطیلی نامرئی برای ایجاد یکپارچگی در عناصر تزئینی.",
            "texts.plural.name": "برخوردگرهای مستطیلی",
        },
        "ColliderOcto": {
            "texts.name": "برخوردگر هشت‌ضلعی",
            "texts.desc": "برخوردگر هشت‌ضلعی نامرئی برای ایجاد یکپارچگی در عناصر تزئینی.",
            "texts.plural.name": "برخوردگرهای هشت‌ضلعی",
        },
        "ColliderTarasque": {
            "texts.name": "تاراسک (Tarasque)",
        },
        "Decal": {
            "texts.name": "برچسب تزئینی",
            "texts.plural.name": "برچسب‌های تزئینی",
        },
        "FrontierFlag": {
            "texts.name": "سنگ مرزی دوک‌نشین",
            "texts.plural.name": "سنگ‌های مرزی دوک‌نشین",
        },
        "FrontierRock": {
            "texts.name": "پرچم مرزی دوک‌نشین",
            "texts.plural.name": "پرچم‌های مرزی دوک‌نشین",
        },
        "WolvesCaveOff": {
            "texts.name": "لانه گرگ",
            "texts.desc": "[Falconer]s را برای برداشت منابع باقی‌مانده بگمارید.",
            "texts.plural.name": "لانه‌های گرگ",
        },
        "OblivionSpawnerOff": {
            "texts.name": "دروازه نابودی (Oblivion Gate)",
            "texts.desc": "این دروازه سرانجام بسته شد...",
            "texts.plural.name": "دروازه‌های نابودی",
        },
        "SpiderDenOff": {
            "texts.name": "لانه عنکبوت",
            "texts.desc": "[Falconer]s را برای برداشت منابع باقی‌مانده بگمارید.",
            "texts.plural.name": "لانه‌های عنکبوت",
        },
        "FoxholeOff": {
            "texts.name": "لانه روباه",
            "texts.plural.name": "لانه‌های روباه",
        },
        "DeathCampOff": {
            "texts.name": "گورستان درائوگر (Draugr)",
            "texts.desc": "[Falconer]s را برای برداشت منابع باقی‌مانده بگمارید.",
            "texts.plural.name": "گورستان‌های درائوگر",
        },
        "Water": {
            "texts.name": "اقیانوس",
            "texts.plural.name": "اقیانوس‌ها",
        },
        "Forge02UpgradeGeneric": {
            "texts.name": "ارتقای نظامی",
            "texts.desc": "می‌توانید برای تقویت نیروهای نظامی خود در [Smithy] ارتقا بسازید.",
        },
    },
    "unit": {
        "Scholar": {
            "texts.name": "منادی",
            "texts.desc": "منادیان سیاست، افسانه‌ها و داستان‌های حماسی را مطالعه می‌کنند؛ و البته علاقه زیادی هم به تغییر دادن بخش بزرگی از آن‌ها دارند.",
            "texts.plural.name": "منادیان",
        },
        "Warden": {
            "texts.name": "نگهبان",
            "texts.plural.name": "نگهبانان",
        },
        "LeggedOwlBranch": {
            "texts.name": "شاخه کوچ‌نشین",
            "texts.desc": "دارای دانشی است که بر منطقه‌ای که در آن قرار دارد یا بر جناح صاحب آن منطقه اثر می‌گذارد.",
            "texts.plural.name": "شاخه‌های کوچ‌نشین",
        },
        "Woodcutter02": {
            "texts.name": "چوب‌بر",
            "texts.desc": "چوب‌بران [Wood] لازم برای برپایی و گرمایش ساختمان‌ها را گردآوری می‌کنند.",
            "texts.plural.name": "چوب‌بران",
        },
        "Farmer02": {
            "texts.name": "دهقان",
            "texts.desc": "دهقانان [Food] برداشت می‌کنند. محصول آن‌ها در تابستان فراوان و با فرارسیدن زمستان اندک است.",
            "texts.plural.name": "دهقانان",
        },
        "Hunter02": {
            "texts.name": "شکارچی آهو",
            "texts.desc": "شکارچیان آهو در سراسر سال برای تأمین [Meat] آهو شکار می‌کنند، اما بازدهی آن‌ها در زمستان اندکی کمتر است.",
            "texts.plural.name": "شکارچیان آهو",
        },
        "Fisherman02": {
            "texts.name": "ماهیگیر",
            "texts.desc": "ماهیگیران در تمام طول سال [Fish] صید می‌کنند. بهره‌وری آن‌ها متوسط اما پایدار است.",
            "texts.plural.name": "ماهیگیران",
        },
        "Scout02": {
            "texts.name": "راه‌جو",
            "texts.desc": "راه‌جویان می‌توانند مناطق ناشناخته را کاوش کنند، ویرانه‌ها یا کشتی‌های غرق‌شده را بگردند و از [TownHall]s دشمن جاسوسی کنند تا شما را از منابع رقبا آگاه سازند.",
            "texts.plural.name": "راه‌جویان",
        },
        "Merchant02": {
            "texts.name": "بازرگان",
            "texts.desc": "نگهداری ساختمان‌ها و استخدام سپاه نیازمند [Money] است. بازرگانان درآمدی پایدار برای قبیله شما تولید می‌کنند.",
            "texts.plural.name": "بازرگانان",
        },
        "Catapult": {
            "texts.name": "خدمه منجنیق",
            "texts.desc": "تیمی کوچک که منجنیق بازشده و بارگیری‌شده روی گاری تک‌اسبه را هدایت می‌کند و آماده است به‌سرعت آن را سرهم و مستقر کند.",
        },
        "Bearserker": {
            "texts.name": "خرس‌پوست",
            "texts.desc": "خرس‌پوستان که به برزرکر (Berserker) نیز معروف‌اند، مقاوم‌ترین جنگجویان دیوانه‌وارند که می‌توانید با آن‌ها روبه‌رو شوید و هنگام جذب ارواح [Wood] تولید می‌کنند.",
            "texts.plural.name": "خرس‌پوستان",
        },
        "Wolfserker": {
            "texts.name": "گرگ‌پوست",
            "texts.desc": "اولف‌هدنارها (Ulfhednar) یا گرگ‌پوستان برای کشتن تربیت شده‌اند. آن‌ها بی‌رحم‌ترین و نیرومندترین برزرکرها هستند و هنگام جذب ارواح [Food] تولید می‌کنند.",
            "texts.plural.name": "گرگ‌پوستان",
        },
        "Foxserker": {
            "texts.name": "روباه‌پوست",
            "texts.plural.name": "روباه‌پوستان",
        },
        "Boarserker": {
            "texts.name": "گرازپوست",
            "texts.desc": "یوفورها (Jofurrs)، دارندگان پوست گراز، تکامل مقاوم‌تر و وحشی‌تر شفاگرانند که هنگام جذب ارواح [Lore] تولید می‌کنند.",
            "texts.plural.name": "گرازپوستان",
        },
        "Bowman": {
            "texts.name": "کماندار",
            "texts.desc": "کمانداران در نبرد نزدیک آسیب‌پذیرند، اما می‌توانند دشمنان را از دوردست با تیرهای مرگبار درگیر کنند.",
            "texts.flavor": "هنوز انگشت وسطی‌ام سر جایش است!",
            "texts.plural.name": "کمانداران",
        },
        "Warrior02": {
            "texts.name": "قهرمان",
            "texts.desc": "قهرمانان به‌آرامی حمله می‌کنند، اما می‌توانند با یک ضربه به دو نیروی نزدیک ضربه بزنند.",
            "texts.flavor": "اگر تنها ابزارت چکش باشد، همه‌چیز شبیه میخ به نظر می‌رسد.",
            "texts.plural.name": "قهرمانان",
        },
        "ShieldBearer02": {
            "texts.name": "پیاده‌نظام (Fantassin)",
            "texts.desc": "سربازان پیاده تنها آسیبی متوسط وارد می‌کنند، اما دفاع چشمگیرشان آن‌ها را بسیار مقاوم می‌سازد.",
            "texts.flavor": "هم دفاع می‌کند و هم حمله!",
            "texts.plural.name": "پیاده‌نظام‌ها",
        },
        "Sentry": {
            "texts.name": "شبه‌نظامی",
            "texts.desc": "این غیرنظامیان زره‌پوش از قلمرو خود محافظت می‌کنند اما هرگز پا از آن بیرون نمی‌گذارند.",
            "texts.plural.name": "شبه‌نظامیان",
        },
        "Bodyguard02": {
            "texts.name": "محافظ",
            "texts.desc": "محافظی است که به فرمانده شما پیوسته است.",
            "texts.flavor": "پیش از من نخواهید مرد، سرورم.",
            "texts.plural.name": "محافظان",
        },
        "Liv": {
            "texts.name": "لیو (Liv)",
            "texts.desc": "جاه‌طلب و عمل‌گرا؛ لیو (Liv)، پرچم‌دار زیرک قبیله کلاغ، دوست دارد بر هر جزئی از موقعیت مسلط باشد و از هدر دادن زمان یا کرون (Kröwns) در کارهای بیهوده بیزار است.",
            "texts.flavor": "هدف همیشه وسیله را توجیه می‌کند.",
            "editor.name": "فرمانده [Raven]",
        },
        "Hero02": {
            "texts.name": "فرمانده",
            "texts.desc": "فرماندهان نیروهای کارآزموده‌ای هستند که توان و رهبری خود را به میدان نبرد می‌آورند.",
            "texts.plural.name": "فرماندهان",
            "editor.name": "فرمانده [Raven]",
        },
        "Hero05_Bis": {
            "editor.name": "فرمانده [Raven]",
        },
        "Hero03": {
            "texts.name": "فرمانده",
            "texts.desc": "فرماندهان نیروهای کارآزموده‌ای هستند که توان و رهبری خود را به میدان نبرد می‌آورند.",
            "texts.plural.name": "فرماندهان",
            "editor.name": "فرمانده [Stag]",
        },
        "Hero10": {
            "editor.name": "قهرمان بخش داستانی",
        },
        "Hero04": {
            "texts.name": "فرمانده",
            "texts.desc": "فرماندهان نیروهای کارآزموده‌ای هستند که توان و رهبری خود را به میدان نبرد می‌آورند.",
            "texts.plural.name": "فرماندهان",
            "editor.name": "فرمانده [Boar]",
        },
        "WarchiefDragon": {
            "texts.name": "سورتور (Surtr)",
            "texts.desc": "هراس‌انگیز و سخت‌گیر؛ سورتور (Surtr) با خشونت قبیله اژدها را به دست گرفت. این پیام‌آور یک‌دستِ فرجام از میان شعله‌های موسپل (Muspell) پدیدار شد و تا سرزمین آسیر (Æsir) را در آتش نپوشاند آرام نمی‌گیرد.",
            "texts.flavor": "تنها کسانی که از من پیروی کنند زنده می‌مانند.",
            "editor.name": "فرمانده [Dragon]",
        },
        "HorseMaiden": {
            "texts.name": "اِیتریا (Eitria)",
            "texts.desc": "صنعتگری بااستعداد؛ اِیتریا (Eitria) بیشتر بر رهبری قبیله تمرکز دارد و تنها برای خالی کردن انرژی‌اش کلنگ به دست می‌گیرد.",
            "texts.flavor": "[HorseMaiden] به مهارت نجاری‌اش شهره است.",
            "editor.name": "فرمانده [Horse]",
        },
        "HorseHero": {
            "texts.name": "بروک (Brok)",
            "texts.desc": "نیرومند و خردمند؛ بروک (Brok) خشنود است که بر پیشه خود تمرکز کند و سیاست را به خواهرش بسپارد.",
            "texts.flavor": "[HorseHero] به مهارت آهنگری‌اش شهره است.",
            "editor.name": "فرمانده [Horse]",
        },
        "KrakenMaiden": {
            "texts.name": "فرمانده",
            "texts.desc": "فرماندهان نیروهای کارآزموده‌ای هستند که توان و رهبری خود را به میدان نبرد می‌آورند.",
            "texts.plural.name": "فرماندهان",
            "editor.name": "فرمانده [Kraken]",
        },
        "Hildegard": {
            "texts.name": "هیلدگارد (Hildegard)",
            "texts.desc": "پرهیزگار و قهرمان؛ هیلدگارد (Hildegard) پس از دیدن رؤیای راگناروک (Ragnarök) از سایه‌ها بیرون آمد. او مصمم است این تهدید نامقدس را عقب براند، نوستریا (Neustria) را متحد کند و به ستیزهای بی‌پایان برادرانش پایان دهد.",
            "texts.flavor": "نوستریا (Neustria) بار دیگر در نور مقدس غسل خواهد یافت.",
            "editor.name": "فرمانده [Hildegard]",
        },
        "Carloman": {
            "texts.name": "کارلومان (Carloman)",
            "texts.desc": "باشکوه و اقتدارگرا؛ کارلومان (Carloman) پس از سرنگونی برادر خود، لوتر (Lothaire)، پادشاه جدید نوستریا (Neustria) شد. اما کم‌خردی او به نگرانی فزاینده‌ای برای متحدان پیشینش بدل شده است.",
            "texts.flavor": "آنجا که اقتداری نیست، صلحی هم نیست.",
            "editor.name": "فرمانده [Carloman]",
        },
        "Lothaire": {
            "texts.name": "لوتر (Lothaire)",
            "texts.desc": "زیرک و حیله‌گر؛ لوتر (Lothaire) پادشاه پیشین نوستریا (Neustria) است. بدنامی این ارباب ستمگر او را در برابر خیانت برادرش آسیب‌پذیر ساخت، اما نفوذش کم نشده و جاه‌طلبی‌هایش همچنان پابرجاست.",
            "texts.flavor": "در پی انتقام نیستم؛ نظم را بازمی‌گردانم.",
            "editor.name": "فرمانده [Lothaire]",
        },
        "StoatHero": {
            "texts.name": "نومینوئه (Nominoë)",
            "texts.desc": "نومینوئه (Nominoë) ارباب اربابان است و هم‌زمان هم مانند [LordEco] و هم مانند [LordMilitary] عمل می‌کند.",
            "editor.name": "فرمانده [Stoat]",
        },
        "Nominoe": {
            "texts.name": "نومینوئه (Nominoë)",
            "texts.desc": "مصمم و محبوب؛ نومینوئه (Nominoë) قیام کرنو (Kernev) را برابر نوستریا (Neustria) رهبری می‌کند. او پیرو معنویت نیمه‌کیش منطقه و رهبری فداکار و خاکی است.",
            "texts.flavor": "بیایید کرنو (Kernev) را از یوغ نوستریا (Neustria) آزاد کنیم!",
            "editor.name": "فرمانده [Nominoe]",
        },
        "TurtleHero": {
            "texts.name": "نیورد (Njörd)",
            "texts.desc": "سبک مبارزه «خاص» نیورد (Njörd) به او اجازه می‌دهد از برخی حملات دشمنانش جاخالی دهد.",
            "texts.flavor": "قیمت‌ها را همان‌گونه نصف می‌کند که امید به زندگی دشمنانش را!",
            "editor.name": "فرمانده [Turtle]",
        },
        "Berserker03": {
            "texts.name": "اگیل (Egil)",
            "texts.desc": "برزرکر جوان، بی‌رحم و بی‌پروا؛ اگیل (Egil)، پرچم‌دار قبیله گرگ، بیشتر برای آشوب و ویرانی در این کار است.",
            "texts.flavor": "وقت غارت است، بچه‌ها!",
            "editor.name": "پرچم‌دار [Wolf]",
        },
        "Maiden02": {
            "texts.name": "بورگیلد (Borgild)",
            "texts.desc": "شجاع و مغرور؛ بورگیلد (Borgild)، پرچم‌دار قبیله خرس، زنی سرسخت است که در برابر هیچ‌کس سر خم نمی‌کند و رحم چندانی به بزدلان ندارد.",
            "texts.flavor": "بیایید جلو، ای ترسوها!",
            "editor.name": "پرچم‌دار [Bear]",
        },
        "Maiden03": {
            "texts.name": "لیو (Liv)",
            "texts.desc": "جاه‌طلب و عمل‌گرا؛ لیو (Liv)، پرچم‌دار زیرک قبیله کلاغ، دوست دارد بر هر جزئی از موقعیت مسلط باشد و از هدر دادن زمان یا کرون (Kröwns) در کارهای بیهوده بیزار است.",
            "texts.flavor": "هدف همیشه وسیله را توجیه می‌کند.",
            "editor.name": "پرچم‌دار [Raven]",
        },
        "Hero06": {
            "texts.name": "هالوارد (Halvard)",
            "texts.desc": "هالوارد (Halvard)، پرچم‌دار سالخورده قبیله بز، مردی خردمند و مهربان است که هم‌وغمش بقای مردمانش است.",
            "texts.flavor": "آیا همه این وحشی‌گری‌ها واقعاً ناگزیر است؟",
            "editor.name": "پرچم‌دار [Goat]",
        },
        "Hero07": {
            "texts.name": "برند (Brand)",
            "texts.desc": "سربلند و نجیب؛ برند (Brand)، پرچم‌دار قبیله گوزن، مردی وفادار است که با شرافت زندگی می‌کند و می‌جنگد.",
            "texts.flavor": "باشد که پیروزی‌هایمان قرن‌ها در آوازها خوانده شود!",
            "editor.name": "پرچم‌دار [Stag]",
        },
        "Surtr": {
            "texts.name": "سورتور (Surtr)",
            "texts.desc": "هراس‌انگیز و سخت‌گیر؛ سورتور (Surtr) با خشونت قبیله اژدها را به دست گرفت. این پیام‌آور یک‌دستِ فرجام از میان شعله‌های موسپل (Muspell) پدیدار شد و تا سرزمین آسیر (Æsir) را در آتش نپوشاند آرام نمی‌گیرد.",
            "texts.flavor": "تنها کسانی که از من پیروی کنند زنده می‌مانند.",
            "editor.name": "فرمانده پایانی بخش داستانی",
        },
        "OldDragon": {
            "texts.name": "فرمانده",
            "texts.desc": "فرماندهان نیروهای کارآزموده‌ای هستند که توان و رهبری خود را به میدان نبرد می‌آورند.",
            "texts.plural.name": "فرماندهان",
            "editor.name": "فرمانده پایانی بخش داستانی",
        },
        "OxShadow": {
            "texts.name": "سایه تورفین (Torfin)",
            "texts.plural.name": "سایه‌های تورفین",
        },
        "GayantHero": {
            "texts.name": "قهرمان گایانت (Gayant)",
            "texts.desc": "جنگجویی درجه‌یک از [GiantFaction] که برای یاری به قبیله یا پادشاهی متحد برگزیده شده است.",
            "texts.flavor": "حریفانم را همان‌طور دوست دارم که سنگ‌افراشت‌هایم را: دسته‌جمعی.",
            "texts.plural.name": "قهرمانان گایانت",
        },
        "Hero05": {
            "texts.name": "هاگن (Hagen)",
            "texts.desc": "رهبر مرموز قبیله کلاغ و قاتل پدرتان. گرچه درنده و بی‌رحم است، اما وقتی اوضاع بد شود بزدلانه رفتار می‌کند.",
            "texts.flavor": "برای من بجنگید تا ثروتمند شوید!",
            "editor.name": "فرمانده بخش داستانی",
        },
        "Hero09": {
            "texts.name": "ریگ (Rig)",
            "texts.desc": "نجیب اما سرشکسته؛ ریگ (Rig) پادشاه سقوط‌کرده نورثگارد (Northgard) است. پس از متحد کردن قبایل نورس برای انتقام شخصی، در دفع راگناروک (Ragnarök) ناکام ماند و فروپاشی اقتدارش را دید. اکنون می‌خواهد افتخارش را بازپس گیرد و پادشاهی‌اش را بازسازی کند.",
            "editor.name": "قهرمان بخش داستانی",
        },
        "Berserker02": {
            "texts.name": "هودرانگ (Hvedrung)",
            "texts.desc": "رهبر اسرارآمیز قبیله گراز که کمر به برپایی راگناروک (Ragnarök) بسته است. کارهای او به‌گونه‌ای در رون‌ها پیشگویی شده بود. برخی باور دارند او انسانی فانی نیست.",
            "texts.flavor": "اگر ذهن ناتوانت این‌گونه بهتر می‌فهمد، باشد، من «شرور داستان» می‌شوم. و بله: می‌دانم داری این را می‌خوانی.",
            "editor.name": "فرمانده پایانی بخش داستانی",
        },
        "Gelon": {
            "texts.name": "گلون (Gelon)",
            "texts.desc": "فرمانروای جناح گایانت (Gayant) در اسکارپ (Scarpe)؛ گلون (Gelon) رهبری معنوی و آگاه به تاریخ و افسانه‌های کهن نوستریا (Neustria) نیز هست.",
            "texts.flavor": "زمان آشکار شدن نقشه خدایان فرارسیده است.",
        },
        "Myrkalfar": {
            "texts.name": "میرکالف طردشده (Outcast Myrkálf)",
            "texts.desc": "[MyrkalfarFaction]s موجوداتی فراجهانی برخاسته از سوارتالفهایم (Svartalfheim) هستند. معمولاً راهزن و غارتگرند و با انسان‌ها نمی‌آمیزند.",
            "texts.flavor": "میرکالفار (Myrkálfar) ادعا می‌کنند با اژدهایان نیرومند خویشاوندند؛ اما تاکنون هیچ سندی این ادعا را تأیید نکرده است.",
            "texts.plural.name": "میرکالفار طردشده",
            "franceTexts.name": "الب بومی (Elbe)",
            "franceTexts.desc": "خویشاوندان قدبلندتر [DwarfFaction]s؛ [MyrkalfFaction] پادشاه خود آلبریش (Alberich) را با بسیاری از موجودات عجیب شریک‌اند.",
            "franceTexts.plural.name": "الب‌های بومی",
        },
        "Lightalfar": {
            "texts.name": "یوسالف کوچ‌نشین (Nomad Ljósálf)",
            "texts.desc": "[LightalfarFaction]s موجوداتی از قلمرویی دیگرند. با احتیاط رفتار کنید؛ هیچ دلیلی برای اعتماد به شما ندارند و شما هم واقعاً دلیلی برای اعتماد به آن‌ها ندارید.",
            "texts.flavor": "قبایل ایداوول (Idavoll) آیینی برای پرستش گرافویتنیر (Grafvitnir) نیرومند دارند؛ دلیل آن هنوز ناشناخته است.",
            "texts.plural.name": "یوسالفار کوچ‌نشین",
        },
        "Kobold": {
            "texts.name": "کوبولد آواره (Vagrant Kobold)",
            "texts.desc": "[KoboldFaction]s می‌توانند شریک تجاری خوبی باشند، اما وقتی زمین‌های ارزشمند را تصرف می‌کنند دردسرسازند.",
            "texts.plural.name": "کوبولدهای آواره",
            "franceTexts.name": "فارفاده شوخ‌طبع (Farfadet)",
            "franceTexts.desc": "بازیگوش و عبوس؛ [KoboldFaction] در سایه‌ها کمین می‌کنند و سر به سر کسانی که آن‌ها را ببینند می‌گذارند.",
            "franceTexts.plural.name": "فارفاده‌های شوخ‌طبع",
        },
        "Dwarf": {
            "texts.name": "دورف آزاد (Freelance Dwarf)",
            "texts.desc": "[DwarfFaction]s برای معدن‌کاری و آهنگری اینجا هستند!",
            "texts.flavor": "فقط یک قطعه دیگر!",
            "texts.plural.name": "دورف‌های آزاد",
            "franceTexts.name": "کارگر گنوم (Gnome)",
            "franceTexts.desc": "خویشاوندان نوستریایی دورف‌ها؛ [DwarfFaction] تنها با بوی خاص خود از دیگران متمایز می‌شوند.",
            "franceTexts.plural.name": "کارگران گنوم",
        },
        "Gayant": {
            "texts.name": "گوشه‌نشین گایانت (Gayant)",
            "texts.desc": "قبیله‌ای رازآلود با خاستگاه ناشناخته؛ [GayantFaction] نگهبانان آیین‌های کهن‌اند.",
            "texts.plural.name": "گوشه‌نشینان گایانت",
        },
        "GiantValkyrie": {
            "texts.name": "نگهبان والهالا (Valhalla)",
            "texts.desc": "از بیم یورش به آسگارد (Asgard) و رویدادهای راگناروک (Ragnarök) که پایان خدایان آسیر (Æsir) را نوید می‌دهند، اودین (Odin) خود دلیرترین سربازان را از میان کسانی که والکری‌ها از میدان نبرد برگزیده بودند انتخاب کرد. آنان اکنون نگهبان دروازه‌اند تا هیچ قهرمانی پیش از اثبات شایستگی و ارادتش وارد نشود.",
            "texts.plural.name": "نگهبانان والهالا",
        },
        "DwarfFoe": {
            "texts.name": "دورف طردشده",
            "texts.desc": "این دورف‌ها که از نیداولیر (Nidavellir) رانده شده‌اند، اکنون در جست‌وجوی خانه‌ای جدیدند.",
            "texts.plural.name": "دورف‌های طردشده",
        },
        "DarkDwarf": {
            "texts.name": "دورف مسخ‌شده",
            "texts.desc": "این دورف دیگر هیچ پادشاهی جز شب‌گردی را که او را مسخ کرده به رسمیت نمی‌شناسد.",
            "texts.plural.name": "دورف‌های مسخ‌شده",
        },
        "DwarfChampionFoe": {
            "texts.name": "جنگاور طردشده",
            "texts.desc": "این جنگاوران بی‌خانه اکنون توان خود را در خدمت کلونی‌شان گذاشته‌اند.",
            "texts.plural.name": "جنگاوران طردشده",
        },
        "DarkDwarfChampion": {
            "texts.name": "جنگاور فاسد",
            "texts.desc": "این جنگاور مسخ‌شده اکنون تنها به ارباب شب‌گرد خود خدمت می‌کند.",
            "texts.plural.name": "جنگاوران فاسد",
        },
        "UndeadGiant": {
            "texts.name": "یوتن درائوگر (Draugr Jötunn)",
            "texts.desc": "یوتنار (Jötnar) نیز در برابر تبدیل شدن به درائوگر (Draugar) مصون نیستند.",
            "texts.flavor": "دردسرهای نامیرای شما حالا در اندازه خیلی بزرگ هم عرضه می‌شوند.",
            "texts.plural.name": "یوتنار درائوگر",
        },
        "SoulWolf": {
            "texts.name": "روح گرگ",
            "texts.desc": "روح گرگی که برای آخرین نبرد به این قلمرو فراخوانده شده است. آماده باشید؛ تا آخرین نفس می‌جنگد. دوباره.",
            "texts.plural.name": "ارواح گرگ",
        },
        "NiflheimWhiteWolf": {
            "texts.name": "گرگ سپید",
            "texts.desc": "گرگ‌های سپید از گرگ‌های معمولی نیرومندترند.",
            "texts.flavor": "تجسم وارگ‌ها (Wargs)؛ آنان در جست‌وجوی تکه‌های گمشده خورشید و ماه در جهان‌اند.",
            "texts.plural.name": "گرگ‌های سپید",
        },
        "SacredWolf": {
            "texts.name": "گرگ اساطیری",
            "texts.desc": "گرگ‌های اساطیری خطرناک‌ترین هم‌نوعان خود هستند.",
            "texts.plural.name": "گرگ‌های اساطیری",
        },
        "SpectralWolf": {
            "texts.name": "شبح گرگ",
            "texts.desc": "روح یک گرگ اساطیری بازمی‌گردد تا بار دیگر خشم خود را رها سازد.",
            "texts.flavor": "حتی آن سوی مرگ نیز تو را شکار می‌کند.",
            "texts.plural.name": "اشباح گرگ",
        },
        "VanaheimWolf": {
            "texts.name": "گرگ نخستین",
            "texts.desc": "این شکارچیان بدوی بیش از گرگ به وارگ (Warg) شباهت دارند؛ احتیاط لازم است...",
            "texts.plural.name": "گرگ‌های نخستین",
        },
        "Warg": {
            "texts.name": "وارگ (Warg)",
            "texts.desc": "خویشاوند نزدیک فنریر (Fenrir)؛ این جانور در مقایسه با گرگ‌های معمولی حریفی بسیار سرسخت است.",
            "texts.plural.name": "وارگ‌ها",
        },
        "SoulBear": {
            "texts.name": "روح خرس",
            "texts.desc": "روح یک خرس. شاید از نظر فنی مرده باشد، اما همچنان خطرناک است.",
            "texts.plural.name": "ارواح خرس",
        },
        "WhiteBear": {
            "texts.name": "خرس",
            "texts.desc": "جانورانی تنها که با سرسختی از قلمروشان دفاع می‌کنند و حتی برای کارآزموده‌ترین جنگجویان چالش‌برانگیزند.",
            "texts.plural.name": "خرس‌ها",
        },
        "PolarBear": {
            "texts.name": "خرس قطبی",
            "texts.desc": "موجوداتی تنها از سرزمین‌های یخ‌زده؛ بهتر است دلیل خوبی برای هم‌مسیر شدن با آن‌ها داشته باشید.",
            "texts.plural.name": "خرس‌های قطبی",
        },
        "SacredBear": {
            "texts.name": "خرس اساطیری",
            "texts.desc": "پنجه‌های عظیم خرس‌های اساطیری زمین را زیر پایشان به لرزه درمی‌آورد.",
            "texts.flavor": "فرار کنید، احمق‌ها!",
            "texts.plural.name": "خرس‌های اساطیری",
        },
        "VanaheimBear": {
            "texts.name": "خرس نخستین",
            "texts.desc": "برخی باور دارند آنان نگهبانان کهن این سرزمین‌ها هستند. با دیدن توانشان، درک دلیل این باور دشوار نیست.",
            "texts.plural.name": "خرس‌های نخستین",
        },
        "SpectralBear": {
            "texts.name": "شبح خرس",
            "texts.desc": "روح یک خرس اساطیری بازمی‌گردد تا بار دیگر خشم خود را رها سازد.",
            "texts.plural.name": "اشباح خرس",
        },
        "Boar": {
            "texts.name": "گراز",
            "texts.desc": "تا زمانی که کاری به کارش نداشته باشید به شما حمله نمی‌کند؛ اما اگر مزاحمش شوید، وحشیانه از خود و قلمروش دفاع می‌کند. هشدار داده شد.",
            "texts.flavor": "شکارچیان می‌گویند هیچ‌چیز به اندازه یک گراز زخمی خطرناک نیست.",
            "texts.plural.name": "گرازها",
        },
        "SpectralBoar": {
            "texts.name": "گراز شبح‌وار",
            "texts.desc": "اگر گراز زخمی خطرناک است، تصور کنید روح بازگشته یک گراز مرده چه می‌تواند باشد...",
            "texts.plural.name": "گرازهای شبح‌وار",
        },
        "SoulBoar": {
            "texts.name": "روح گراز",
            "texts.desc": "روح یک گراز مرده. اگر زخمی‌اش خطرناک است، از مرده‌اش هیچ تصوری ندارید.",
            "texts.plural.name": "ارواح گراز",
        },
        "SacredRam": {
            "texts.name": "قوچ اساطیری",
            "texts.desc": "پدران گوسفندان نورثگارد (Northgard)؛ قوچ‌های اساطیری به هر قیمتی از آن‌ها محافظت می‌کنند.",
            "texts.plural.name": "قوچ‌های اساطیری",
        },
        "SpectralRam": {
            "texts.name": "شبح قوچ",
            "texts.desc": "روح یک قوچ اساطیری بازمی‌گردد تا بار دیگر خشم خود را رها سازد.",
            "texts.plural.name": "اشباح قوچ",
        },
        "BabyWyvern": {
            "texts.name": "بچه‌وایورن (Young Wyvern)",
            "texts.desc": "این وایورن جوان گم شده بود، اما خوشبختانه شما پیدایش کردید. البته به بدشانسی دشمنانتان، آن‌ها احتمالاً می‌کوشند آن را بکشند.",
            "texts.flavor": "خب، از جیغ‌های دشمنانش پیداست که این یکی قطعاً دندان دارد.",
            "texts.plural.name": "بچه‌وایورن‌ها",
        },
        "WyvernBifrost": {
            "texts.name": "وایورن (Wyvern)",
            "texts.desc": "هراس‌انگیزترین موجود کهن که در سرزمین‌های نورثگارد (Northgard) پرسه می‌زند.",
            "texts.flavor": "*جیغ نامفهوم*",
            "texts.plural.name": "وایورن‌ها",
            "franceTexts.name": "وویور (Vouivre)",
            "franceTexts.plural.name": "وویورها",
        },
        "WyvernUndead": {
            "texts.name": "وایورن نامیرا (Undead Wyvern)",
            "texts.desc": "هراس‌انگیزترین موجود کهن که در سرزمین‌های نورثگارد (Northgard) پرسه می‌زند.",
            "texts.flavor": "*جیغ عجیب و نامفهوم*",
            "texts.plural.name": "وایورن‌های نامیرا",
        },
        "Fafnir": {
            "texts.name": "ففنیر (Fafnir)",
            "texts.desc": "ففنیر (Fafnir) خراج یا مرگ می‌خواهد. آنان که سر باز زنند در آتش و هراس محو می‌شوند.",
            "texts.flavor": "طلا را از سر نیاز نگهبانی نمی‌کند؛ آن را می‌اندوزد چون مال خودش است. غرور یک اژدها داغ‌تر از آتشش می‌سوزد.",
            "texts.plural.name": "ففنیرها",
        },
        "IdavollValkyrie": {
            "texts.name": "والکری راستین (True Valkyrie)",
            "texts.desc": "این والکری‌ها هنوز همچون همتایانشان در نورثگارد (Northgard) قربانی فساد نشده‌اند؛ با این حال ذره‌ای کمتر خطرناک نیستند.",
            "texts.flavor": "هیچ چیز شخصی نیست، اما نمی‌توانند بگذارند آرامش مردگان را برهم بزنید.",
            "texts.plural.name": "والکری‌های راستین",
        },
        "IceWorm": {
            "texts.name": "هریمگاندر (Hrímgandr)",
            "texts.desc": "مار یخی غول‌پیکر و تقریباً شکست‌ناپذیری که بیشتر در زیر زمین زندگی می‌کند. تنها وورم‌اسلیر (Wyrmslayer) می‌تواند بر فلس‌های یخی الماس‌گونش خراش بیندازد.",
            "texts.flavor": "می‌گویند زاده یورمونگاندر (Jörmungandr) و آغشته به بخارهای نیفلهایم (Niflheim) است.",
            "texts.plural.name": "هریمگاندار",
        },
        "Sandworm": {
            "texts.name": "گرافویتنیر (Grafvitnir)",
            "texts.plural.name": "گرافویتنیر",
        },
        "Golem": {
            "texts.name": "گولم سنگی",
            "texts.desc": "[Golem]s موجوداتی نیرومندند که می‌توانند دشمنانشان را با گدازه مذاب بسوزانند.",
            "texts.flavor": "صدای شکستن بلند",
            "texts.plural.name": "گولم‌های سنگی",
        },
        "SmallGolem": {
            "texts.name": "گولم سنگی",
            "texts.desc": "[Golem]s موجوداتی نیرومندند که می‌توانند دشمنانشان را با گدازه مذاب بسوزانند.",
            "texts.flavor": "صدای شکستن بلند",
            "texts.plural.name": "گولم‌های سنگی",
        },
        "IronGolem": {
            "texts.name": "گولم آهنی",
            "texts.desc": "وجود تکه‌های آهن در هسته این گولم آن را مقاوم‌تر و خطرناک‌تر کرده است.",
            "texts.flavor": "چه کسی آن‌قدر دست‌وپاچلفتی بوده که حلقه‌ای فلزی توی آتشفشان بیندازد...",
            "texts.plural.name": "گولم‌های آهنی",
        },
        "NidavellirIronGolem": {
            "texts.name": "گولم آهنی",
            "texts.desc": "وجود تکه‌های آهن در هسته این گولم آن را مقاوم‌تر و خطرناک‌تر کرده است.",
            "texts.flavor": "چه کسی آن‌قدر دست‌وپاچلفتی بوده که حلقه‌ای فلزی توی آتشفشان بیندازد...",
            "texts.plural.name": "گولم‌های آهنی",
        },
        "RimesteelGolem": {
            "texts.name": "گولم فولاد یخی",
            "texts.desc": "گولم‌های فولاد یخی نیرومندترین نوع خود هستند، اما از هسته آن‌ها قوی‌ترین سلاح‌ها ساخته می‌شود.",
            "texts.flavor": "روزگاری فولاد یخی وسیله نبرد با هیولاها بود، نه خودِ هیولا... یاد روزگار خوش قدیم بخیر.",
            "texts.plural.name": "گولم‌های فولاد یخی",
        },
        "IceGolem": {
            "texts.name": "وتیر تاریک (Dark Vaettir)",
            "texts.desc": "ارواح یخی نامقدسی که نباید در این سوی بایفراست (Bifröst) زندگی کنند.",
            "texts.plural.name": "وتیرهای تاریک",
        },
        "VanaheimBoar": {
            "texts.name": "گراز نخستین",
            "texts.desc": "این نیای کهن گرازهای نورثگارد (Northgard) با وجود فراوانی در واناهایم (Vanaheim)، در واقع به خویشاوندان غول‌پیکر خود نزدیک‌تر است.",
            "texts.plural.name": "گرازهای نخستین",
        },
        "Spider": {
            "texts.name": "عنکبوت غول‌پیکر",
            "texts.desc": "موجودات هشت‌پای عظیم‌الجثه با اراده‌ای استوار برای دفاع از قلمروشان. برخی به آن‌ها «کابوس متحرک» یا «آآآآه» هم می‌گویند.",
            "texts.flavor": "بله، حالت عنکبوت‌هراسی (Arachnophobia Mode) داریم. تنظیمات را ببینید!",
            "texts.plural.name": "عنکبوت‌های غول‌پیکر",
        },
        "DummyTarget": {
            "texts.name": "هدف تمرینی",
            "texts.desc": "این فقط یک هدف است",
        },
        "Tarasque": {
            "texts.name": "تاراسک (Tarasque)",
            "texts.desc": "تاراسک (Tarasque) درنده اجازه نخواهد داد شمشیر فرورفته در پشتش را بیرون بکشیم. و چون با خوردن رگه‌های سنگ سلامتی بازیابی می‌کند، تنها شانس پیروزی ما یافتن راهی برای گیج کردن آن است.",
            "texts.flavor": "*جیغ نامفهوم*",
        },
        "Fenrir": {
            "texts.name": "فنریر (Fenrir)",
        },
        "FenrirOffspring": {
            "texts.name": "زاده فنریر (Fenrir)",
        },
        "FenrirOffspringExplosive": {
            "texts.name": "زاده فنریر (Fenrir)",
        },
        "DwarfKing": {
            "texts.name": "نگهبان دروازه",
            "texts.desc": "هرچقدر هم محکم در بزنید، نگهبان اجازه عبور نخواهد داد؛ باید از روی خودش بگذرید.",
        },
        "DwarfKingFoe": {
            "texts.name": "نگهبان سقوط‌کرده",
            "texts.desc": "نگهبان سقوط‌کرده اکنون بیرون از نیداولیر (Nidavellir) از مردمانش پاسداری و محافظت می‌کند.",
            "texts.plural.name": "نگهبانان سقوط‌کرده",
        },
        "DarkDwarfKing": {
            "texts.name": "نگهبان مسخ‌شده",
            "texts.desc": "این نگهبان که به دست یک شب‌گرد مسخ شده، اکنون تنها از جان اربابش محافظت می‌کند.",
            "texts.plural.name": "نگهبانان مسخ‌شده",
        },
        "VanaheimFox": {
            "texts.name": "روباه نخستین",
            "texts.desc": "این روباه‌های کهن از آن‌هایی که وایکینگ‌ها در نورثگارد (Northgard) می‌بینند درنده‌تر و خطرناک‌ترند، اما در این قلمرو به همان اندازه مهاجم‌اند.",
            "texts.plural.name": "روباه‌های نخستین",
        },
        "SpectralFox": {
            "texts.name": "روباه",
            "texts.desc": "هرچند روباه‌ها و گرگ‌ها خویشاوندند، اما به گونه‌های بسیار متفاوتی با رفتارها و راهبردهای بقای گوناگون تکامل یافته‌اند.",
            "texts.flavor": "روباه چه صدایی درمی‌آورد؟",
            "texts.plural.name": "روباه‌ها",
        },
        "SoulFox": {
            "texts.name": "روح روباه",
            "texts.desc": "روح یک روباه کشته‌شده. اگر از من بپرسید هنوز خیلی ستیزه‌جو به نظر می‌رسد.",
            "texts.plural.name": "ارواح روباه",
        },
        "Vanir": {
            "texts.name": "وانر (Vanr)",
            "texts.desc": "خدایان جهان کهن؛ وانیرها (Vanir) نگهبانان دیرین ایگدراسیل (Yggdrasil) و کل طبیعت‌اند. چرخه حیات آنان با فصل‌ها پیوند خورده و حتی پیکرشان با تغییر فصل دگرگون می‌شود.",
            "texts.plural.name": "وانیرها (Vanir)",
        },
        "Gullveig": {
            "texts.name": "گولویگ (Gullveig)",
            "texts.desc": "ملکه وانیرها (Vanir) که این جنگ را برای انتقام از آسیرها (Æsir) رهبری می‌کند. برای پایان دادن به آن باید با او بجنگید.",
            "texts.flavor": "افسانه می‌گوید او از سه حمله مختلف آسیر (Æsir) جان به در برد. اما اگر فکر می‌کنید می‌توانید کاری کنید که خدایان نتوانستند، بفرمایید. کمی خودخواهانه است، ولی باشد.",
            "phases.line0.texts.name": "گولویگ (Gullveig)",
            "phases.line1.texts.name": "گولویگ (Gullveig) - تیغه واناهایم (Vanaheim)",
            "phases.line2.texts.name": "گولویگ (Gullveig) - ملکه انتقام‌جو",
        },
        "GullveigPillar": {
            "texts.name": "بذر گولویگ (Gullveig)",
            "texts.desc": "این بذر گولویگ (Gullveig) را درمان می‌کند. نابودی آن این اثر را متوقف می‌کند.",
            "texts.plural.name": "بذرهای درمانگر",
            "phases.line0.texts.name": "بذر درمانگر",
            "phases.line0.texts.desc": "این بذر گولویگ (Gullveig) را درمان می‌کند. نابودی آن این اثر را متوقف می‌کند.",
            "phases.line1.texts.name": "بذر وانیر (Vanir)",
            "phases.line1.texts.desc": "این بذر وانیرهای (Vanir) تازه‌ای را فرامی‌خواند. پیش از آنکه محاصره شوید نابودش کنید.",
            "phases.line1.texts.flavor": "و بچه‌ها، این‌طوری وانیرها (Vanir) به دنیا می‌آیند... سؤالی هست؟",
            "phases.line2.texts.name": "بذر قدرت",
            "phases.line2.texts.desc": "گولویگ (Gullveig) از این بذر برای اندوختن قدرت و اجرای حمله‌ای ویرانگر بهره می‌برد. پیش از آنکه به قدرت کافی برسد همه آن‌ها را نابود کنید.",
        },
        "VarnirBuffed": {
            "texts.name": "بذر وانیر (Vanir)",
            "texts.desc": "این بذر وانیرهای (Vanir) تازه‌ای را فرامی‌خواند. پیش از آنکه محاصره شوید نابودش کنید.",
            "texts.flavor": "و بچه‌ها، این‌طوری وانیرها (Vanir) به دنیا می‌آیند... سؤالی هست؟",
            "texts.plural.name": "بذرهای وانیر",
        },
        "GullveigCocoon": {
            "texts.name": "پیله گولویگ (Gullveig)",
            "texts.desc": "این پیله نیروها را درون خود به دام می‌اندازد و اگر آزاد نشوند، گولویگ (Gullveig) از آن‌ها تغذیه خواهد کرد.",
            "texts.plural.name": "پیله‌های گولویگ",
        },
        "WaveValkyrie": {
            "texts.name": "والکری سقوط‌کرده",
            "texts.plural.name": "والکری‌های سقوط‌کرده",
        },
        "WaveDraugr": {
            "texts.name": "درائوگر (Draugr)",
            "texts.plural.name": "درائوگرها",
        },
        "WaveKobold": {
            "texts.name": "کوبولد آواره (Vagrant Kobold)",
            "texts.plural.name": "کوبولدهای آواره",
        },
        "WaveFireGiant": {
            "texts.name": "الدتورس (Eldthurs)",
            "texts.plural.name": "الدتورس‌ها",
        },
        "WaveGolem": {
            "texts.name": "گولم سنگی",
            "texts.plural.name": "گولم‌های سنگی",
        },
        "WaveSmallGolem": {
            "texts.name": "گولم سنگی",
            "texts.plural.name": "گولم‌های سنگی",
        },
        "WaveMyrkalfar": {
            "texts.name": "میرکالف طردشده (Outcast Myrkálf)",
            "texts.plural.name": "میرکالفار طردشده",
        },
        "WaveIceGolem": {
            "texts.name": "وتیر تاریک (Dark Vaettir)",
            "texts.plural.name": "وتیرهای تاریک",
        },
        "WaveUndeadGiant": {
            "texts.name": "یوتن درائوگر (Draugr Jötunn)",
            "texts.plural.name": "یوتنار درائوگر",
        },
        "WavePolarBear": {
            "texts.name": "خرس قطبی",
            "texts.plural.name": "خرس‌های قطبی",
        },
        "WaveWhiteWolf": {
            "texts.name": "گرگ سپید",
            "texts.plural.name": "گرگ‌های سپید",
        },
        "WaveIdavollValkyrie": {
            "texts.name": "والکری راستین (True Valkyrie)",
            "texts.plural.name": "والکری‌های راستین",
        },
        "WaveLightalfar": {
            "texts.name": "یوسالف کوچ‌نشین (Nomad Ljósálf)",
            "texts.plural.name": "یوسالفار کوچ‌نشین",
        },
        "WaveEinherjar": {
            "texts.name": "این‌هریار (Einherjar)",
            "texts.plural.name": "این‌هریار",
        },
        "WaveIronGolem": {
            "texts.name": "گولم آهنی",
            "texts.plural.name": "گولم‌های آهنی",
        },
        "WaveSpider": {
            "texts.name": "عنکبوت غول‌پیکر",
            "texts.desc": "موجودات هشت‌پای عظیم‌الجثه با اراده‌ای استوار برای دفاع از قلمروشان. برخی به آن‌ها «کابوس متحرک» یا «آآآآه» هم می‌گویند.",
            "texts.flavor": "بله، حالت عنکبوت‌هراسی (Arachnophobia Mode) داریم. تنظیمات را ببینید!",
            "texts.plural.name": "عنکبوت‌های غول‌پیکر",
        },
        "WaveDwarf": {
            "texts.name": "دورف آزاد (Freelance Dwarf)",
            "texts.plural.name": "دورف‌های آزاد",
        },
        "WaveDwarfChampion": {
            "texts.name": "جنگاور طردشده",
            "texts.plural.name": "جنگاوران طردشده",
        },
        "WaveDwarfKing": {
            "texts.name": "نگهبان سقوط‌کرده",
            "texts.plural.name": "نگهبانان سقوط‌کرده",
        },
        "WaveVanaheimWolf": {
            "texts.name": "گرگ نخستین",
            "texts.plural.name": "گرگ‌های نخستین",
        },
        "WaveVanaheimBear": {
            "texts.name": "خرس نخستین",
            "texts.plural.name": "خرس‌های نخستین",
        },
        "WaveVanaheimBoar": {
            "texts.name": "گراز نخستین",
            "texts.plural.name": "گرازهای نخستین",
        },
        "WaveVanaheimFox": {
            "texts.name": "روباه نخستین",
            "texts.plural.name": "روباه‌های نخستین",
        },
        "Vedrfolnir": {
            "texts.name": "ودرفولنیر (Vedrfolnir)",
            "texts.desc": "ودرفولنیر (Vedrfolnir) زخمی شده است. پس از درمان، برخی مناطق را برای قبیله شما کاوش می‌کند و ۱۰۰ [Lore] نیز به دست می‌آورید.",
            "texts.flavor": "ودرفولنیر (Vedrfolnir) شاهینی است که معمولاً میان چشمان عقاب غول‌پیکر نشسته بر فراز ایگدراسیل (Yggdrasil) جای دارد.",
            "texts.plural.name": "ودرفولنیرها",
        },
        "Crow": {
            "texts.name": "کلاغ",
            "texts.plural.name": "کلاغ‌ها",
        },
        "Horse": {
            "texts.name": "اسب",
            "texts.plural.name": "اسب‌ها",
        },
        "Marmennill": {
            "texts.name": "مارمنیل قبیله‌ای (Tribal Marmennill)",
            "texts.desc": "دیدن یک مارمنیل (Marmennill) رویدادی نادر است؛ به‌ویژه روی خشکی، حتماً دلیلی برای حضورشان اینجا هست.",
            "texts.plural.name": "مارمنیل‌های قبیله‌ای",
        },
        "Drakkar": {
            "texts.name": "دراکار (Drakkar)",
            "texts.plural.name": "دراکارها",
        },
        "BerserkerBoar": {
            "texts.name": "هودرانگ (Hvedrung)",
            "texts.desc": "رهبر اسرارآمیز قبیله گراز که کمر به برپایی راگناروک (Ragnarök) بسته است. کارهای او به‌گونه‌ای در رون‌ها پیشگویی شده بود. برخی باور دارند او انسانی فانی نیست.",
            "texts.flavor": "اگر ذهن ناتوانت این‌گونه بهتر می‌فهمد، باشد، من «شرور داستان» می‌شوم. و بله: می‌دانم داری این را می‌خوانی.",
            "editor.name": "فرمانده [Boar]",
        },
        "Kraken": {
            "texts.name": "کراکن (Kraken)",
            "texts.plural.name": "کراکن‌ها",
        },
        "Tentacle": {
            "texts.name": "بازوی شاخک‌دار",
            "texts.plural.name": "بازوهای شاخک‌دار",
        },
        "Group": {
            "texts.name": "گروه",
            "texts.desc": "برای انتخاب شغلی خاص از میان این گروه کلیک کنید:",
            "texts.plural.name": "گروه‌ها",
        },
        "VillagerWoman": {
            "texts.name": "روستایی",
            "texts.plural.name": "روستاییان",
        },
        "HrimnirHero": {
            "texts.name": "قهرمان هریمنیر (Hrímnir)",
            "texts.desc": "[HrimnirHero] یک [GiantFaction] افسانه‌ای است که بر آن شد با انسان‌ها دوست شود و نیروی بی‌همتای خود را در اختیارشان بگذارد.",
        },
        "MogthrasirHero": {
            "texts.name": "قهرمان موگتراسیر (Mogthrasir)",
            "texts.desc": "[MogthrasirHero] یک [GiantFaction] افسانه‌ای است که بر آن شد با انسان‌ها دوست شود و نیروی بی‌همتای خود را در اختیارشان بگذارد.",
        },
        "OskrudrHero": {
            "texts.name": "قهرمان اوسکرودر (Öskrudr)",
            "texts.desc": "[OskrudrHero] یک [GiantFaction] افسانه‌ای است که بر آن شد با انسان‌ها دوست شود و نیروی بی‌همتای خود را در اختیارشان بگذارد.",
        },
        "DurnirHero": {
            "texts.name": "قهرمان دورنیر (Dúrnir)",
            "texts.desc": "[DurnirHero] یک [GiantFaction] افسانه‌ای است که بر آن شد با انسان‌ها دوست شود و نیروی بی‌همتای خود را در اختیارشان بگذارد.",
        },
        "ScarpeHero": {
            "texts.name": "قهرمان اسکارپ (Scarpe)",
            "texts.desc": "جنگجویی درجه‌یک از [GiantFaction] که برای یاری به قبیله یا پادشاهی متحد برگزیده شده است.",
            "texts.flavor": "حریفانم را همان‌طور دوست دارم که سنگ‌افراشت‌هایم را: دسته‌جمعی.",
            "texts.plural.name": "قهرمانان اسکارپ",
        },
        "PeveleHero": {
            "texts.name": "قهرمان پول (Pevele)",
            "texts.desc": "جنگجویی درجه‌یک از [GiantFaction] که برای یاری به قبیله یا پادشاهی متحد برگزیده شده است.",
            "texts.flavor": "حریفانم را همان‌طور دوست دارم که سنگ‌افراشت‌هایم را: دسته‌جمعی.",
            "texts.plural.name": "قهرمانان پول",
        },
        "OstreventHero": {
            "texts.name": "قهرمان اوستروان (Ostrevent)",
            "texts.desc": "جنگجویی درجه‌یک از [GiantFaction] که برای یاری به قبیله یا پادشاهی متحد برگزیده شده است.",
            "texts.flavor": "حریفانم را همان‌طور دوست دارم که سنگ‌افراشت‌هایم را: دسته‌جمعی.",
            "texts.plural.name": "قهرمانان اوستروان",
        },
        "EscautHero": {
            "texts.name": "قهرمان اسکو (Escaut)",
            "texts.desc": "جنگجویی درجه‌یک از [GiantFaction] که برای یاری به قبیله یا پادشاهی متحد برگزیده شده است.",
            "texts.flavor": "حریفانم را همان‌طور دوست دارم که سنگ‌افراشت‌هایم را: دسته‌جمعی.",
            "texts.plural.name": "قهرمانان اسکو",
        },
        "KoboldSlave": {
            "texts.name": "برده کوبولد (Kobold)",
            "texts.plural.name": "بردگان کوبولد",
        },
        "MyrkalfarSlave": {
            "texts.name": "برده میرکالف (Myrkálf)",
            "texts.plural.name": "بردگان میرکالف",
        },
        "GiantSlave": {
            "texts.name": "برده یوتن (Jötunn)",
            "texts.plural.name": "بردگان یوتن",
        },
        "DwarfSlave": {
            "texts.name": "برده دورف (Dwarf)",
            "texts.plural.name": "بردگان دورف",
        },
        "FakeSpider": {
            "texts.name": "عنکبوت نیست",
            "texts.desc": "قطعاً آن موجود هشت‌پای معمولی شما نیست.",
            "texts.flavor": "می‌توانید با رفتن به تنظیمات و برداشتن تیک حالت عنکبوت‌هراسی (Arachnophobia Mode)، عنکبوت‌ها را برگردانید.",
            "texts.plural.name": "عنکبوت نیستند",
        },
    },
}
