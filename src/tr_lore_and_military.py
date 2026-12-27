# -*- coding: utf-8 -*-
"""
Phase 3 Persian translations for ALL 155 Lore techs & Blessings (completing 199/199 tech entries)
and ALL 35 Military Path / Hunting Board / Draconic military abilities.
Uses crisp Persian labels on tight Lore buttons (max-width: 122px) + Wikipedia-style
«نام فارسی» (English Name) in descriptions and directly on wide Military Path rows!
"""

LORE_TECHS_FA = {
    # === Core Generic Lore Tree ===
    "Lumber": {
        "name": "تبرهای تیز",
        "desc": "«تبرهای تیز» (Sharp Axes): هیزم‌شکن‌های شما ::percent:: چوب بیشتری تولید می‌کنند.",
    },
    "Weaponsmith": {
        "name": "سلاح‌سازی",
        "desc": "«سلاح‌سازی» (Weaponsmith): قدرت حمله همه نیروهای نظامی شما را ::percent:: افزایش می‌دهد.",
    },
    "Mining": {
        "name": "کارایی معدن",
        "desc": "«کارایی معدن» (Mining Efficiency): [Miner]s سنگ معدن را ::percent:: سریع‌تر استخراج می‌کنند.",
    },
    "Colonize": {
        "name": "تصرف قلمرو",
        "desc": "«تصرف قلمرو» (Colonization): میزان [Food] لازم برای تصرف هر منطقه را ::inv_percent:: کاهش می‌دهد.",
    },
    "BetterSilo": {
        "name": "ریشه‌کنی",
        "desc": "«ریشه‌کنی» (Eradication): [FoodSilo]s پاداش ::percent:: تولید [Food] می‌گیرند و هزینه ارتقای [FoodSilo] به میزان ::percent_value1:: کاهش می‌یابد.",
    },
    "Coats": {
        "name": "پالتوهای خز",
        "desc": "«پالتوهای خز» (Fur Coats): نیروهای شما دیگر در فصل زمستان دچار کاهش قدرت نمی‌شوند.",
    },
    "Defense": {
        "name": "راهبرد دفاعی",
        "desc": "«راهبرد دفاعی» (Defensive Strategy): قدرت حمله غیرنظامیان و مقاومت [WatchTower]s شما را ::percent:: افزایش می‌دهد.",
    },
    "Drakkars": {
        "name": "کشتی‌سازی",
        "desc": "«کشتی‌سازی» (Shipbuilding): تولید منابع [Sailor]s را ::percent:: افزایش می‌دهد.",
    },
    "Coinage": {
        "name": "ضرب سکه",
        "desc": "«ضرب سکه» (Coinage): [Merchant]s شما ::percent:: [Money] بیشتری تولید می‌کنند.",
    },
    "MrSmith": {
        "name": "چرخ سنگ‌ساب",
        "desc": "«چرخ سنگ‌ساب» (Grinding Wheel): [Smithy]s جایگاه ساختمانی اشغال نمی‌کنند و به کارگران منطقه ::percent:: پاداش تولید اضافی می‌دهند.",
    },
    "Fortnite": {
        "name": "میسی دومینیسی",
        "desc": "«میسی دومینیسی» (Missi dominici): غیرنظامیان در منطقه‌ای تحت حفاظت [Lord] به میزان +::percent:: دفاع می‌گیرند.",
    },
    "NavalMastery": {
        "name": "امپوریا (Emporia)",
        "desc": "«امپوریا» (Emporia): تکامل بعدی [CaroPort] رایگان است و تولید [Sailor02]s به میزان +۲۰٪ افزایش می‌یابد.",
    },
    "EconomicWarfaire": {
        "name": "ویا رجیا (Via Regia)",
        "desc": "«ویا رجیا» (Via Regia): تکامل بعدی [KrownPicker] شما رایگان است.",
    },
    "Recruit": {
        "name": "سربازگیری",
        "desc": "«سربازگیری» (Recruitment): سرعت رشد جمعیت را به‌طور دائمی ::percent0:: افزایش می‌دهد. به ازای هر نیروی کشته‌شده یا قربانی‌شده از قبیله، به مدت ::value2:: ماه ::percent_value1:: سرعت اضافی می‌گیرید (حداکثر ::percent_value3::).",
    },
    "Medecine": {
        "name": "پزشکی",
        "desc": "«پزشکی» (Medicine): نیروهای درمانگر ::percent:: سریع‌تر درمان می‌کنند.",
    },
    "MilitaryStrategy": {
        "name": "راهبرد نظامی",
        "desc": "«راهبرد نظامی» (Military Strategy): نیروهای نظامی به ازای هر نوع نیروی نظامی دوست در منطقه +::percent_value:: حمله می‌گیرند (حداکثر +::percent_value1::).",
    },
    "Security": {
        "name": "احساس امنیت",
        "desc": "«احساس امنیت» (Feeling Safe): در صورت داشتن [Hero01] به میزان +::value:: [Happy] و به ازای هر اردوگاه نظامی ارتقایافته +::value1:: [Happy] می‌گیرید.",
        "firstNameDesc": "«احساس امنیت» (Feeling Safe): در صورت داشتن [Hero01] به میزان +::value:: [Happy] و به ازای هر اردوگاه نظامی ارتقایافته +::value1:: [Happy] می‌گیرید.",
    },
    "Knowledge": {
        "name": "فرهیختگی",
        "desc": "«فرهیختگی» (Erudition): تولید [RuneMaster] را ::percent:: افزایش می‌دهد و [CarvedStone] بعدی شما رایگان است.",
    },
    "Upgrades": {
        "name": "استادی در نجاری",
        "desc": "«استادی در نجاری» (Carpentry Mastery): هزینه ارتقای ساختمان‌ها را ::inv_percent:: و هزینه نگهداری بناهای ارتقایافته را ::inv_percent1:: کاهش می‌دهد.",
    },
    "Appropriation": {
        "name": "اسکریپتوریا",
        "desc": "«اسکریپتوریا» (Scriptoria): ساخت [Church] در منطقه دارای اثر وایکینگی [Stone] نمی‌خواهد. تولید [Faith] در همسایگی جناح بی‌طرف یا قبیله، رابطه با آن‌ها را بهبود می‌دهد.",
    },
    "HeartStone": {
        "name": "سنگ اجاق",
        "desc": "«سنگ اجاق» (Hearthstone): مصرف اضافی هیزم در زمستان را ::inv_percent:: و جریمه غذای زمستان را ::inv_percent1:: کاهش می‌دهد.",
    },
    "SlotGrowth": {
        "name": "مردمان شاد",
        "desc": "«مردمان شاد» (Shiny Happy People): نیاز به شادی بر اساس جمعیت شما -::inv_percent:: کاهش می‌یابد.",
    },
    "Heroes": {
        "name": "قهرمانان افسانه‌ای",
        "desc": "«قهرمانان افسانه‌ای» (Legendary Heroes): حمله و دفاع [Hero01] شما را ::percent:: افزایش می‌دهد.",
    },
    "MonsterSlayer": {
        "name": "هیولاکش",
        "desc": "«هیولاکش» (Monster Slayer): حمله نیروهای نظامی را برابر نیروهای اژدهایی ::percent2:: و برابر سایر جانوران عرفانی ::percent:: افزایش می‌دهد و کسب ::xp_type:: از کشتن آن‌ها را ::percent_value1:: بیشتر می‌کند.",
    },
    "Negociate": {
        "name": "مذاکره",
        "desc": "«مذاکره» (Negotiation): قیمت‌ها در [MarketPlace] را ::inv_percent:: کاهش می‌دهد و شارژ مجدد موجودی ::percent1:: سریع‌تر می‌شود.",
    },
    "SlotWealth": {
        "name": "کاروان تجاری",
        "desc": "«کاروان تجاری» (Trading Caravan): مسیرهای تجاری ::percent:: [Money] بیشتری می‌آورند و رابطه با جناح‌های بی‌طرف ::percent1:: سریع‌تر بهبود می‌یابد.",
    },

    # === Wolf Clan Lore ===
    "Ascetic": {
        "name": "جیره میدانی",
        "desc": "«جیره میدانی» (Field Rations): مصرف [Food] نیروهای نظامی شما را ::inv_percent:: کاهش می‌دهد.",
    },
    "Pillage": {
        "name": "غنایم جنگی",
        "desc": "«غنایم جنگی» (Spoils of War): برای هر دشمن کشته‌شده [Money] می‌گیرید.\nنابود کردن یک جناح یا قبیله ::value:: [MilitaryXP] می‌دهد.",
    },
    "Plunder": {
        "name": "غارت",
        "desc": "«غارت» (Plunder): هنگام آزادسازی یک منطقه از دست دشمن، نیروهای شما در آن منطقه +::percent:: سلامتی بازیابی می‌کنند.",
    },
    "Conqueror": {
        "name": "مهاجم",
        "desc": "«مهاجم» (Invader): قدرت نظامی شما برابر [WatchTower]s را ::percent:: افزایش داده و آزادسازی مناطق را ::inv_percent1:: سریع‌تر می‌کند.",
    },
    "Threats": {
        "name": "تهدیدهای پنهان",
        "desc": "«تهدیدهای پنهان» (Veiled Threats): با داشتن [Hero01]، درآمد [Money] مسیرهای تجاری ::percent:: بیشتر می‌شود.\nپس از مرگ [Hero01]، استخدام دوباره او -::inv_percent1:: [Money] کمتر و بدون [Iron] است.\nحتی در زمان جنگ هم می‌توانید تجارت کنید.",
    },

    # === Stag Clan Lore ===
    "BuildingUpkeep": {
        "name": "نگهداری غذا",
        "desc": "«نگهداری غذا» (Food Preservation): به ازای هر [FoodSilo] به میزان +::value1:: [Food] (و در صورت ارتقا +::value::) به دست می‌آورید.",
    },
    "HeroEmblem": {
        "name": "نشان قهرمان",
        "desc": "«نشان قهرمان» (Hero Emblem): هزینه [Stone] برای ساخت [Temple] به ::value2:: کاهش می‌یابد و +::value:: [Happy] و [Fame] تولید می‌کند.",
    },
    "ProudStag": {
        "name": "جوان و مغرور",
        "desc": "«جوان و مغرور» (Young and Proud): قدرت حمله نیروهای نظامی را به ازای هر منطقه تحت کنترل شما ::percent_value:: افزایش می‌دهد. (::details::)",
    },
    "GreatDeeds": {
        "name": "ارزش کارهای بزرگ",
        "desc": "«ارزش کارهای بزرگ» (The Value of Great Deeds): خنیاگران +::value:: [Money] تولید می‌کنند.\nبهبود ابزار خنیاگران رایگان است و زمان آهنگری بر ::value1:: تقسیم می‌شود.",
    },
    "GloryClan": {
        "name": "شکوه قبیله",
        "desc": "«شکوه قبیله» (Glory of the Clan): [Fame] فعلی و آینده شما را ::percent:: افزایش می‌دهد.\nبه ازای هر ::value2:: [Fame]، سود مسیرهای تجاری ::percent1:: بیشتر و لطف [OutsidersFaction] به میزان ::percent1:: سریع‌تر می‌رسد (حداکثر ::inv_percent3::).",
    },

    # === Goat Clan Lore ===
    "MoreAssign": {
        "name": "سخت‌کوش",
        "desc": "«سخت‌کوش» (Industrious): می‌توانید ::value:: [Sheep]s بیشتر در هر [Sheepfold] نگهداری کنید.",
    },
    "FreeTools": {
        "name": "ابزارهای یدکی",
        "desc": "«ابزارهای یدکی» (Spare Tools): بهبود ابزارها دیگر نیازی به [Iron] ندارد.",
    },
    "MoreBuildings": {
        "name": "رفاهیات",
        "desc": "«رفاهیات» (Amenities): هزینه توسعه هر منطقه ::inv_percent:: کاهش می‌یابد.\nبه‌طور دوره‌ای، آغلی که ۲ [Sheep]s دارد یک [Sheep] جدید پدید می‌آورد.",
    },
    "Barricades": {
        "name": "تجارت پشم",
        "desc": "«تجارت پشم» (Wool Trade): [Sheep]s در [Sheepfold]s به شما +::value:: [Money] می‌دهند.\n[Sheep]s را می‌توان برای ::value1:: [Money] قربانی کرد.",
    },
    "FoodTrade": {
        "name": "تجارت غذا",
        "desc": "«تجارت غذا» (Food Trade): تجارت غذا درآمد [Money] مسیرهای تجاری را ::percent:: (و در مناطق دارای منبع طبیعی غذا ::percent1::) بیشتر می‌کند.\nتجارت با [GiantFaction] به میزان +::percent:: رابطه بیشتری می‌دهد.",
    },

    # === Raven Clan Lore ===
    "Rangers": {
        "name": "جنگلبانان",
        "desc": "«جنگلبانان» (Rangers): سرعت کاوش ::percent:: بیشتر می‌شود. دیده‌بانان ::percent1:: کمتر [Food] مصرف کرده و هنگام کاوش آسیب نمی‌بینند.",
    },
    "MilitaryFunds": {
        "name": "ارتقای تجهیزات",
        "desc": "«ارتقای تجهیزات» (Gear Upgrade): به ازای هر [Sailor] یا [Merchant] فعال، ::percent_value:: قدرت حمله و دفاع می‌گیرید. (::details::)",
    },
    "GreatExplorers": {
        "name": "جهانگردان",
        "desc": "«جهانگردان» (Journeymen): بر پایه تعداد مناطقی که کاوش کرده‌اید، [Happy] شما افزایش می‌یابد.",
    },
    "Wealth": {
        "name": "کالاهای کمیاب",
        "desc": "«کالاهای کمیاب» (Exotic Goods): تولید منابع [Sailor]s را ::percent:: افزایش می‌دهد.\nمسیرهای تجاری با [OutsidersFaction] به میزان +::value1:: [Happy] می‌دهند.",
    },
    "Negociators": {
        "name": "مذاکره‌کنندگان",
        "desc": "«مذاکره‌کنندگان» (Negotiators): [Merchant]s شما ::percent2:: [Money] بیشتر تولید می‌کنند.\nقیمت‌های [MarketPlace] به میزان ::inv_percent:: کاهش یافته و ::inv_percent1:: منابع کمتری در مسیرهای تجاری می‌فرستید.",
    },

    # === Bear Clan Lore ===
    "Hibernate": {
        "name": "خواب زمستانی",
        "desc": "«خواب زمستانی» (Hibernation): سلامتی اعضای غیربیمار قبیله در زمستان و درون قلمرو متحد بازیابی می‌شود.",
    },
    "LandProtect": {
        "name": "محافظ سرزمین",
        "desc": "«محافظ سرزمین» (Protector of the Land): به ازای هر منطقه دارای دست‌کم یک اردوگاه نظامی، +::value:: [Happy] می‌گیرید.",
    },
    "ShieldMaster": {
        "name": "استادی سپر",
        "desc": "«استادی سپر» (Shield Mastery): آهنگری سلاح [ShieldBearer]s رایگان است.\nمقاومت همه نیروهای نظامی ::percent:: افزایش می‌یابد.",
    },
    "Harpoons": {
        "name": "نیزه‌های ماهیگیری",
        "desc": "«نیزه‌های ماهیگیری» (Harpoons): تولید [Fish] به میزان ::percent:: افزایش یافته و می‌توانید ::value1:: [Fisherman]s بیشتر بگمارید.",
    },
    "WinterFestival": {
        "name": "جشنواره زمستان",
        "desc": "«جشنواره زمستان» (Winter Festival): در زمستان مصرف [Food] به میزان ۳۰٪ کاهش یافته و همه تولیدات غیر از [Food] به میزان +::percent1:: افزایش می‌یابند.",
    },

    # === Boar Clan Lore ===
    "Bartering": {
        "name": "مبادله کالا",
        "desc": "«مبادله کالا» (Bartering): جناح‌های بی‌طرف هر منبعی را می‌پذیرند و با تجارت با آن‌ها +::value:: [Happy] می‌گیرید.\nمسیرهای تجاری با آن‌ها +::percent1:: [Money] و رابطه بیشتری می‌دهد.",
    },
    "LayLayLand": {
        "name": "شناخت طبیعت",
        "desc": "«شناخت طبیعت» (Lay of the Land): خصومت محیط ::inv_percent:: کمتر می‌شود و تولید غیرروستاییان در [Grove]s، [MarshBuilding]s یا [Shoal]s به میزان +::percent1:: افزایش می‌یابد.\nمی‌توانید [WolvesCave]s و [Foxhole]s پاکسازی‌نشده را تصرف کنید.",
    },
    "SimpleLiving": {
        "name": "ساده‌زیستی",
        "desc": "«ساده‌زیستی» (Simple Living): هزینه ساخت بناها ::percent:: چوب می‌شود.",
    },
    "Herbalism": {
        "name": "گیاه‌درمانی",
        "desc": "«گیاه‌درمانی» (Herbalism): هر [Mender] فعال +::percent:: تولید در منطقه [MenderHut] (+::percent2:: برای [Lore]) می‌دهد و سرعت درمان [Mender]s را ::percent1:: بیشتر می‌کند.",
    },
    "Handiwork": {
        "name": "صنایع دستی",
        "desc": "«صنایع دستی» (Handiwork): ساختمان‌های ارتقانیافته +::percent:: تولید می‌گیرند و هزینه نگهداری بناها -::inv_percent1:: کاهش می‌یابد.",
    },
    "Legacy": {
        "name": "میراث نیاکان",
        "desc": "«میراث نیاکان» (Legacy): [Happy] و بازده تولید [Temple] را +::percent:: افزایش می‌دهد.",
    },
    "Osmosis": {
        "name": "هم‌زیستی",
        "desc": "«هم‌زیستی» (Osmosis): به ازای هر ::value2:: منطقه تصرف‌شده ::value1:: [Happy] و از مناطق دارای [Grove]s، [MarshBuilding]s یا [Shoal]s به میزان ::value:: [Happy] می‌گیرید.",
    },

    # === Snake Clan Lore ===
    "BlackMarket": {
        "name": "بازار سیاه",
        "desc": "«بازار سیاه» (Black Market): [Merchant]s به میزان +::percent:: [Money] بیشتر تولید می‌کنند و در زمان جنگ هم می‌توانید تجارت کنید.\nهنگام استفاده از [CanHide] در مناطق جناح‌های بی‌طرف، منابع ارسالی به آن‌ها را می‌دزدید.",
    },
    "StolenLore": {
        "name": "دانش دزدیده‌شده",
        "desc": "«دانش دزدیده‌شده» (Stolen Lore): دانش دیگر قبایل را می‌دزدد.",
    },
    "Guerilla": {
        "name": "جنگ چریکی",
        "desc": "«جنگ چریکی» (Guerilla Tactics): به ازای هر نیروی کشته‌شده یا ازدست‌رفته در قلمرو دشمن، حمله نیروهای نظامی به‌طور دائمی +::percent_precise:: افزایش می‌یابد (::details::) و در ::value3:: ثانیه نخست نبرد ::percent2:: مؤثرتر است.",
    },
    "Rapacious": {
        "name": "بهره‌کشی حریصانه",
        "desc": "«بهره‌کشی حریصانه» (Rapacious Exploitation): نیروهای نظامی در مناطق سوزان [ScorchedEarth] منابع جمع کرده و درمان می‌شوند.\nتصرف مناطق سوزان ::inv_percent4:: ارزان‌تر است.",
    },
    "UnderPressure": {
        "name": "زیر فشار",
        "desc": "«زیر فشار» (Under Pressure): [Skirmisher]s می‌توانند به خانه‌ها و ساختمان‌های تولیدی دشمن حمله کرده و منابعشان را بدزدند.",
    },

    # === Dragon Clan Lore ===
    "WinnerSide": {
        "name": "خشم اژدها",
        "desc": "«خشم اژدها» (Draconic Rage): نیروهای اژدهایی ::percent_value:: قدرت حمله بیشتری دارند.\nبا داشتن ظرفیت [Warband] و حضور [Hero01]، نیروهای اسیرشده شانس تبدیل به [Dragonmen] را دارند.",
    },
    "BloodTears": {
        "name": "خون و عرق و اشک",
        "desc": "«خون و عرق و اشک» (Blood, Sweat & Tears): می‌توانید ::value:: [Slave]s اضافی به بناهای تولیدی بگمارید.\n[Slave]s در بناهای ارتقایافته تولید کارگران متخصص را ::percent1:: افزایش می‌دهند.",
    },
    "Capture": {
        "name": "اسارت",
        "desc": "«اسارت» (Capture): نیروهای نظامی شانس اسیر کردن نیروهای کشته‌شده جناح‌های بی‌طرف را دارند.\nبا حضور [Hero01] در منطقه، شانس اسارت ::percent:: بیشتر می‌شود.",
    },
    "SlaveTrade": {
        "name": "تجارت برده",
        "desc": "«تجارت برده» (Thrall Trade): [Slave]s به میزان ::inv_percent:: ارزان‌ترند، نوار [Blood] به میزان ::inv_percent1:: کندتر خالی می‌شود و قیمت [Slave]s پنج درصد سریع‌تر پایین می‌آید.",
    },
    "Frenzy": {
        "name": "جنون اژدهایی",
        "desc": "«جنون اژدهایی» (Draconic Frenzy): +::percent_value:: قدرت حمله برای نیروی نظامی تنها در یک منطقه (به ازای هر نیروی اضافی نصف می‌شود).",
    },

    # === Horse Clan Lore ===
    "Metalcraft": {
        "name": "آتش وولوند",
        "desc": "«آتش وولوند» (Völund Fire): ساخت ابزارها، سلاح‌ها و عتیقه‌ها [Fame] می‌دهد.\nابزارهای ساخته‌شده +::percent3:: پاداش تولید اضافی می‌دهند.",
    },
    "BFTower": {
        "name": "برج بزرگ",
        "desc": "«برج بزرگ» (Great Tower): برج‌های ارتقایافته با +::percent:: حمله و +::percent1:: مقاومت به برج بزرگ تبدیل می‌شوند.\n::value2:: ارتقای بعدی برج‌ها رایگان است.",
    },
    "Excavation": {
        "name": "حفاری",
        "desc": "«حفاری» (Excavation): هر سنگ معدن استخراج‌شده ::value0:: [Lore] به شما می‌دهد.",
    },
    "AncestralInfluence": {
        "name": "نفوذ نیاکان",
        "desc": "«نفوذ نیاکان» (Ancestral Influence): عتیقه‌ها جایگاه ساختمانی نمی‌گیرند و می‌توانید یک عتیقه اضافی بسازید (حداکثر ۱ در هر منطقه).\nزمان ساخت عتیقه ::inv_percent:: کمتر می‌شود.",
    },
    "QualityLife": {
        "name": "کیفیت زندگی",
        "desc": "«کیفیت زندگی» (Quality of Life): ::value:: [Happy] به ازای هر منطقه دارای ساختمان‌های غیرنظامی ارتقایافته (جز خانه‌ها).",
    },

    # === Kraken Clan Lore ===
    "NearTheSea": {
        "name": "نزدیک روح دریا",
        "desc": "«نزدیک روح دریا» (Near The Sea Spirit): مناطق [HighTide] به میزان +::value:: [Money]، +::value:: [Prescience] و +::value:: جایگاه ساختمانی اضافی می‌دهند.",
    },
    "EndlessTide": {
        "name": "جزر و مد بی‌پایان",
        "desc": "«جزر و مد بی‌پایان» (Endless Tide): حمله نیروهای نظامی ::percent2:: بیشتر و هزینه‌شان ::inv_percent:: کمتر می‌شود و اردوگاه‌ها +::value1:: به سقف [Warband] می‌افزایند.\n[Villager]s و [SpecterWarrior]s به میزان ::percent3:: سریع‌تر می‌رسند.",
    },
    "FromBeyond": {
        "name": "دانش ماورایی",
        "desc": "«دانش ماورایی» (Knowledge from Beyond): جایگاه همه جناح‌های بی‌طرف را آشکار می‌کند.\nمسیرهای تجاری با آن‌ها [Lore] و +::percent:: [Money] و رابطه بیشتر می‌دهد.",
    },
    "FreshFish": {
        "name": "تقویت والهالا",
        "desc": "«تقویت والهالا» (Valhalla's Reinforcement): می‌توانید ::value:: [NornArmor] بیشتر داشته باشید.\nبازسازی سلامتی [NornArmor]s و [Kara] به میزان ::percent1:: بیشتر شده و در مناطق [HighTide] هم فعال است.",
    },

    # === Ox Clan Lore ===
    "CityBuilder": {
        "name": "شهرساز",
        "desc": "«شهرساز» (City Builder): توسعه منطقه ::inv_percent2:: ارزان‌تر است. در مناطق توسعه‌یافته، کارگران متخصص +::percent:: تولید و بناها -::inv_percent1:: نگهداری دارند.",
    },
    "MilitaryTraining": {
        "name": "آموزش نظامی",
        "desc": "«آموزش نظامی» (Military Training): هزینه ارتقا و نگهداری [TrainingCamp]s به میزان ::inv_percent1:: کاهش می‌یابد و هر ارتقا ::percent2:: حمله اضافی به نیروی مربوطه می‌دهد.",
    },
    "Hydromel": {
        "name": "یورش وحشیانه",
        "desc": "«یورش وحشیانه» (Ferocious Charge): [Warrior]s با سلاح ارتقایافته توانایی [WarriorCharge] و ::percent:: آسیب اضافی در یورش می‌گیرند.\nآهنگری سلاحشان رایگان و ::percent1:: سریع‌تر است.",
    },
    "InvincibleHero": {
        "name": "توقف‌ناپذیر",
        "desc": "«توقف‌ناپذیر» (Unstoppable): [OxHero] به ازای هر [Artifact] کشف‌شده +::percent:: حمله و دفاع می‌گیرد و با مرگ هر نیرو در منطقه‌اش ::percent_value1:: از جان آن را بازیابی می‌کند.",
    },
    "Warcraft": {
        "name": "هنر جنگ",
        "desc": "«هنر جنگ» (Warcraft): کشتن نیروهای دشمن به شما [Lore] و [Fame] می‌دهد.",
    },

    # === Lynx Clan Lore ===
    "GameDinner": {
        "name": "غنایم فراوانی",
        "desc": "«غنایم فراوانی» (Spoils of Plenty): تا ::value2:: [Lure]s در قلمرو خود برای جذب [SavageDeer]s بگذارید.\nبهبود ابزار [Hunter]s رایگان است و زمان ساخت بر ::value:: تقسیم می‌شود.",
    },
    "ArcheryMastery": {
        "name": "استادی تیراندازی",
        "desc": "«استادی تیراندازی» (Archery Mastery): نخستین [Tracker] شما همیشه رایگان است و هزینه ارتقای [Archery] به میزان ::inv_percent0:: کاهش می‌یابد.",
    },
    "Vitality": {
        "name": "پنجه‌های چابک",
        "desc": "«پنجه‌های چابک» (Nimble Paws): [LynxBrown] و [LynxWhite] به میزان +::percent:: جان بیشتر می‌گیرند و با پرش‌های پیاپی از حملات جاخالی می‌دهند.",
    },
    "Poaching": {
        "name": "شکار غیرمجاز",
        "desc": "«شکار غیرمجاز» (Poaching): می‌توانید [HuntTrophy]s را با ::inv_percent1:: تخفیف از [MarketPlace] بخرید و [Merchant]s به میزان ::percent:: [Money] بیشتری تولید می‌کنند.",
    },
    "ExtraLure": {
        "name": "شکار وحشی",
        "desc": "«شکار وحشی» (The Wild Hunt): حمله همه ارواح حیوانات شما را ::percent:: افزایش می‌دهد و [LynxHero] در منطقه [LureSacred] می‌تواند جانوران شبحی را همراه خود فرابخواند.",
    },

    # === Squirrel Clan Lore ===
    "MakingInterest": {
        "name": "انبارداری",
        "desc": "«انبارداری» (Stockpiling): به ازای هر ::value1:: [Food]/[Wood] در انبار، +::value:: [Food]/[Wood] (حداکثر +::value2::) بدون جریمه زمستان می‌گیرید.\n[FoodSilo]s جایگاه ساختمانی نمی‌گیرند.",
    },
    "CookingMastery": {
        "name": "استادی آشپزی",
        "desc": "«استادی آشپزی» (Cooking Mastery): اثر [Meal] تقویت شده و هزینه [Food] هر [Meal] به میزان ::percent:: کاهش می‌یابد.",
    },
    "Economics": {
        "name": "اقتصاد",
        "desc": "«اقتصاد» (Economics): کل درآمد [Money] به میزان ::percent:: افزایش می‌یابد، هنگام وعده‌های غذایی ::value2:: [Money] می‌گیرید و همه غذاها +::value1:: [Happy] می‌دهند.",
    },
    "KitchenNightmare": {
        "name": "کابوس آشپزخانه",
        "desc": "«کابوس آشپزخانه» (Kitchen Nightmare): استخدام بعدی فرمانده رایگان است و زمان انتظار بازگشت او ::percent:: کمتر می‌شود.",
    },
    "Whispering": {
        "name": "شایعه‌پراکنی",
        "desc": "«شایعه‌پراکنی» (Rumor-mongering): رابطه با همه جناح‌های بی‌طرف در طول زمان بهبود می‌یابد، متحدان بی‌طرف +::percent:: دفاع برابر دشمنانتان می‌گیرند و رشد روابط ::percent_value2:: بیشتر می‌شود.",
    },

    # === Rat Clan Lore ===
    "ChainTasks": {
        "name": "ازدحام",
        "desc": "«ازدحام» (Overcrowding): می‌توانید تا دو ساختمان هم‌نوع (جز [WatchTower]s) در یک منطقه بسازید.",
    },
    "EnforcedEnrollment": {
        "name": "سربازگیری اجباری",
        "desc": "«سربازگیری اجباری» (Enrollment): تبدیل نیروهای زخمی به نیروی نظامی فقط ::percent:: [Money] هزینه دارد.",
    },
    "PainSuppressant": {
        "name": "تسکین درد",
        "desc": "«تسکین درد» (Pain Suppressant): نیروهای زخمی ::percent:: سریع‌تر حرکت کرده و حمله می‌کنند.",
    },
    "BloodTies": {
        "name": "پیوند خونی",
        "desc": "«پیوند خونی» (Blood Ties): [RatMaiden] می‌تواند بخشی از جانش را فدا کند تا همه نیروهای شما در منطقه طی ::value1:: ثانیه درمان شوند.",
    },
    "Invasion": {
        "name": "آتش شفابخش",
        "desc": "«آتش شفابخش» (Healing Fire): هنگام سوختن [Purification]s، نیروهای نزدیک خارج از نبرد درمان می‌شوند (در زمان [Overwork] به میزان ::percent_value1:: کم‌اثرتر).",
    },

    # === Eagle Clan Lore ===
    "Scavenger": {
        "name": "جستجوی منابع",
        "desc": "«جستجوی منابع» (Foraging): هنگام بستن [WolvesCave]، [Foxhole]، [DeathCamp] یا تصرف منطقه ویژه، ::percent:: منابع بیشتری می‌گیرید.",
    },
    "Rapine": {
        "name": "تاراج",
        "desc": "«تاراج» (Rapine): اثر استخوانستان (Boneyard) بر مناطق آزادشده دشمن اعمال شده و همه [Hawk]s از بناهای تولیدی دشمن در آن منطقه منابع جمع می‌کنند.",
    },
    "Sentinel": {
        "name": "نگهبان دیده‌بان",
        "desc": "«نگهبان دیده‌بان» (Sentinel): [Falconer]s توانایی [WatchKeeping] می‌گیرند.\n::desc::\n[EagleHero] در نبرد یک [Hawk] فرامی‌خواند.",
    },
    "TrainingField": {
        "name": "میدان تمرین",
        "desc": "«میدان تمرین» (Training Field): با داشتن [Hero01] به میزان +::value1:: [Happy] و به ازای هر منطقه بی‌طرف یا متحدِ همسایه بدون دشمن +::value:: [Happy] می‌گیرید.",
    },
    "BloodEagle": {
        "name": "عقاب خونین",
        "desc": "«عقاب خونین» (Blood Eagle): شاهین‌ها با [Blind] از نیروهای متحد در استخوانستان‌ها محافظت می‌کنند. ::blindDesc::",
    },

    # === Lion & Stoat Clan Lore ===
    "PreventiveStrike": {
        "name": "اوست (Ost)",
        "desc": "«اوست» (Ost): ارتقای بعدی [Outpost] رایگان است و کسب [MilitaryXP] به میزان ::percent_value:: افزایش می‌یابد.",
    },
    "HolyWar": {
        "name": "سرود حماسی",
        "desc": "«سرود حماسی» (Chanson de Geste): کشتن جانوران عرفانی [Faith] تولید می‌کند.",
    },
    "Armory": {
        "name": "فولادکاری",
        "desc": "«فولادکاری» (Steelwork): هر بنای نظامی در منطقه دارای [Smithy]، +::percent_value:: دفاع به نیروهای مربوطه می‌دهد.",
    },
    "AngelicProtection": {
        "name": "شفای معجزه‌آسا",
        "desc": "«شفای معجزه‌آسا» (Miraculous Healing): ساختمان‌های مذهبی متحد، نیروهای نزدیک را به‌آرامی درمان می‌کنند.",
    },
    "SpecializedTraining": {
        "name": "میدان رژه",
        "desc": "«میدان رژه» (Marchfield): ساخت ارتقاهای نظامی ::percent:: کمتر طول می‌کشد و اثرشان بیشتر فعال می‌شود.",
    },
    "BritainMarch": {
        "name": "مرزهای بریتانی",
        "desc": "«مرزهای بریتانی» (Marches of Brittany): [PeasantMilitia]s وارد قلمرو دشمن شده و ارتقای سلاح می‌گیرند، مانند [Peon]s تا زمستان منبعی نمی‌خورند و ::value:: نیروی نخست جزو [Warband] نیستند.",
    },
    "InlandProtection": {
        "name": "حفاظت داخلی",
        "desc": "«حفاظت داخلی» (Inland Protection): [Lord]s آزادانه در قلمرو شما و مناطق مجاور حرکت می‌کنند و تکامل بعدی [Duchy] به [DuchyMilitary] رایگان است.",
    },
    "MutualEffort": {
        "name": "تلاش مشترک",
        "desc": "«تلاش مشترک» (Mutual Effort): مالیات‌های دوک‌نشین (Levies) با کارایی ::percent_value:: به سود متحدانتان نیز عمل می‌کنند.",
    },
    "Decima": {
        "name": "دسیما (Decima)",
        "desc": "«دسیما» (Decima): [Church]s و تکامل‌های آن +::value:: [Money] از کارگران متخصص منطقه خود و مناطق مجاور جمع‌آوری می‌کنند.",
    },
    "Landlords": {
        "name": "اربابان زمین",
        "desc": "«اربابان زمین» (Landlords): [DuchyEco]s به منطقه [DuchyZone] خود +::value:: [Comfort] می‌دهند و تکامل بعدی [Duchy] به [DuchyEco] رایگان است.",
    },

    # === Owl Clan Lore ===
    "CarnivorousFlower": {
        "name": "گیاهان شفابخش",
        "desc": "«گیاهان شفابخش» (Healing Herbs): همه نیروهای منطقه را خارج از نبرد درمان می‌کند و در قلمرو قبیله دیگر، ::owl:: به میزان ::percent_value1:: از [MilitaryXP] آن‌ها را می‌گیرد.",
    },
    "RunicRoots": {
        "name": "حکاکی رون دفاعی",
        "desc": "«حکاکی رون دفاعی» (Protection Rune Carving): هر بنای تولید [Lore] و [Grove] در منطقه +::value:: دفاع به نیروهای نظامی صاحب منطقه می‌دهد.\n::current::",
    },
    "FertileSoils": {
        "name": "خاک حاصل‌خیز",
        "desc": "«خاک حاصل‌خیز» (Fertile Soils): یک [Fertility] در منطقه ساخته و تولید متخصصان را +::percent_value:: افزایش می‌دهد و ::owl:: منابع طبیعی منطقه را جمع می‌کند.",
    },
    "MineralRoots": {
        "name": "چوب آهنین",
        "desc": "«چوب آهنین» (Iron Wood): سنگ‌های معدنی منطقه را به‌تدریج برای ::owl:: یا قبیله هم‌پیمان صاحب منطقه جمع‌آوری می‌کند.",
    },
    "ParasiticSpores": {
        "name": "هاگ‌های افسونگر",
        "desc": "«هاگ‌های افسونگر» (Hypnotic Spores): ::owl:: رابطه خود با قبایل حاضر در منطقه را بهبود می‌دهد و جانوران وحشی منطقه ::percent_value1:: دفاع کمتر گرفته و هرگز به ::owl:: حمله نمی‌کنند.",
    },
    "TerraformingGround": {
        "name": "دگرگونی زمین",
        "desc": "«دگرگونی زمین» (Terraforming Ground): ::owl:: از اثرات غیرفعال (پاسیو) منطقه بهره‌مند می‌شود.",
    },
    "CreepingVines": {
        "name": "پیچک‌های خزنده",
        "desc": "«پیچک‌های خزنده» (Creeping Vines): نیروهای ::owl:: در کنار نیروهای صاحب منطقه ::percent_value:: پاداش حمله می‌گیرند و رابطه دو جناح دیگر بدتر نمی‌شود.",
    },
    "InvasiveVegetables": {
        "name": "گیاهان انگلی",
        "desc": "«گیاهان انگلی» (Parasitic Vegetables): ::owl:: به‌طور دوره‌ای منابع صاحب منطقه را دیده و به ازای هر ::value_precise1:: در انبارشان منبع می‌گیرد و کارگران منطقه -::percent_value:: مصرف کمتری دارند.",
    },
    "ParasiticFruits": {
        "name": "میوه‌های مهاجم",
        "desc": "«میوه‌های مهاجم» (Invasive Fruits): در قلمرو قبیله دیگر، ::owl:: به یکی از دانش‌های ویژه آن‌ها دسترسی می‌یابد و آن قبیله ::percent_value:: از تولید [Lore] قبیله ::owl:: را می‌گیرد.",
    },

    # === Hounds (Pack) Clan Lore ===
    "ApexWarrior": {
        "name": "غریزه گله",
        "desc": "«غریزه گله» (Horde Instinct): وقتی چند برزرکر هم‌نوع کنار هم بجنگند، توانایی‌هایشان قوی‌تر شده و [MilitaryXP] بیشتری می‌گیرند.",
    },
    "LivingLegends": {
        "name": "افسانه‌های زنده",
        "desc": "«افسانه‌های زنده» (Living Legends): ارواح جانوران عرفانی قابل جذب‌اند و شکست دادن هر روح در [BrawlerCamp] هزینه جشن بعدی را ::percent_value:: کاهش می‌دهد (حداکثر ::percent_value1::).",
    },
    "BrawlWork": {
        "name": "نیروی کار سنگین",
        "desc": "«نیروی کار سنگین» (Heavy Workforce): [PackBrawler]s در بناهای تولیدی +::percent_value:: بیشتر از غیرنظامیان تولید کرده و از ابزارهای ساخته‌شده بهره می‌برند.",
    },
    "Bloodthirst": {
        "name": "تشنه خون",
        "desc": "«تشنه خون» (Bloodthirst): هرگاه نیروهای نظامی [MilitaryXP] بگیرند، ::percent_value:: از آن را تا سقف ::percent_value1:: حداکثر جان خود به‌صورت سلامتی بازیابی می‌کنند.",
    },
    "BattlesScars": {
        "name": "زخم‌های نبرد",
        "desc": "«زخم‌های نبرد» (Battle Scars): آزادسازی یک منطقه و حذف قبیله یا جناح دیگر به همه نیروهای شما در منطقه [MilitaryXP] می‌دهد.",
    },

    # === Turtle Clan Lore ===
    "ModularTerritory": {
        "name": "کاوش پیشرفته",
        "desc": "«کاوش پیشرفته» (Advanced Prospection): هرچه منطقه از قلمرو قبیله دورتر باشد تولید [Caravanier]s بیشتر می‌شود و از ابزارهای ساخته‌شده نیز بهره می‌برند.",
    },
    "CaravanSupplies": {
        "name": "زنجیره تدارکات",
        "desc": "«زنجیره تدارکات» (Supply Chain): مصرف نیروهای متحد در منطقه دارای [Caravan] به میزان -::percent_value:: (و برای نیروهای نظامی -::percent_value1::) کاهش می‌یابد.",
    },
    "PrivateArmy": {
        "name": "جبران مضاعف",
        "desc": "«جبران مضاعف» (Overcompensation): سقف سپاه +::value1:: افزایش می‌یابد و با هزینه استخدام بالاتر می‌توان از آن فراتر رفت.",
    },
    "ArmedCaravan": {
        "name": "بازاریابی تهاجمی",
        "desc": "«بازاریابی تهاجمی» (Aggressive Marketing): [DeployedCaravan]s مانند برج‌های دفاعی عمل کرده و از همه پاداش‌های برج بهره می‌برند.",
    },
    "LocalTrading": {
        "name": "صادرات دارایی",
        "desc": "«صادرات دارایی» (Assets Export): [Caravanier]s می‌توانند ::percent_value1:: منابع خود را از مسیر هدیه بفرستند؛ در این حالت [Money] تولید نمی‌کنند.",
    },

    # === Hippogriff Clan Lore ===
    "SharedBonuses": {
        "name": "دمیدن در شعله‌ها",
        "desc": "«دمیدن در شعله‌ها» (Fan the Flames): هنگام آغاز [Ignite] به ازای هر [Brazier] فعال ::value1:: [Fame] می‌گیرید و مدت [Ignite] به میزان ::percent_value:: طولانی‌تر می‌شود.",
    },
    "GoldCast": {
        "name": "اخگر شکوفایی",
        "desc": "«اخگر شکوفایی» (Ember of Prosperity): [Brazier]s فعال ::value:: [Money] (در زمان [Ignite] به میزان ::value1::) تولید می‌کنند و بناهای ارتقایافته همان منطقه ::percent_value2:: تولید بیشتر می‌گیرند.",
    },
    "Characoal": {
        "name": "جرقه آغازین",
        "desc": "«جرقه آغازین» (Kindling Spark): [Brazier] بعدی شما رایگان است.",
    },
    "FurnaceMastery": {
        "name": "استادی کوره",
        "desc": "«استادی کوره» (Furnace Mastery): [Brazier]s جایگاه ساختمانی نمی‌گیرند و مصرف چوب کارگران متخصص منطقه را ::percent_value:: (در زمان [Ignite] دو برابر) کاهش می‌دهند.",
    },
    "MoreBonuses": {
        "name": "شعله رهاشده",
        "desc": "«شعله رهاشده» (Flame Unleashed): [Ignite] همه پاداش‌های موجود در [Brazier]s فعال فعلی را به کار می‌اندازد.",
    },

    # === Blessings & Vows (Bottom row of Lore Tree!) ===
    "FreyaBlessing": {
        "name": "برکت فریا",
        "desc": "«برکت فریا» (Freya's Blessing): افت تولید [Food] در زمستان را ::inv_percent0:: و مصرف [Wood] را ::inv_percent1:: کاهش می‌دهد.",
    },
    "ThorBlessing": {
        "name": "برکت بالدر",
        "desc": "«برکت بالدر» (Baldr's Blessing): به شما ::value:: [Happy] می‌بخشد.",
    },
    "RanBlessing": {
        "name": "برکت ران",
        "desc": "«برکت ران» (Ràn's Blessing): ::value:: [SpecterWarrior]s دریافت می‌کنید و سرعت رشد [SpecterWarrior]s به میزان ::percent1:: بیشتر می‌شود.",
    },
    "LokiBlessing": {
        "name": "برکت یورد",
        "desc": "«برکت یورد» (Jörd's Blessing): به شما ::value0:: [Stone] و ::value1:: [Iron] می‌دهد.",
    },
    "FinalBlessing": {
        "name": "دانش نیاکان",
        "desc": "«دانش نیاکان» (Ancestral Knowledge): برای دستیابی به پیروزی خرد (Wisdom Victory) ضروری است.",
    },
    "VowHunger": {
        "name": "نذر پاکدامنی",
        "desc": "«نذر پاکدامنی» (Vow of Chastity): مصرف [Food] همه نیروها به میزان ::inv_percent:: کاهش می‌یابد.",
    },
    "VowPoverty": {
        "name": "نذر اطاعت",
        "desc": "«نذر اطاعت» (Vow of Obedience): [Comfort] در همه مناطق شما به میزان +::value:: افزایش می‌یابد.",
    },
    "VowDevotion": {
        "name": "نذر قناعت",
        "desc": "«نذر قناعت» (Vow of Poverty): فوراً ::value:: [Stone]، ::value1:: [Iron] و ::value2:: [Money] دریافت می‌کنید.",
    },
    "FinalVow": {
        "name": "حق الهی شاهان",
        "desc": "«حق الهی شاهان» (Divine Right of Kings): برای دستیابی به پیروزی ایمان (Faith Victory) ضروری است.",
    },
    "OwlWealthBlessing": {
        "name": "چشمه میمیسبرونر",
        "desc": "«چشمه میمیسبرونر» (Source of Mimisbrunnr): [OwlHero]2 اثر شاخه‌های دارای دانش جغد در منطقه خود را تقویت می‌کند.",
    },
    "OwlGrowthBlessing": {
        "name": "چشمه هورگلمیر",
        "desc": "«چشمه هورگلمیر» (Source of Hvergelmir): [OwlHero]1 نیروهای نزدیک قبیله را درمان می‌کند.",
    },
    "OwlMightBlessing": {
        "name": "چشمه اورداربرونر",
        "desc": "«چشمه اورداربرونر» (Source of Urdarbrunnr): [OwlHero]0 پاداش همه اردوگاه‌های ارتقایافته شما را به نیروهای نظامی نزدیک می‌بخشد.",
    },
    "OwlFinalBlessing": {
        "name": "قلب ایگدراسیل",
        "desc": "«قلب ایگدراسیل» (Heart of Yggdrasil): [OwlTitan] غول‌پیکر را فرامی‌خواند.",
    },
    "FountainWisdom": {
        "name": "میمیرسبرون",
        "desc": "«میمیرسبرون» (Mimirsbrunn): با برکت [FountainFame] می‌توانید دانشی از یک قبیله دیگر برگزینید.",
    },
    "ConquestFountainRecap": {
        "name": "سرچشمه دانش‌ها",
        "desc": "«سرچشمه همه دانش‌ها» (Source of all Knowledge): از این چشمه تمام دانش‌های عطاشده از سوی خدایان می‌جوشد.",
    },
    "ClanKnowledge": {
        "name": "دانش قبایل",
        "desc": "«دانش قبایل» (Clan Knowledges): دانش سایر قبایل را می‌دزدد؛ ابتدا باید آن‌ها را کشف کنید.",
    },
    "OwlWisdom": {
        "name": "دانش مشترک جغد",
        "desc": "«دانش مشترک جغد» (Owl Shared Knowledge): [Owl] در قلمرو شما دانش کاشته است.",
    },
}

