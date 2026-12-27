# -*- coding: utf-8 -*-
"""
Northgard Persian Translation v5 — Extra CDB fields (missed <br/> / nested fields).
259 fields across 8 sheets: event, resource, victory, neutral, unit, building, clan, seasonEvent.
Logical UTF-8 Persian (no reshaping / no BiDi).
"""

CDB_V5_EXTRAS_FA = {
    "event": {
        "DeathMatch": {
            "conquestDesc": "«[DeathMatch]» هر سال برگزار می‌شود:\nفرمانده شما به میدان نبرد فراخوانده می‌شود تا با دیگران تا پای مرگ بجنگد."
        },
        "CeremonialBonfire": {
            "desc": "با ارسال [Wood] از طریق [TradingPost] در ساخت [CeremonialBonfire] مشارکت کنید!\nبهترین مشارکت‌کننده یک دانش رایگان دریافت خواهد کرد."
        },
        "DwarfGems": {
            "desc": "[DwarfFaction]s با حرص و ولع به دنبال [Gemstone] هستند. آن را استخراج کرده و برایشان بفرستید... یا برای سود خودتان بفروشید!\nبهترین مشارکت‌کننده [Stone] و [Iron] دریافت خواهد کرد!"
        },
        "FafnirDemands": {
            "desc": "فافنیر (Fafnir) خراج می‌طلبد. با ارسال منابع از طریق [TradingPost] مشارکت کنید!\nبدترین مشارکت‌کننده دچار خشم فافنیر خواهد شد."
        },
    },
    "resource": {
        "WoodToLore": {
            "texts.desc": "[Lore] کشف‌شده در نورث‌گارد (Northgard) به شما امکان می‌دهد دانش‌های جدید را باز کنید.",
            "texts.plural.name": "دانش",
        },
        "DealingDamage": {
            "texts.name": "آسیب‌ها",
            "texts.desc": "برای اهداف اشکال‌زدایی استفاده می‌شود",
        },
        "Nothing": {
            "texts.name": "عملاً هیچ‌چیز",
            "texts.desc": "جایگزین منابع قدیمی می‌شود",
        },
    },
    "victory": {
        "DefendJotnar": {
            "texts.defeat": "تمام اردوگاه‌های [GiantFaction]s نابود شده‌اند."
        },
        "DefendAIAlly": {
            "texts.defeat": "متحد شما شکست خورده است."
        },
        "KillColossalBoar": {
            "texts.defeat": "[ColossalBoar] به دست قبیله دیگری کشته شد."
        },
        "HelheimControl": {
            "texts.defeat": "نتوانستید جلوی تهاجم را بگیرید."
        },
        "DeathMatch": {
            "texts.defeat": "فرمانده شما بیش از حد کشته شده است."
        },
        "HealWoundedBeast": {
            "texts.defeat": "[WoundedBeast] جان خود را از دست داد"
        },
        "DestroyOblivionSpawners": {
            "texts.defeat": "در فراموشی محو شدید"
        },
        "CloseYggdrasilPortals": {
            "texts.defeat": "ایگدراسیل (Yggdrasil) سقوط کرد"
        },
        "FootholdGoat": {
            "texts.defeat": "هالوارد (Halvard) و قبیله هایدرون (Heidrun) به پایان خود رسیدند."
        },
        "TimeOver": {
            "texts.defeat": "به محدودیت زمانی رسیده‌اید."
        },
        "BabyWyvernDen": {
            "texts.defeat": "نتوانستید از تخم محافظت کنید."
        },
        "DraculaKilledYou": {
            "texts.defeat": "فرمانده شما کشته شد."
        },
        "LostOwlTitan": {
            "texts.defeat": "[OwlTitan] خود را از دست دادید."
        },
    },
    "neutral": {
        "MyrkalfarFaction": {
            "alignmentSteps.line3.desc": "شما ::res_list:: به دست می‌آورید. [MyrkalfarFaction]s عمدتاً قبایلی را هدف قرار می‌دهند که با آن‌ها دشمنی دارید یا در جنگ هستید.\nآن‌ها تنها به یک قبیله وفادارند."
        },
        "LightalfarFaction": {
            "alignmentSteps.line3.desc": "شما ::res_list:: به دست می‌آورید.\n[LightalfarFaction]s به سربازان شما می‌آموزند چگونه در این سرزمین گام بردارند. هزینه و مصرف واحدهای نظامی به میزان -::percent_value1:: کاهش می‌یابد."
        },
        "DwarfFaction": {
            "alignmentSteps.line0.desc": "[DwarfFaction]s به طور منظم به شما حمله می‌کنند.\nتصرف مناطق نزدیک به اردوگاه آن‌ها به روابط شما آسیب می‌زند.",
            "alignmentSteps.line2.desc": "[DwarfFaction]s تا زمانی که ذخایرشان باقی باشد، به شما +::value1:: [Stone] یا +::value2:: [Iron] هدیه می‌دهند.\n::stocks::.",
        },
    },
    "unit": {
        "Sailor": {
            "props.noFameDesc": "ملوانان به سواحل نزدیک یورش می‌برند و [Money] و [Lore] برای قبیله شما می‌آورند."
        },
        "Miner": {
            "texts.flavor": "آنچه مال توست، مال من است!"
        },
        "Falconer": {
            "texts.flavor": "جنگجو نیستم، اما می‌توانم یک مشت شاهینی نثارت کنم."
        },
        "Healer": {
            "texts.flavor": "وولول... اوه، ببخشید، دیالوگ اشتباهی بود."
        },
        "DwarfChampion": {
            "texts.desc": "[DwarfChampion]s واحدهایی هستند که از سوی انجمن‌هایشان اعزام می‌شوند تا هر جا نیاز باشد، کارهای معدن‌کاری و آهنگری را انجام دهند.",
            "texts.flavor": "صبر کن، اینجوری کلنگ دستت می‌گیری؟ هاهاها!",
            "franceTexts.name": "صنعتگر گنوم (Gnome Artisan)",
            "franceTexts.desc": "یک کارگر درجه‌یک از [DwarfFaction] که برای کمک به یک قبیله متحد برگزیده شده است.",
            "franceTexts.flavor": "دورف؟ من؟ بی‌خیال!",
            "franceTexts.plural.name": "صنعتگران گنوم",
        },
        "Villager": {
            "texts.flavor": "آماده به کار!"
        },
        "Slave": {
            "texts.flavor": "روزگار سختی است..."
        },
        "Skald": {
            "texts.flavor": "«اسکالد» (Skald) به معنای واقعی کلمه یعنی «شاعر». شعر اسکالدی یکی از دو قالب اصلی شعر نورس باستان است و دیگری شعر ادایی (Eddic) نام دارد."
        },
        "RuneMaster": {
            "texts.flavor": "در اصل یک خوره کتابِ وایکینگ."
        },
        "OwlNorn": {
            "texts.flavor": "نورن‌ها (Norns) چشمان جنگل هستند. آن‌ها سرنوشت کسانی را که زیر نظر دارند می‌دانند و رقم می‌زنند."
        },
        "InnKeeper02": {
            "texts.desc": "میخانه‌داران با فراهم کردن مکان‌هایی برای گردهمایی و تفریح، برای جمعیت [Happy] به ارمغان می‌آورند."
        },
        "Sailor02": {
            "texts.desc": "دریانوردان به سرزمین‌های دوردست سفر می‌کنند و ثروت‌های فراوانی با خود بازمی‌گردانند."
        },
        "FurnaceKeeper": {
            "texts.flavor": "آتش را زنده نگه می‌دارد، چون سرمازدگی چندان راهبرد اقتصادی خوبی نیست."
        },
        "Warrior": {
            "texts.flavor": "نکته جالب: جنگجویان وایکینگ کلاهخود شاخ‌دار نمی‌پوشیدند. این تصویر از اجرای سال ۱۸۷۶ اپرای «حلقه نیبلونگ» اثر واگنر سرچشمه گرفته است."
        },
        "ShieldBearer": {
            "texts.flavor": "دیوار سپر!"
        },
        "AxeWielder": {
            "texts.flavor": "فوت کوزه‌گری این است که هنگام پرتاب تبر، به آن چرخش بدهی."
        },
        "Bodyguard": {
            "texts.flavor": "پیش از من نخواهید مرد، سرورم."
        },
        "Tracker": {
            "texts.flavor": "قطعاً شکارچی نیست."
        },
        "FieldHealer": {
            "texts.flavor": "زمانی استراحت می‌کنم که هیزم تدفین روشن شود."
        },
        "Skirmisher": {
            "texts.flavor": "وقتی آن‌ها را ببینی، احتمالاً دیگر خیلی دیر شده است."
        },
        "Mercenary": {
            "texts.flavor": "چیز شخصی‌ای در کار نیست."
        },
        "Foxserker": {
            "texts.desc": "برون‌میگی‌ها (Brunnmigis) یا روباه‌پوستان، واحدهایی سریع و زیرک هستند که از دور حمله می‌کنند و هرگز به دام نمی‌افتند.\nآن‌ها هنگام جذب ارواح، [Money] تولید می‌کنند."
        },
        "LordEco": {
            "texts.desc": "اربابان قلمرو می‌توانند بر یک ساختمان تولیدی نظارت کنند تا تولید آن را افزایش دهند."
        },
        "LordMilitary": {
            "texts.desc": "اربابان جنگ می‌توانند وارد قلمرو دشمن شوند و به ازای هر [PeasantMilitia] در کنارشان، +::percent_value:: قدرت حمله به دست آورند. (حداکثر ::percent_value1::)"
        },
        "Paladin": {
            "texts.flavor": "رساندن کلام خداوند به جایگاه شایسته‌اش: درست وسط صورت تو!"
        },
        "VarangianGuard": {
            "texts.flavor": "تبرها تیز، زره‌ها درخشان؛ چه کسی گفته برسرکرها نمی‌توانند باوقار باشند؟"
        },
        "Hero01": {
            "editor.name": "فرمانده [Goat]"
        },
        "Berserker": {
            "editor.name": "فرمانده [Wolf]"
        },
        "Maiden": {
            "texts.desc": "مدافع استوار مردمش؛ او دلیل این است که قبیله خرس هرگز تسلیم نخواهد شد.",
            "editor.name": "فرمانده [Bear]",
        },
        "WarchiefSnake": {
            "texts.flavor": "مار به زودی نیش‌هایش را در نورث‌گارد فرو خواهد کرد!",
            "editor.name": "فرمانده [Snake]",
        },
        "Kara": {
            "editor.name": "فرمانده [Kraken]"
        },
        "OxHero": {
            "editor.name": "فرمانده [Ox]"
        },
        "LynxHero": {
            "texts.flavor": "یک بانوی گربه‌دوستِ معمولی نیست.",
            "editor.name": "فرمانده [Lynx]",
        },
        "SquirrelHero": {
            "texts.flavor": "پس «مرغی» که قبیله‌ات مدام ازش گلایه می‌کنند تویی؟ صبر کن... خبر نداشتی؟ خب، این کمی ناجور شد...",
            "editor.name": "فرمانده [Squirrel]",
        },
        "RatMaiden": {
            "texts.flavor": "آرام بایست، شاید خیلی دردناک نباشد...",
            "editor.name": "فرمانده [Rat]",
        },
        "EagleHero": {
            "texts.flavor": "جانتان را در این نبرد بگذارید!",
            "editor.name": "فرمانده [Eagle]",
        },
        "LionHero": {
            "editor.name": "فرمانده [Lion]"
        },
        "OwlHero": {
            "phases.line0.texts.name": "اسکولد (Skuld)",
            "phases.line0.texts.desc": "اسکولد کوچک‌ترین و ترسناک‌ترین نورن است. به ازای هر دانش نظامی بازشده، +::percent_value:: ::current:: قدرت حمله اضافی دریافت می‌کند.",
            "phases.line0.texts.flavor": "اسکولد در کنار والکیری‌ها جنگیده و گفته می‌شود هر آنچه مقدر است رخ دهد را می‌بیند.",
            "phases.line1.texts.name": "ورداندی (Verdandi)",
            "phases.line1.texts.desc": "ورداندی خواهر میانی است و از ایگدراسیل و خواهرانش محافظت می‌کند. او تولید تخصصی منطقه را به ازای هر دانش رشد بازشده ::percent_value:: افزایش می‌دهد ::current::.",
            "phases.line1.texts.flavor": "گفته می‌شود ورداندی از هر آنچه در حال حاضر رخ می‌دهد آگاه است.",
            "phases.line2.texts.name": "اوردر (Urdr)",
            "phases.line2.texts.desc": "خواهر بزرگ‌تر، اوردر، از خرد خود برای رهبری قبیله بهره می‌برد. او زمانی که درون قلمرو خود باشد [Lore] تولید می‌کند. تولید او به ازای هر دانش ثروت بازشده ::value:: افزایش می‌یابد ::current::.",
            "phases.line2.texts.flavor": "گفته می‌شود اوردرِ خردمند از سرنوشت همگان و هر آنچه تاکنون رخ داده آگاه است.",
            "editor.name": "فرمانده [Owl]",
        },
        "HippogriffHero": {
            "texts.flavor": "او برای حرف زدن اینجا نیست. آمده تا معدن بکند، غر بزند و شاید چند جمجمه را هم ذوب کند.",
            "editor.name": "فرمانده [Hippogriff]",
        },
        "Hero08": {
            "texts.flavor": "من... حضور تو را حس می‌کنم. بله... حضور خودِ تو را.",
            "editor.name": "پرچم‌دار [Boar]",
        },
        "GiantHero": {
            "texts.desc": "[GiantHero] یک [GiantFaction] افسانه‌ای است که تصمیم گرفته با انسان‌ها دوست شود و نیروی بی‌همتای خود را در اختیارشان بگذارد."
        },
        "LichKing": {
            "texts.flavor": "والدمار (Valdemar) پادشاهی افسانه‌ای بود که در نبرد با هلهایم جان باخت. یا دست‌کم این‌طور گمان می‌کردیم...",
            "editor.name": "فرمانده فتح",
        },
        "UndeadGiantDragon": {
            "texts.flavor": "به طریقی یک یوتون (Jötunn) توانسته خودش را توی یک [DragonmenCamp] جا بدهد."
        },
        "OwlTitan": {
            "texts.flavor": "برای از پا درآوردن این یکی، به چیزی بیش از تبرهای تیز نیاز است..."
        },
        "Giant": {
            "texts.desc": "موجودات باستانی از اعصار تاریک؛ [GiantFaction]s صلح‌جو هستند تا زمانی که به آن‌ها حمله نکنید. اگر چنین کنید، خودتان را آماده کنید!",
            "texts.flavor": "گفته می‌شود ایمیر (Ymir)، غول نخستین، پدر تمام غول‌ها و دورف‌هاست.",
        },
        "Death": {
            "texts.desc": "درائوگرها (Draugar) موجودات شرور نیمه‌مرده‌ای هستند که جزایر نورث‌گارد را آلوده کرده‌اند.",
            "texts.flavor": "تنها پلیدترین و حریص‌ترین انسان‌ها پس از مرگ به درائوگر تبدیل می‌شوند.",
            "franceTexts.name": "اهریمن (Démon)",
            "franceTexts.desc": "این ارواح عذاب‌کشیده به خدای خود پشت کرده‌اند.",
            "franceTexts.plural.name": "اهریمن‌ها",
        },
        "GiantFire": {
            "texts.desc": "«پسران موسپل» (Muspell) مصمم به نابودی جهان هستند. آن‌ها پیش از آنکه در آتش بسوزند و خاکستر شوند، تا جایی که بتوانند ویرانی به بار می‌آورند، زیرا نمی‌توانند بیرون از سرزمین خود زنده بمانند."
        },
        "GiantCrow": {
            "texts.flavor": "اگر می‌خواهید کشتی‌هایتان روی آب بمانند، مهم است که کوچک‌ترین غول‌ها را به عنوان مزدور انتخاب کنید."
        },
        "Wolf": {
            "texts.flavor": "هرگز یک گرگ گرسنه را در گوشه‌ای گیر نینداز."
        },
        "WhiteWolf": {
            "texts.flavor": "تجسم وارگ‌ها (Wargs)؛ آن‌ها به دنبال تکه‌های گمشده خورشید و ماه در جهان می‌گردند."
        },
        "LynxBrown": {
            "texts.flavor": "خرخر، خرخر، خرخر"
        },
        "LynxWhite": {
            "texts.flavor": "آن توی بوته یک کرم شب‌تاب است؟ آآآخ!"
        },
        "Wyvern": {
            "texts.desc": "ترسناک‌ترین موجود باستانی که در سرزمین‌های نورث‌گارد پرسه می‌زند.",
            "texts.flavor": "*جیغ نامفهوم*",
            "franceTexts.name": "وویور (Vouivre)",
            "franceTexts.plural.name": "وویورها",
        },
        "Valkyrie": {
            "texts.flavor": "«والکیری» (Valkyrie) به معنای «گزیننده کشته‌شدگان» است، چرا که آن‌ها تصمیم می‌گیرند کدام جنگجویان جان‌باخته در والهالا (Valhöll) به اودین بپیوندند."
        },
        "SpecterWarrior": {
            "texts.flavor": "آیین تدفین پیچیده سیدر (Seidr) می‌تواند روح جنگجویی را که در میدان نبرد نمرده بازگرداند تا برای آخرین بار در راه افتخار بجنگد و به آرامش برسد.",
            "franceTexts.name": "آنائون (Anaon)",
            "franceTexts.plural.name": "آنائون‌ها",
        },
        "Sandworm": {
            "texts.desc": "گرافویتنیر (Grafvitnir) موجودی است که زیر زمین زندگی می‌کند و جان ریشه‌های ایگدراسیل را در زیر شن‌های ایداوول (Idavoll) می‌مکد. اما در عین حال شکارچی درنده‌ای است که به صدا بسیار حساس است.\n\nسربازانی که یکی از آن‌ها را در طبیعت بیابند و بکشند، عنوان [SandwormKiller] را کسب می‌کنند."
        },
        "GiantBoar": {
            "texts.flavor": "هیولایی سهمگین با توانایی جادویی در التیام زخم‌های خود؛ گولین‌بورستی (Gullinbursti) توسط صنعتگران افسانه‌ای دورف، پسران ایوالدی (Ivaldi)، ساخته شد."
        },
        "ColossalBoar": {
            "texts.desc": "این موجود باشکوه، غنیمت شکاری ایده‌آل برای بازگرداندن به خانه است. سلامتی آن همچنان به سرعت بازیابی می‌شود.",
            "texts.flavor": "هیولایی سهمگین با توانایی جادویی در التیام زخم‌های خود؛ گولین‌بورستی (Gullinbursti) توسط صنعتگران افسانه‌ای دورف، پسران ایوالدی (Ivaldi)، ساخته شد.",
        },
        "RevivedCarcass": {
            "texts.flavor": "چشمان آرون (Aaron)، لبخند بوتیلد (Bothild) و روح میکِلد (Mikeld) را دارد."
        },
        "Fox": {
            "texts.desc": "اگرچه روباه‌ها و گرگ‌ها خویشاوندند، اما به گونه‌های بسیار متفاوتی با رفتارها و راهبردهای بقای گوناگون تکامل یافته‌اند.",
            "texts.flavor": "روباه چه صدایی درمی‌آورد؟",
        },
        "Dracula": {
            "texts.flavor": "می‌دانی چه می‌گویند؛ اگر به قصد جان پادشاه می‌آیی، بهتر است خطا نروی."
        },
        "Sheep": {
            "texts.flavor": "کلیک مکرر روی این گوسفند تضمین می‌شود که ۱۰۰٪ بی‌خطر است."
        },
        "WoundedBeast": {
            "texts.desc": "این پیک خدایان در موقعیت خطرناکی گرفتار شده است. بدون کمک شما جان خواهد باخت. خدایان می‌خواهند که از آن محافظت کنید.",
            "texts.flavor": "اگر بخواهم حدس بزنم، آن فریادها احتمالاً یعنی «پزشک!!!».",
        },
        "Hawk": {
            "texts.flavor": "نمی‌توانستند حلقه را با همین‌ها به موردور ببرند؟!"
        },
    },
    "building": {
        "ScoutCamp": {
            "texts.flavor": "بیشتر ایام سال خالی است.",
            "upgrades.line0.desc": "سرعت دیده‌بانی تمام [Scout]s شما را ::percent:: افزایش می‌دهد و به آن‌ها اجازه می‌دهد وارد قلمرو دشمن شوند.\n\nآن‌ها روابط با قبایل و گروه‌های بی‌طرف را سریع‌تر بهبود می‌بخشند.",
        },
        "House": {
            "upgrades.line0.desc": "حداکثر [Population] را ::value:: و رشد جمعیت را ::percent1:: افزایش می‌دهد. کیفیت مسکن را بهبود می‌بخشد."
        },
        "HealerHut": {
            "upgrades.line0.desc": "اعضای قبیله شما را ::percent:: سریع‌تر درمان می‌کند."
        },
        "Tavern": {
            "texts.flavor": "لیوانت را خودت بیاور!"
        },
        "FoodSilo": {
            "upgrades.line0.desc": "[Food] تولیدشده در این منطقه را ::percent:: افزایش می‌دهد."
        },
        "MarketPlace": {
            "texts.flavor": "نسیه نداریم."
        },
        "Port": {
            "props.noFameDesc": "ملوانان هنگام یورش [Money] و [Lore] غارت می‌کنند. یک [Lighthouse] اضافه کنید تا از مسیرهای تجاری بزرگ بهره‌برداری کنید."
        },
        "Forge": {
            "upgrades.line0.desc": "سرعت آهنگری را در این منطقه ::percent:: افزایش می‌دهد."
        },
        "Mine": {
            "editor.name": "معدن"
        },
        "Stove": {
            "texts.flavor": "سوپ داغ رسید، راه باز کنید!",
            "upgrades.line0.desc": "[Cook]ها +::percent:: [Happy] و +::percent1:: [Ingredients] بیشتر تولید می‌کنند. یک ظرفیت انبار اضافی [UpgradedStoveStorage] می‌افزاید.",
        },
        "MenderHut": {
            "texts.flavor": "بوی خفیف کلم می‌دهد.",
            "upgrades.line0.desc": "اعضای قبیله شما را ::percent:: سریع‌تر درمان می‌کند.",
        },
        "ForgeHorse": {
            "upgrades.line0.desc": "سرعت آهنگری را در این منطقه ::percent:: افزایش می‌دهد."
        },
        "CarvedStone": {
            "texts.flavor": "کمی سنگین‌تر از یک کتاب است.",
            "texts.caroAdditionalDesc": "یک [Peon] را بگمارید تا به [Priest] تبدیل شود و [Faith] تولید کند.",
            "franceTexts.name": "مِنهیر (Menhir)",
            "franceTexts.desc": "در حالی که قبایل نورس می‌توانند این سنگ‌های باستانی را مطالعه کنند، پادشاهی‌های جنوبی پیرامون آن‌ها بناهای مذهبی می‌سازند که تولید کارگران [Faith] و [Money] را به میزان ::percent1:: تحریک می‌کند.",
            "franceTexts.plural.name": "مِنهیرها",
        },
        "Sheepfold": {
            "texts.flavor": "بهتر از سر بریدن این بیچاره‌هاست، نه؟",
            "upgrades.line0.desc": "به شما اجازه می‌دهد یک [Sheep] بیشتر بگمارید. آن‌ها ::percent:: [Food] بیشتری تولید می‌کنند.",
        },
        "Fishery": {
            "texts.flavor": "تازه نیست؟ ماهی‌های من؟"
        },
        "Falconry": {
            "upgrades.line0.desc": "یک [Hawk] اضافی باز می‌کند.\nسرعت دیده‌بانی و اکتشاف تمام [Falconer]s شما را ::percent:: افزایش می‌دهد و به آن‌ها اجازه می‌دهد وارد قلمرو دشمن شوند.\n\nآن‌ها روابط با قبایل و گروه‌های بی‌طرف را سریع‌تر بهبود می‌بخشند."
        },
        "HouseCaro": {
            "upgrades.line0.desc": "می‌تواند به ::value:: عضو اضافی قبیله پناه دهد و [Comfort] را در منطقه خود بهبود می‌بخشد."
        },
        "ExplorerCamp": {
            "texts.desc": "رعایای گمارده‌شده را به [Scout02]s تبدیل می‌کند که مناطق ناشناخته را کشف کرده و می‌توانند ویرانه‌ها یا کشتی‌های غرق‌شده را کاوش کنند.\n\nهنگام گمارده شدن به اردوگاه گروه‌های بی‌طرف و [TownHall]s قبایل، روابط شما را بهبود می‌بخشند.",
            "upgrades.line0.desc": "سرعت دیده‌بانی تمام [Scout02]s شما را ::percent:: افزایش می‌دهد و به آن‌ها اجازه می‌دهد وارد قلمرو دشمن شوند.\n\nآن‌ها روابط با قبایل و گروه‌های بی‌طرف را سریع‌تر بهبود می‌بخشند.",
        },
        "HappyPicker": {
            "texts.caroAdditionalDesc": "[Comfort] را در منطقه افزایش می‌دهد."
        },
        "Market": {
            "texts.shortDesc": "مبادله منابع"
        },
        "CaroPort": {
            "props.noFameDesc": "ملوانان هنگام یورش [Money] و [Lore] غارت می‌کنند. یک [Lighthouse] اضافه کنید تا از مسیرهای تجاری بزرگ بهره‌برداری کنید."
        },
        "MerchantPort": {
            "texts.desc": "[Sailor02]s گمارده‌شده به این ساختمان، [Money] را با کارایی بیشتری تولید می‌کنند و در برابر رویدادهای حمله کراکن محافظت می‌شوند.",
            "texts.shortDesc": "دسترسی به مسیرهای تجاری بزرگ و تولید سریع‌تر.",
            "props.noFameDesc": "ملوانان هنگام یورش [Money] و [Lore] غارت می‌کنند. یک [Lighthouse] اضافه کنید تا از مسیرهای تجاری بزرگ بهره‌برداری کنید.",
        },
        "TrainingCamp": {
            "upgrades.line0.desc": "سرعت حمله [Warrior]s شما را +::percent_value1:: ::veteran:: افزایش می‌دهد.\n+::value:: به حداکثر [Warband] می‌افزاید."
        },
        "SkirmishCenter": {
            "upgrades.line0.desc": "قدرت حمله [Skirmisher]s شما را +::value1:: ::veteran:: افزایش می‌دهد.\n+::value:: به حداکثر [Warband] می‌افزاید."
        },
        "AxeCenter": {
            "upgrades.line0.desc": "قدرت حمله [AxeWielder]s شما را +::value1:: ::veteran:: افزایش می‌دهد.\n+::value:: به حداکثر [Warband] می‌افزاید."
        },
        "ShieldCenter": {
            "upgrades.line0.desc": "دفاع [ShieldBearer]s شما را +::value1:: ::veteran:: افزایش می‌دهد.\n+::value:: به حداکثر [Warband] می‌افزاید."
        },
        "GuardTower": {
            "upgrades.line0.desc": "قدرت حمله و مقاومت برج را ::percent:: افزایش می‌دهد. برج ::value2:: [MilitaryXP] تولید می‌کند و بر مناطق دورتری اشراف دارد.",
            "upgrades.line1.desc": "قدرت حمله و مقاومت برج را ::percent:: افزایش می‌دهد. برج ::value2:: [MilitaryXP] تولید می‌کند و بر مناطق بسیار دورتری اشراف دارد.",
        },
        "Temple": {
            "props.noFameDesc": "محراب پادشاهان (Altar of Kings) تولید +::value::$icon(Food) +::value2::$icon(Wood) +::value3::$icon(Money) +::value4::$icon(Lore) و همچنین +::value1::$icon(Happy) فراهم می‌کند"
        },
        "Lighthouse": {
            "editor.name": "فانوس دریایی (اسکله دراکار)"
        },
        "AncientBattleground": {
            "texts.flavor": "خاطره نبردهای هولناک با گذر زمان محو می‌شود، اما بقایای قدرتمندی برای کسانی که شایسته‌اش باشند بر جای می‌ماند."
        },
        "LureSacred": {
            "texts.flavor": "مواظب باش خودت آن غذا نشوی!"
        },
        "WatchTower": {
            "upgrades.line0.desc": "قدرت حمله و مقاومت برج را ::percent:: افزایش می‌دهد.",
            "upgrades.line1.desc": "قدرت حمله و مقاومت برج را ::percent:: افزایش می‌دهد.",
        },
        "Archery": {
            "upgrades.line0.desc": "قدرت حمله [Tracker]s شما را +::value1:: ::veteran:: افزایش می‌دهد.\n+::value:: به حداکثر [Warband] می‌افزاید."
        },
        "DragonmenCamp": {
            "upgrades.line0.desc": "+::value::[Warband] به دست آورید و قدرت حمله [Dragonmen]s و [MonsterDragonmen]s خود را ::value1:: افزایش دهید."
        },
        "HealerCamp": {
            "upgrades.line0.desc": "سلامتی [FieldHealer]s شما را +::value1:: ::veteran:: افزایش می‌دهد\n+::value:: به حداکثر [Warband] می‌افزاید."
        },
        "CursedTreasure": {
            "texts.desc": "با گشودن آن، هیولاهای محبوس در این گنجینه آزاد می‌شوند و تمام واحدهای شما در این منطقه تا زمان مرگ، پاداش +::percent_value2:: قدرت حمله دریافت می‌کنند (حداکثر ::percent_value3::)."
        },
        "OwlSeed": {
            "texts.flavor": "بذری از ایگدراسیل توانا که مورد پرستش قبیله جغد است."
        },
        "VikingLoreWonder": {
            "texts.desc": "این بنا را بسازید و به اندازه کافی [Lore] گردآوری کنید تا ارادت خود به خدایان را ثابت کنید. هرچه به مرکز جزیره نزدیک‌تر باشد، نفوذ شما سریع‌تر به تمام قبایل دیگر خواهد رسید.\nپس از ساخته شدن، تولید [Lore] قبیله شما به سوی این یادمان هدایت می‌شود."
        },
        "DeployedCaravan": {
            "texts.desc": "واحدهای گمارده‌شده به [Caravanier]s تبدیل می‌شوند که می‌توانند منابع طبیعی منطقه را جمع‌آوری کنند.\n\n[Caravan] در حالت مستقر ممکن است در صورت حمله آسیب ببیند یا حتی نابود شود."
        },
        "WarriorCamp": {
            "upgrades.line0.desc": "سرعت حمله [Warrior02]s شما را ::percent_value1:: ::veteran:: افزایش می‌دهد\nهمچنین +::value:: [Warband] به دست می‌آورید."
        },
        "ShieldCamp": {
            "upgrades.line0.desc": "دفاع [ShieldBearer02]s شما را ::value1:: ::veteran:: افزایش می‌دهد\nهمچنین +::value:: [Warband] به دست می‌آورید."
        },
        "ArcheryCamp": {
            "upgrades.line0.desc": "قدرت حمله [Bowman]s شما را ::value1:: ::veteran:: افزایش می‌دهد\nهمچنین +::value:: [Warband] به دست می‌آورید."
        },
        "VarangianCamp": {
            "texts.shortDesc": "آموزش واحدهای نظامی نخبه",
            "upgrades.line0.desc": "قدرت حمله [VarangianGuard]s شما را +::value2::، دفاع را +::value4:: و سرعت حمله را +::percent_value6:: افزایش می‌دهد.\nهمچنین +::value:: [Warband] و +::value1:: [VarangianWarband] به دست می‌آورید.",
        },
        "Basilica": {
            "texts.desc": "به ازای هر ::value5::$icon(Fame)، تولید +::value::$icon(Food) +::value2::$icon(Wood) +::value3::$icon(Money) و +::value4::$icon(Faith) و همچنین +::value1::$icon(Happy) فراهم می‌کند.\n[Priest]s گمارده‌شده به صومعه نیز [Fame] تولید می‌کنند.",
            "texts.shortDesc": "تولید [Food]، [Wood]، [Money] و [Faith] وابسته به [Fame]. [Priest]s تولیدکننده [Fame] هستند.",
            "props.noFameDesc": "باسیلیکا (Basilica) تولید +::value::$icon(Food) +::value2::$icon(Wood) +::value3::$icon(Money) +::value4::$icon(Lore) و همچنین +::value1::$icon(Happy) فراهم می‌کند",
        },
        "CaroLoreWonder": {
            "texts.desc": "این بنا را بسازید و به اندازه کافی [Faith] گردآوری کنید تا ارادت خود به خداوند را ثابت کنید. هرچه به مرکز جزیره نزدیک‌تر باشد، نفوذ شما سریع‌تر به تمام قبایل دیگر خواهد رسید.\nپس از ساخته شدن، تولید [Faith] قبیله شما به سوی این یادمان هدایت می‌شود."
        },
        "HippogriffForge": {
            "texts.flavor": "در دل سنگ، جایی که آتش نفس می‌کشد و فولاد به یاد می‌آورد، آتشدان اخگر (Embervault) در انتظار است."
        },
        "TownHall": {
            "upgrades.line0.desc": "به شما امکان می‌دهد سایر ساختمان‌ها را ارتقا دهید. حداکثر [Population] را ::value:: و رشد جمعیت را ::percent1:: افزایش می‌دهد."
        },
        "CarolingianTownHall": {
            "upgrades.line0.desc": "به شما امکان می‌دهد سایر ساختمان‌ها را ارتقا دهید. حداکثر [Population] را ::value:: و رشد جمعیت را ::percent1:: افزایش می‌دهد.",
            "upgrades.line1.desc": "به شما امکان می‌دهد سایر ساختمان‌ها را ارتقا دهید. حداکثر [Warband] را ::value:: و رشد جمعیت را ::percent1:: افزایش می‌دهد.",
        },
        "RuneStone": {
            "texts.caroAdditionalDesc": "یک [Peon] را بگمارید تا به [Priest] تبدیل شود و [Faith] تولید کند.",
            "franceTexts.name": "مِنهیر (Menhir)",
            "franceTexts.desc": "در حالی که قبایل نورس می‌توانند این سنگ‌های باستانی را مطالعه کنند، پادشاهی‌های جنوبی پیرامون آن‌ها بناهای مذهبی می‌سازند که تولید کارگران [Faith] و [Money] در منطقه را به میزان ::percent1:: تحریک می‌کند.",
            "franceTexts.plural.name": "مِنهیرها",
            "franceTexts.flavor": "دانشمند می‌پرسد: «چه کسی؟ چگونه؟ چرا؟». غول پاسخ می‌دهد: «از مسیر بولینگ برو کنار».",
        },
        "Fertility": {
            "texts.desc": "می‌توانید اینجا [Fields] بسازید و [Farmer]s استخدام کنید.",
            "texts.flavor": "هدیه‌ای کوچک از گفیون (Gefjon)، الهه شخم‌زنی.",
            "franceTexts.flavor": "معلوم نیست چرا این زمین محصول بهتری می‌دهد، اما بیایید زیاد سؤال نپرسیم.",
        },
        "DuchyZone": {
            "texts.desc": "ساخت یک [Duchy] در یک منطقه، آن را به یک دوک‌نشین تبدیل می‌کند.\nکارگران تخصصی گمارده‌شده در مناطق دوک‌نشین، منابع و [Happy] کمتری مصرف می‌کنند و در سقف جمعیت شمرده نمی‌شوند، اما نیازمند درآمد [Money] هستند."
        },
        "LavaTile": {
            "texts.desc": "گدازه این منطقه را پوشانده و به هر واحدی که وارد آن شود\nآسیب سوختگی سنگینی وارد خواهد کرد."
        },
        "DeathCamp": {
            "franceTexts.name": "استخوان‌دان (Ossuary)",
            "franceTexts.plural.name": "استخوان‌دان‌ها",
            "franceTexts.flavor": "بقایای رهاشده در اینجا هرگز مراقبت درستی ندیده‌اند. نامردگان ناخشنودند.",
        },
        "Grove": {
            "texts.flavor": "در جشن یول (Yule)، وایکینگ‌ها به طور سنتی درختان همیشه‌سبز بزرگ را با کنده‌کاری، هدایا و غذا می‌آراستند تا بازگشت بهار را شتاب بخشند.",
            "franceTexts.name": "بروسلیاند (Brocéliande)",
            "franceTexts.plural.name": "بروسلیاند",
            "franceTexts.flavor": "اینجا جایی است که پریان، شوالیه‌ها، افسونگران و جادوگران وقتی دنبال کمی ماجراجویی و درام هستند، به آن می‌آیند.",
        },
        "Bifrost": {
            "texts.flavor": "باور بر این است که «بایفراست» (Bifröst) به معنای «راه درخشان» است. این پل همچنین «آسبرو» (Asbru)، یعنی پل آسیر، نامیده می‌شود."
        },
        "BifrostLore": {
            "texts.desc": "ابتدا باید منطقه آن را تصرف کنید، سپس برای فعال‌سازی این پل افسانه‌ای، [Lore] یا [Faith] گردآوری نمایید."
        },
        "SandwormDen": {
            "texts.desc": "دهانه تونلی که توسط [Sandworm] حفر شده است.\n\nبستن آن با یک [::scout::] یا باعث پدیدار شدن یکی از آن‌ها می‌شود و یا ::loot:: به شما پاداش می‌دهد."
        },
        "NidavellirGate": {
            "texts.flavor": "با نزدیک شدن به در، صدای ضربه‌ها و فریادهایی را می‌شنوید که در تونل‌ها می‌پیچد... لابد یکی کلنگش را انداخته."
        },
        "FountainFame": {
            "texts.caroAdditionalDesc": "یک [Peon] را بگمارید تا به [Priest] تبدیل شود و [Faith] تولید کند. آن‌ها ممکن است دانش جدیدی از قبیله دیگر کشف کنند (برای پیروزی ایمان محاسبه نمی‌شود)."
        },
        "CeremonialBonfire": {
            "texts.desc": "آتش آیینی در مکانی مقدس ساخته می‌شود که ::value:: [Lore] تولید می‌کند.\nهمگان می‌توانند با ارسال [Wood]\nدر ساخت آن مشارکت کنند!"
        },
        "SacredStoneEco": {
            "texts.desc": "سنگی رگه‌دار از طلا که به برکت فریر (Freyr)، خدای ثروت، آغشته است و شکوفایی می‌پراکند.\nهر سنگ تحت کنترل، روابط با میکلاگارد (Miklagard) را به میزان <b>::percent_value_precise:: </b> بهبود می‌بخشد (پاداش فعلی <b>::percent_value_precise1::</b>). کنترل تمام سنگ‌ها، زمان انتظار هدیه میکلاگارد را نصف می‌کند."
        },
        "SacredStoneFame": {
            "texts.desc": "سنگی درخشان مزین به داستان‌های قهرمانان حماسی، در بزرگداشت جنگجویان اسکیالدما (Skjaldmö).\nهر سنگ تحت کنترل، کسب [Fame] را به میزان <b>::percent_value::</b> افزایش می‌دهد (پاداش فعلی <b>::percent_value1::</b>). کنترل تمام سنگ‌ها، هزینه‌های تصرف و [::monument::] را به میزان <b>::percent_value2::</b> کاهش می‌دهد."
        },
        "SacredStoneLore": {
            "texts.desc": "سنگی سرشار از رون که اسرار خدایان و رون‌خوانان را زمزمه می‌کند و خرد میمیر (Mímir) را جاری می‌سازد.\nهر سنگ تحت کنترل، تولید دانش/ایمان را به میزان <b>::percent_value::</b> افزایش می‌دهد (پاداش فعلی <b>::percent_value1::</b>). کنترل تمام سنگ‌ها باعث می‌شود [VikingLoreWonder] صرف‌نظر از مکانش، طوری محاسبه شود که گویی در مرکز نقشه قرار گرفته است."
        },
        "SacredStoneMilitary": {
            "texts.desc": "سنگی به رنگ خاکستری آهنین با رون‌های جنگی زرشکی که قدرت تیر (Tyr) را می‌تاباند.\nهر سنگ تحت کنترل، <b>::percent_value::</b> قدرت حمله، دفاع و سلامتی به واحدهای نظامی می‌بخشد (پاداش فعلی <b>::percent_value1::</b>). کنترل تمام سنگ‌ها، واحدهای شما را <b>خارج از نبرد</b> درمان می‌کند."
        },
        "RelicHammer": {
            "texts.plural.name": "میولنیرها"
        },
        "RelicPot": {
            "texts.plural.name": "خمره‌های گفیون"
        },
        "RelicPillar": {
            "texts.plural.name": "یورمونرها"
        },
        "RelicStag": {
            "texts.plural.name": "هلیدسکیالف‌ها"
        },
        "RelicGoat": {
            "texts.plural.name": "الدهریمنیرها"
        },
        "RelicWolf": {
            "texts.plural.name": "شیپورهای ماناگارم"
        },
        "RelicRaven": {
            "texts.plural.name": "ناگلفارها"
        },
        "RelicBear": {
            "texts.plural.name": "غلاف‌های گرام"
        },
        "RelicBoar": {
            "texts.plural.name": "نقاب‌های گولین‌بورستی"
        },
        "RelicSnake": {
            "texts.plural.name": "گونگنیرها"
        },
        "RelicDragon": {
            "texts.plural.name": "جمجمه‌های هرونگنیر"
        },
        "RelicHorse": {
            "texts.plural.name": "داینسلیف و تیرفینگ‌ها"
        },
        "RelicKraken": {
            "texts.plural.name": "اداهای وُر"
        },
        "RelicOx": {
            "texts.plural.name": "آگیرها"
        },
        "RelicLynx": {
            "texts.plural.name": "گلایپنیرها"
        },
        "RelicSquirrel": {
            "texts.plural.name": "ریشه‌های ایگدراسیل"
        },
        "RelicRat": {
            "texts.plural.name": "شعله‌های موسپلهایم"
        },
        "RelicEagle": {
            "texts.flavor": "احتمالاً یکی از خویشاوندان ودرفولنیر (Vedrfolnir).",
            "texts.plural.name": "عتیقه‌های عقاب",
        },
        "RelicOwl": {
            "texts.flavor": "داستان‌های بسیاری درباره مردمی هست که در این جنگل‌ها گم شدند، گویی جنگل زنده بود و رشد می‌کرد و راه‌ها را پشت سرشان می‌بست...",
            "texts.plural.name": "عتیقه‌های جغد",
        },
        "RelicPack": {
            "texts.flavor": "کولدولف (Kveldulf) برسرکری نامدار بود که گفته می‌شد شب‌ها به گرگ تبدیل می‌شود. برخی می‌گویند افسانه او الهام‌بخش داستان گرگینه‌ها بوده است.",
            "texts.plural.name": "رداهای کولدولف",
        },
        "RelicTurtle": {
            "texts.flavor": "انگار این حلقه صدایت می‌زند. انگار برای خودش صدایی دارد.\nدوباره بگو این را کجا پیدا کردی؟",
            "texts.plural.name": "حلقه‌های آندوارانات",
        },
        "RelicHippo": {
            "texts.flavor": "یادگاری از نبردهای جنوب که به شمال آورده شد و در چوب و آهن جانی دوباره یافت. زمخت، اما در فاصله نزدیک کوبنده."
        },
        "RelicPhilosopher": {
            "texts.flavor": "زندگی چیزهای مهم‌تری از پول دارد. از سوی دیگر، مرگ..."
        },
        "RelicFaith": {
            "texts.flavor": "۱۰۰٪ افرادی که پیمان سکوت می‌بندند، دیگر هرگز صدای شکایتشان شنیده نمی‌شود. رضایت تضمینی."
        },
        "BigSword": {
            "texts.desc": "روستاییان خود را بگمارید تا به [RuneMaster]s تبدیل شوند. تمام [!RuneMaster]s در این منطقه ::percent:: [Lore] بیشتری تولید خواهند کرد.",
            "texts.caroAdditionalDesc": "[Peon]s خود را بگمارید تا به [Priest]s تبدیل شوند. تمام [!Priest]s در این منطقه ::percent:: [Faith] بیشتری تولید خواهند کرد.",
            "franceTexts.name": "دوراندال (Durandal)",
            "franceTexts.desc": "در حالی که قبایل نورس می‌توانند این شمشیر باستانی را مطالعه کنند، پادشاهی‌های جنوبی می‌توانند پیرامون آن بناهای مذهبی بسازند که تولید کارگران [Faith] و [Money] را به میزان ::percent1:: تحریک می‌کند.",
            "franceTexts.flavor": "وقتی رولان (Roland) شمشیر افسانه‌ای خود را اینجا رها کرد، کاملاً مطمئن بود که هیچ‌کس نخواهد توانست آن را با خود ببرد.",
        },
        "Helheim": {
            "texts.desc": "این دروازه نورث‌گارد را به هلهایم، قلمرو مردگان، متصل می‌کند. [Valkyrie]s از آن بیرون می‌آیند تا زمانی که سرانجام مهروموم شود.\n\n[Valkyrie]s حاضر در این منطقه مستقیماً به قلمرو مردگان بازگردانده می‌شوند و به عنوان کشته‌شده محسوب نمی‌شوند. آن‌ها [MilitaryXP] نمی‌دهند و هیچ اثر مرتبطی را فعال نمی‌کنند.",
            "franceTexts.desc": "در این پوداب، دری گشوده به سوی قلمرو مردگان قرار دارد.\n\n[Valkyrie]s حاضر در این منطقه مستقیماً به قلمرو مردگان بازگردانده می‌شوند و به عنوان کشته‌شده محسوب نمی‌شوند. آن‌ها [MilitaryXP] نمی‌دهند و هیچ اثر مرتبطی را فعال نمی‌کنند.",
        },
        "RelicGeneric": {
            "texts.plural.name": "عتیقه‌ها"
        },
        "RelicShield": {
            "texts.plural.name": "سوالین‌ها"
        },
        "RelicCup": {
            "texts.plural.name": "براگافول‌ها"
        },
    },
    "clan": {
        "Stoat": {
            "props.additionalDesc": "پادشاهی به هر دو عتیقه‌های پایه وایکینگ‌ها و پادشاهی دسترسی دارد."
        }
    },
    "seasonEvent": {
        "CrossVidarFinal": {
            "news.desc": "هم‌اکنون در دسترس است\n«صلیب ویدار» (The Cross of Vidar)، بسته الحاقی بزرگ و جدید نورث‌گارد هم‌اکنون در دسترس است!\nاین بسته الحاقی یک کارزار داستانی جدید پس از وقایع نخستین کارزار، سامانه‌های به‌روزرسانی‌شده و مکانیک‌های تازه گیم‌پلی را با معرفی یک جناح جدید به ارمغان می‌آورد: پادشاهی نوستریا (Kingdom of Neustria)."
        }
    },
}