MILITARY_ABILITIES_FA = {
    # === Path 1: Leadership (رهبری) ===
    "Bodyguard": {
        "name": "محافظ (Bodyguard)",
        "desc": "فرمانده شما می‌تواند در یک بنای نظامی، محافظی برای پشتیبانی از خود استخدام کند.",
    },
    "MilitaryTrainer": {
        "name": "رهبر الهام‌بخش\n(Inspiring Leader)",
        "desc": "نیروهای نظامی هم‌منطقه با فرمانده شما [MilitaryXP] تولید می‌کنند (حداکثر ::value1::).",
    },
    "ArmedChief": {
        "name": "بازوی مسلح قبیله\n(Armed Wing of the Clan)",
        "desc": "فرمانده شما از همه سلاح‌های ساخته‌شده بهره می‌برد و به ازای هر سلاح، ::percent_value2:: جان اضافه می‌گیرد.",
    },
    "HeadDefender": {
        "name": "خط مقدم دفاع\n(First Line of Defense)",
        "desc": "فرمانده شما دفاع نیروهایتان در همان منطقه را ::percent:: افزایش می‌دهد.",
    },
    "Rally": {
        "name": "تجمع نیروها (Rally)",
        "desc": "نیروهای نظامی هم‌منطقه با فرمانده به مدت ::value:: ثانیه ::percent1:: سریع‌تر حرکت و حمله می‌کنند.",
    },

    # === Path 2: Guardian (نگهبان) ===
    "BuildGuardTower": {
        "name": "دیده‌بانی (Oversight)",
        "desc": "دسترسی به ساختمان جدید: [GuardTower].\n::towerDesc:: (حداکثر ::value::)",
    },
    "CallToArms": {
        "name": "فراخوان به سلاح (Call To Arms)",
        "desc": "هر ۶ ماه [Militia]s با قایق برای دفاع از قلمرو شما می‌رسند. آن‌ها نمی‌توانند قلمرو متحد را ترک کنند.\nحداکثر ::value1:: [Militia]s می‌توانید داشته باشید.",
    },
    "SuppressingFireTower": {
        "name": "آتش پشتیبانی (Suppressing Fire)",
        "desc": "هر سال یک ارتقای رایگان [GuardTower] دریافت می‌کنید.",
    },
    "SuppressingFireMilitary": {
        "name": "آتش پشتیبانی (Suppressing Fire)",
        "desc": "نیروهای انسانی در منطقه دارای [WatchTower] یا [GuardTower] متحد، +::percent_value:: دفاع می‌گیرند.",
    },
    "Garrison": {
        "name": "پادگان (Garrison)",
        "desc": "هر [WatchTower] به سقف سپاه شما +::value0:: (+::value1:: در صورت ارتقا) می‌افزاید.",
    },
    "HoldTheLine": {
        "name": "مقاومت کنید! (Hold The Line!)",
        "desc": "فرمانده شما می‌تواند [DefensiveSpikes] بگذارد تا به دشمنان واردشده به منطقه آسیب بزند.",
    },

    # === Path 3: Legions (لژیون‌ها) ===
    "FreeMilitaryUpgrade": {
        "name": "بنیان‌های جنگ\n(Foundations of War)",
        "desc": "ارتقای بعدی اردوگاه نظامی شما رایگان است.",
    },
    "WarEffort": {
        "name": "پایگاه نظامی (Military Base)",
        "desc": "حداکثر سقف سپاه شما [MilitaryXP] تولید می‌کند (حداکثر ::value1::).",
    },
    "AsceticUnits": {
        "name": "جیره مشترک (Shared Rations)",
        "desc": "مصرف [Food] نیروهای نظامی پایه به ازای هر نوع نیروی نظامی پایه در منطقه ::percent_value:: کاهش می‌یابد.",
    },
    "ImproveMilitaryUpgrades": {
        "name": "کهنه‌سربازان (Veterans)",
        "desc": "پاداش ارتقای بناهای نظامی به سایر نیروها را ::percent:: افزایش می‌دهد.",
    },
    "BloodBath": {
        "name": "ندای والهالا (Call Of Valhalla)",
        "desc": "در منطقه [Battleground]، نیروهای شما ::percent_value0:: پاداش قدرت حمله و سرعت حمله دارند.",
    },

    # === Lynx Clan: Hunting Board ===
    "GreatHunt": {
        "name": "شکار بزرگ (The Great Hunt)",
        "desc": "از همه جانوران عرفانی غنیمت می‌گیرید و نیروهای نظامی برابر آن‌ها +::percent:: حمله دارند.",
    },
    "ExperiencedHunter": {
        "name": "شکارچیان کارآزموده\n(Experienced Hunters)",
        "desc": "پس از مشارکت در کشتن هر دشمن، حمله نیروهای نظامی تا زمان مرگ ::percent_value:: افزایش می‌یابد (حداکثر +::percent_value1::).",
    },
    "FireArrows": {
        "name": "تیرهای آتشین (Fire Arrows)",
        "desc": "[Tracker]s شما تیرهای آتشین با +::percent1:: آسیب به ساختمان‌ها شلیک می‌کنند و هدف ممکن است طی ::value3:: ثانیه ::value4:: آسیب ببیند.",
    },
    "BrotherlyLove": {
        "name": "خواهر و برادر دلسوز\n(Caring Siblings)",
        "desc": "[LynxBrown] در حضور [LynxWhite] به میزان +::percent:: حمله می‌گیرد.\nدر قلمرو متحد یا کنار [LynxHero] یکدیگر را درمان می‌کنند.",
    },
    "SharpEye": {
        "name": "چشم تیزبین (Sharp Eye)",
        "desc": "[LynxBrown] و [LynxWhite] مناطق ناشناخته را کشف می‌کنند. با ارتقای [ScoutCamp] قلمرو دشمن را آشکار می‌کنند.",
    },
    "CanHide": {
        "name": "پنهان‌کاری (Cloaked)",
        "desc": "تا پیش از اعلان جنگ در منطقه از چشم دشمنان پنهان می‌ماند و میان جانوران وحشی ::inv_percent:: کمتر [Food] مصرف می‌کند.",
    },
    "WildHunter": {
        "name": "شکارچی وحشی (Wild Hunter)",
        "desc": "نیروهای نظامی جریمه تدارکات یا افت قدرت حمله زمستان ندارند.",
    },
    "ProtectiveBrother": {
        "name": "رقابت خواهر و برادری\n(Sibling Rivalry)",
        "desc": "وقتی [LynxBrown] و [LynxWhite] کنار هم باشند، [LynxWhite] به میزان +::percent:: دفاع می‌گیرد و [LynxBrown] غذا تولید می‌کند.",
    },
    "TheWise": {
        "name": "فرزانه (The Wise One)",
        "desc": "[LynxHero] خارج از نبرد +::value:: [Lore] تولید می‌کند.",
    },
    "MultiArrows": {
        "name": "تیر دوتایی (Double Shot)",
        "desc": "[Tracker]s شما ::value1:: تیر اضافه به دشمنان نزدیک هدف اصلی می‌زنند که ::percent_value3:: آسیب وارد می‌کند.",
    },
    "PathComplete": {
        "name": "تکمیل مسیر (Path Complete)",
        "desc": "با هر بار خرید، همه [Tracker]s از فاصله دور +::percent_value:: سرعت حمله، +::percent_value1:: برد و +::percent_value2:: سرعت حرکت می‌گیرند.",
    },

    # === Dragon Clan: Draconic Military Paths ===
    "WarriorSlaves": {
        "name": "خون و زنجیر\n(Blood and Chains)",
        "desc": "[Slave]s و نیروهای اسیرشده [MilitaryXP] تولید می‌کنند (حداکثر ::value1::).",
    },
    "DraconicSpeed": {
        "name": "شتاب اژدهایی (Draconic Haste)",
        "desc": "نیروهای اژدهایی با سلاح ارتقایافته ::percent_value:: سرعت حرکت بیشتر می‌گیرند.",
    },
    "DraconicAbilityBoost": {
        "name": "آهنگری اژدهایی\n(Draconic Smithing)",
        "desc": "[SwirlAttack] در [Dragonmen] به میزان ::percent:: برد بیشتر و [Battlecry] در [MonsterDragonmen] به میزان ::percent1:: برد بیشتر دارد.",
    },
    "DraconicArtsMoney": {
        "name": "پیمان زرین (Goldforged Pact)",
        "desc": "هزینه [Money] نیروهای اژدهایی به میزان ::percent:: کاهش می‌یابد.",
    },
    "DraconicArtsEssence": {
        "name": "پیمان دوزخی (Infernal Pact)",
        "desc": "هزینه [Blood] برای [MonsterDragonmen]s حذف می‌شود.",
    },
    "DraconicAura": {
        "name": "پیمان نگهبان (Guardian's Pact)",
        "desc": "[MonsterDragonmen]s به میزان ::percent_value:: از آسیب وارده به [Dragonmen]s هم‌منطقه را جذب می‌کنند.",
    },
    "DraconicWhirlwindBoost": {
        "name": "گردباد دوزخی\n(Infernal Whirlwind)",
        "desc": "[SwirlAttack] در [Dragonmen] به میزان ::percent_value:: آسیب وارد می‌کند.",
    },
    "DraconicEnraged": {
        "name": "خشم اژدهایی (Draconic Rage)",
        "desc": "سورتور (Surtr) سایر نیروهای اژدهایی منطقه را خشمگین کرده و به مدت ::value1:: ثانیه +::percent:: حمله به آن‌ها می‌دهد.",
    },

    # === Core Combat & Clan Abilities referenced by [Tag] across Persian descriptions ===
    "Battlecry": {
        "name": "فریاد نبرد (Battlecry)",
        "desc": "[MonsterDragonmen]s هنگام ضربه خوردن فریاد نبرد سر می‌دهند و قدرت حمله دشمنان نزدیک را به مدت ::value1:: ثانیه ::percent:: کاهش می‌دهند.",
    },
    "Battleground": {
        "name": "میدان نبرد (Battleground)",
        "desc": "در منطقه‌ای که ::value:: نیروی قبیله کشته شوند، آنجا میدان نبرد می‌شود و ::percent_value1:: پاداش [MilitaryXP] می‌گیرید.",
    },
    "Blind": {
        "name": "کور کردن (Blind)",
        "desc": "نیروی کور شده به مدت ::value:: ثانیه تمام حملاتش را به خطا می‌زند.",
    },
    "Boneyard": {
        "name": "استخوان‌زار (Boneyard)",
        "desc": "شکارگاه. به مدت ::duration:: ماه، نیروهای شما در منطقه درمان می‌شوند.\nبه ازای هر جانور وحشی کشته‌شده، یکی از [Hawk] شما بخشی از منابع طبیعی منطقه را در یک [ResourceBag] جمع می‌کند.",
    },
    "Dash": {
        "name": "هجوم (Ram)",
        "desc": "[OxHero] به سوی ساختمان انتخاب‌شده یورش برده و آن را ویران می‌کند.",
    },
    "Flagship": {
        "name": "رهبر دلیر (Valorous Leader)",
        "desc": "در نبرد، فرمانده به نیروهای نظامی منطقه انگیزه می‌دهد و آسیب آن‌ها را به مدت ::value1:: ثانیه ::percent:: افزایش می‌دهد.",
    },
    "HighTide": {
        "name": "جزر و مد بالا (High Tide)",
        "desc": "جریمه‌های ساخت‌وساز و حمله قبیله کراکن را در منطقه غیرساحلی لغو می‌کند.\nمی‌توانید منطقه غیرساحلی بی‌طرف را با هزینه عادی استعمار کنید و در دریاچه‌های بی‌ماهی، ماهی پدید می‌آورد.",
    },
    "Ignite": {
        "name": "شعله‌ور کردن (Ignite)",
        "desc": "تولید [FurnaceKeeper] شما را ::percent_value1:: افزایش داده و +::value:: [Happy] می‌دهد.\nهر [Brazier] فعال هزینه آن را افزایش می‌دهد.",
    },
    "Overwork": {
        "name": "کار طاقت‌فرسا (Overwork)",
        "desc": "کار طاقت‌فرسا ::percent:: پاداش تولید به نیروهای شما می‌دهد، به بهای از دست دادن سلامتی آن‌ها.",
    },
    "OxHeroAoE": {
        "name": "ضربه کوبنده (Stomp)",
        "desc": "گاهی به‌جای حمله عادی استفاده می‌شود و به تمام دشمنان اطراف آسیب می‌زند.",
    },
    "Purification": {
        "name": "آتش تطهیر (Purification Pyre)",
        "desc": "وقتی نیروهای قبیله شما جانوران وحشی را بکشند یا کشته شوند، تمام آتشکده‌های [HealerCamp] شعله‌ور می‌شوند.\nدر زمان فعال بودن، +::value5:: [Lore] تولید می‌کنید و روستاییان جدید سریع‌تر می‌رسند.",
    },
    "SacredLure": {
        "name": "طعمه اسطوره‌ای (Mythical Lure)",
        "desc": "طعمه‌ای می‌گذارد که جانوران اسطوره‌ای مهاجم را در موج‌های پی‌درپی و قوی‌تر به منطقه می‌کشاند.\nشکار آن‌ها منبع خوبی برای [HuntTrophy]s است.",
    },
    "ScorchedEarth": {
        "name": "زمین سوخته (Scorched Earth)",
        "desc": "منطقه را به مدت ::value:: ماه می‌سوزاند تا قدرت حمله نیروهای مار افزایش یابد.\n\nپس از ::value:: ماه، منطقه به [BadSwidden] تبدیل شده و تولید کاهش می‌یابد.\n\n[WarchiefSnake] منابع طبیعی منطقه را (اگر متعلق به متحد نباشد) می‌دزدد.",
    },
    "Stealth": {
        "name": "مخفی‌کاری (Stealth)",
        "desc": "[WatchTower]s دشمن تا زمانی که نیروهای مخفی به آن‌ها حمله نکنند، به آن‌ها شلیک نمی‌کنند.",
    },
    "SummonWildHunt": {
        "name": "اوسکوریا (Oskoreia)",
        "desc": "[LynxHero] قوی‌ترین موج جانوران اسطوره‌ای کشته‌شده را در قالب روح برای کمک در نبرد احضار می‌کند؛ آن‌ها به مرور تحلیل می‌روند.\n::composition::\n",
    },
    "SwirlAttack": {
        "name": "گردباد (Whirlwind)",
        "desc": "[Dragonmen]s گاهی ضربه چرخشی قدرتمندی می‌زنند که به همه دشمنان اطراف آسیب می‌رساند.",
    },
    "WarriorCharge": {
        "name": "یورش (Charge)",
        "desc": "این نیرو هنگام نزدیک شدن به هدف درگیر، سریع‌تر می‌دود.",
    },
    "WatchKeeping": {
        "name": "نگهبانی (Watch Keeping)",
        "desc": "[Falconer]، [Hawk] خود را برای گردآوری منابع طبیعی منطقه به پرواز درمی‌آورد.",
    },
    "Purify": {
        "name": "پاک‌سازی (Purify)",
        "desc": "[NornArmor] خود را قربانی کنید تا فوراً یک منطقه بی‌طرف یا دشمن را استعمار کنید.",
    },
    "LastStand": {
        "name": "آخرین ایستادگی (Last Stand)",
        "desc": "هرگاه نیرو ضربه‌ای بخورد، حمله بعدی خود را برای وارد کردن آسیب بیشتر شارژ می‌کند.",
    },
    "SkirmisherPoison": {
        "name": "زهر (Poison)",
        "desc": "سرعت حمله و سرعت حرکت هدف را به مدت ::value1:: ثانیه به میزان ::inv_percent0:: کاهش می‌دهد.",
    },
    "BadSwidden": {
        "name": "زمین فرسوده (Depleted Field)",
        "desc": "منابع این منطقه سوخته است. کارگران متخصص در این منطقه به مدت ::value:: ماه -::inv_percent1:: کاهش تولید خواهند داشت.",
    },
}
