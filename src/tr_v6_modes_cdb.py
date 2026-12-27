# -*- coding: utf-8 -*-
"""
Northgard Persian Translation (v6) — Game Modes, Conquest & Bifröst CDB Sheets:
- conquestBonus (135 items, 135 fields)
- rule (204 items, 205 fields)
- battle (63 items, 126 fields)
- settings (5 items, 18 fields)
- startWith (42 items, 42 fields)
- bifrostModifier (6 items, 12 fields)
- objective (16 items, 29 fields)
- slider (1 item, 12 fields)
- biome (5 items, 5 fields)
Total: 9 sheets, 584 fields.

All strings are logical UTF-8 Persian (not reshaped/BiDi) with every Northgard
placeholder (::var::, {Unit}/{Building}/{Resource}, [Tag], [Tag]s, [!Tag],
[::var::], HTML tags, \n) strictly preserved.
"""

CDB_V6_MODES_FA = {
    "conquestBonus": {
        "BWatchTower": {
            "desc": "+::percent:: آسیب در برابر [WatchTower]s",
        },
        "BMilitaryAttack": {
            "desc": "+::percent:: قدرت حمله برای {Unit}s",
        },
        "BMilitaryDefense": {
            "desc": "+::percent:: دفاع برای {Unit}s",
        },
        "BWarchief": {
            "desc": "-::inv_percent:: هزینه و زمان بازیابی احیای فرمانده شما",
        },
        "BRecruitMilitary": {
            "desc": "هزینه استخدام {Unit}s به میزان ::inv_percent:: کاهش می‌یابد",
        },
        "BStartWarrior": {
            "desc": "بازی را با ::value:: [Warrior]s آغاز کنید",
        },
        "BWarchiefVsUndead": {
            "desc": "فرمانده شما +::percent:: قدرت حمله در برابر [Valkyrie]s و [Death]s دارد",
        },
        "BWarchiefCooldown": {
            "desc": "-::inv_percent:: زمان بازیابی مهارت‌های فرماندهان و یادگارها.",
        },
        "BFreeWeapon": {
            "desc": "سلاح {Unit}s هیچ منبعی مصرف نمی‌کند و زمان ساخت آن در آهنگری بر ::value:: تقسیم می‌شود.",
        },
        "BFreeMilitaryExtension": {
            "desc": "{Building} هیچ منبعی مصرف نمی‌کند و زمان ساخت آن در آهنگری بر ::value:: تقسیم می‌شود",
        },
        "BResBonus": {
            "desc": "+::value:: {Resource}",
        },
        "BColonizeCost": {
            "desc": "-::inv_percent:: در هزینه تصرف مناطق",
        },
        "BWinter": {
            "desc": "زمستان ::inv_percent:: ملایم‌تر می‌شود",
        },
        "BMineral": {
            "desc": "+::value:: {Resource} در هر ::value1:: ماه",
        },
        "BJobProd": {
            "desc": "+::percent:: تولید برای {Unit}s",
        },
        "BPopGrowth": {
            "desc": "+::percent:: رشد جمعیت",
        },
        "BSilo": {
            "desc": "[FoodSilo]s به میزان +::percent:: ظرفیت ذخیره بیشتری دارند و پاداش آن‌ها ::percent1:: افزایش می‌یابد",
        },
        "BFreeTool": {
            "desc": "ابزارهای {Unit}s هیچ منبعی مصرف نمی‌کنند و زمان ساخت آن‌ها در آهنگری بر ::value:: تقسیم می‌شود.",
        },
        "BUpgradeCivilianBuilding": {
            "desc": "می‌توانید ::value:: ساختمان تولیدکننده {Resource} را به‌صورت رایگان ارتقا دهید",
        },
        "BUpgradeMilitaryBuilding": {
            "desc": "می‌توانید ::value:: {Building}s را به‌صورت رایگان ارتقا دهید",
        },
        "BFreeSlotCivilian": {
            "desc": "ساختمان‌های تولیدکننده {Resource} جایگاه ساخت‌وساز اشغال نمی‌کنند",
        },
        "BFreeSlotMilitary": {
            "desc": "{Building}s جایگاه ساخت‌وساز اشغال نمی‌کنند",
        },
        "BFoesAttack": {
            "desc": "-::inv_percent:: حملات از مناطق بی‌طرف",
        },
        "BRuinsExploration": {
            "desc": "+::percent:: منابع و سرعت کاوش در [Ruins]s، [BrokenShores]s و [BrokenHouse]s",
        },
        "BHousePopulation": {
            "desc": "[House]s به میزان +::value:: جمعیت بیشتر فراهم می‌کنند",
        },
        "BMoreSheeps": {
            "desc": "هر سال به ازای هر ::value1:: گوسفندی که دارید، ::value:: [Sheep]s دریافت می‌کنید",
        },
        "BForgeRelics": {
            "desc": "زمان ساخت و هزینه یادگارها به میزان ::inv_percent:: کاهش می‌یابد",
        },
        "BSkalds": {
            "desc": "+::percent:: افزایش تولید [Skald]s.",
        },
        "BSiloImproved": {
            "desc": "[FoodSilo]s رایگان هستند، جایگاه ساخت‌وساز اشغال نمی‌کنند و جمع‌آوری [Food] توسط [Villager]s را بهبود می‌بخشند",
        },
        "BStagFame2": {
            "desc": "با رسیدن به ۵۰۰ [Fame]، +::value:: [Food]، +::value:: [Wood]، +::value:: [Money]، +::value1:: [Stone] و +::value2:: [Iron] دریافت کنید",
        },
        "BGoatSheeps": {
            "desc": "به‌جای ۱ گوسفند، بازی را با ::value:: [Sheep]s آغاز کنید.",
        },
        "BBarricades": {
            "desc": "بازی را با دانش [Defense] آغاز می‌کنید. +::percent:: به پاداش‌های [Defense].",
        },
        "BFeast": {
            "desc": "جشن‌ها به‌جای ۱ ماه، ::value:: ماه دوام می‌آورند.",
        },
        "BFoodAnimals": {
            "desc": "[Meat] به‌دست‌آمده از حیواناتی مانند [Wolf]s، [Bear]s و سیاه‌گوش‌ها به میزان ::percent:: افزایش می‌یابد",
        },
        "BBerserkerBetter": {
            "desc": "[Berserker] شما +::percent:: قدرت حمله و دفاع به دست می‌آورد و هزینه استخدام او ::inv_percent1:: کاهش می‌یابد",
        },
        "BMilitaryHappy": {
            "desc": "[Happy] تأمین‌شده توسط نیروهای نظامی شما ::percent:: افزایش می‌یابد",
        },
        "BHomeland": {
            "desc": "به ازای هر ::value2:: [Prestige]، تعداد ::value:: [Villager]s، +::value:: سقف جمعیت و ::value1:: [Happy] دریافت می‌کنید.",
        },
        "BColonizeKrowns": {
            "desc": "تصرف مناطق با [Money] به میزان -::inv_percent:: ارزان‌تر می‌شود",
        },
        "BMercenaries": {
            "desc": "دو برابر [Mercenary]s دریافت می‌کنید",
        },
        "BKaija": {
            "desc": "بازی را با [BearMaiden] آغاز کنید؛ به همراه پاداش +::percent:: قدرت حمله و دفاع.",
        },
        "BShieldBearerUpgraded": {
            "desc": "[Shieldbearer]s بازی را با سلاح ارتقایافته آغاز می‌کنند.",
        },
        "BRelicBear": {
            "desc": "بازی را با [RelicBear] آماده و در دسترس آغاز کنید",
        },
        "BMender": {
            "desc": "+::percent:: افزایش تولید [Mender]s. ابزار [Mender]s هیچ منبعی مصرف نمی‌کند و زمان ساخت آن در آهنگری نصف می‌شود.",
        },
        "BAltar": {
            "desc": "هزینه [Temple] معادل ::percent:: است و تمام پاداش‌های آن +::percent1:: افزایش می‌یابد",
        },
        "BBuildingUpgrade": {
            "desc": "هنگام ارتقای [Townhall] خود، ::value:: ارتقای رایگان ساختمان دریافت می‌کنید",
        },
        "BSkirmisher": {
            "desc": "+::percent:: قدرت حمله و دفاع برای [Skirmisher]s",
        },
        "BSigny": {
            "desc": "[WarchiefSnake] به میزان +::percent:: قدرت حمله و دفاع و +::health1:: سلامتی به دست می‌آورد",
        },
        "BScorchedEarth": {
            "desc": "حداکثر تعداد هم‌زمان مناطق [ScorchedEarth] در ::value:: ضرب می‌شود.",
        },
        "BDragonmen": {
            "desc": "نیروهای اژدهایی +::health:: سلامتی به دست می‌آورند.",
        },
        "BSacrifice": {
            "desc": "+::value:: [Blood] برای هر قربانی",
        },
        "BSlaves": {
            "desc": "قایق‌ها +::value:: [Slave]s بیشتر می‌آورند. [Slave]s نمی‌توانند شورش کنند.",
        },
        "BWarchiefRegen": {
            "desc": "فرماندهان شما در قلمرو خودی سلامتی‌شان را بازیابی می‌کنند.",
        },
        "BWarchiefProd": {
            "desc": "+::percent:: پاداش تولید در مناطقی که فرمانده حضور دارد",
        },
        "BGreatTower": {
            "desc": "هرگاه یک [BFTower] نابود شود، تمام نیروها در آن منطقه کشته می‌شوند",
        },
        "BNorn": {
            "desc": "+::percent:: پاداش تولید برای [Seeress]s",
        },
        "BSpectralWarrior": {
            "desc": "هزینه استخدام [NornArmor] به میزان ::percent:: کمتر است و مهارت [Purify] آن‌ها زمان بازیابی ندارد.",
        },
        "BCoastalHurt": {
            "desc": "نیروهای دشمن در قلمرو ساحلی شما به مرور زمان سلامتی از دست می‌دهند",
        },
        "BRecycling": {
            "desc": "تخریب ساختمان‌های خودی هزینه ساخت آن‌ها را به شما بازمی‌گرداند. نابود کردن ساختمان‌های دشمن با [Dash] نیز همین اثر را دارد.",
        },
        "BHeartyLife": {
            "desc": "تمام نیروها ::health:: سلامتی بیشتر به دست می‌آورند.",
        },
        "BOxShadow": {
            "desc": "[OxHero] می‌تواند سایه خود را احضار کند تا همه‌جا همراهش باشد.",
        },
        "BHomeDeer": {
            "desc": "بازی را با [Deer]s در منطقه آغازین خود شروع می‌کنید.\n[Hunter] به میزان ::percent:: [Meat] بیشتری تولید می‌کنند.",
        },
        "BArchery": {
            "desc": "[Archery] شما +::value:: [Warband] (و در صورت ارتقا +::value1::) می‌دهد و [Tracker]s به میزان ::value2:: [Money] ارزان‌تر هستند.",
        },
        "BWilderHunt": {
            "desc": "[WildHunt] آخرین ::value:: موج از حیوانات اساطیری کشته‌شده را فرامی‌خواند.",
        },
        "BMultipleMeal": {
            "desc": "::percent:: [Ingredient]s بیشتری تولید می‌کنید.\nمی‌توانید هم‌زمان از چندین وعده غذایی بهره‌مند شوید.",
        },
        "BCook": {
            "desc": "[Stove] می‌تواند ::value:: [Cook]s بیشتری بپذیرد.",
        },
        "BSuperMeal": {
            "desc": "[Meal]s شما ::value:: سطح بالاتر هستند.",
        },
        "BDeathDisease": {
            "desc": "نیروهای شما هنگام کشته شدن، مهاجم خود را به بیماری مبتلا می‌کنند.",
        },
        "BOverwork": {
            "desc": "نیروهای مجروح هنگام اضافه‌کاری دچار جریمه تولید نمی‌شوند.",
        },
        "BMoreHousing": {
            "desc": "ساختمان‌های غیرعرفانی می‌توانند ::value:: روستایی بیشتر اسکان دهند.",
        },
        "BOffensiveCivilian": {
            "desc": "غیرنظامیان شما می‌توانند وارد قلمرو بی‌طرف شوند.",
        },
        "BFarColonize": {
            "desc": "قبیله می‌تواند مناطقی را که هم‌مرز با قلمرو خود نیستند نیز تصرف کند.",
        },
        "BGlacialWinds": {
            "desc": "[EagleHero] می‌تواند [GlacialWinds] را در یک منطقه احضار کند و تمام نیروهای دشمن در آن منطقه را به مدت ۳۰ ثانیه منجمد نماید.",
        },
        "BHildegardHeal": {
            "desc": "[LionHero] هنگام تولید [Faith] سلامتی خود را بازیابی می‌کند.",
        },
        "BMilitaryChurch": {
            "desc": "[Church]s به‌عنوان اردوگاه نظامی حساب می‌شوند و [Paladin]s می‌توانند ارتقای نظامی دریافت کنند.",
        },
        "BUnlimitedRelics": {
            "desc": "قبیله دیگر به ساخت تنها یک یادگار محدود نیست.",
        },
        "BDuchyHouse": {
            "desc": "[Peon]s جدید به [Fort]s شما وارد می‌شوند.",
        },
        "BRebelion": {
            "desc": "[PeasantMilitia]s از تمام ارتقاهای سلاح ساخته‌شده در آهنگری بهره‌مند می‌شوند.",
        },
        "BFreeSentries": {
            "desc": "با [BritainMarch]، نیروهای [PeasantMilitia]s در [Warband] و [Population] شما محاسبه نمی‌شوند.",
        },
        "BLeggedBranch": {
            "desc": "[OwlBranch]s دارای دانش منحصربه‌فرد قبیله به [LeggedOwlBranch]s تبدیل می‌شوند و می‌توانند حرکت کنند.",
        },
        "BNoNornCap": {
            "desc": "می‌توانید [OwlNorn]s بیشتری بگمارید و آن‌ها در جمعیت شما محاسبه نمی‌شوند.",
        },
        "BThreeWarchief": {
            "desc": "می‌توانید هر یک از فرماندهان را به‌صورت جداگانه استخدام کنید.",
        },
        "BOver9000": {
            "desc": "حداکثر سطح برزرکرها به میزان +::value:: افزایش می‌یابد.",
        },
        "BMilitarySpoils": {
            "desc": "برزرکرها علاوه بر جذب روح، از کسب [MilitaryXP] از راه‌های دیگر نیز منابع تولید می‌کنند.",
        },
        "BYourTotemAnimal": {
            "desc": "برزرکرها می‌توانند [MilitaryXP] قربانی کنند تا ارواح حیوانات را برای جنگیدن در کنار خود احضار نمایند.",
        },
        "BEverythingCheaper": {
            "desc": "هزینه روستاییان ::percent_value:: و هزینه کاروان‌ها ::percent_value1:: کاهش می‌یابد.",
        },
        "BLandlords": {
            "desc": "می‌توان [Villager]s را از [DeployedCaravan]s استخدام کرد.",
        },
        "BFinalDeploy": {
            "desc": "مستقر کردن یک [Caravan] در یک منطقه، هزینه تصرف آن را ::percent_value:: کاهش می‌دهد.",
        },
        "BStrongerBraziers": {
            "desc": "پاداش‌های [Brazier]s شما ::percent_value:: قوی‌تر هستند.",
        },
        "BVarangianAreKey": {
            "desc": "می‌توانید ::value:: [VarangianCamp] را به‌صورت رایگان ارتقا دهید.\nاولین ::value1:: ساخت در آهنگری رایگان و ::percent_value2:: سریع‌تر است.",
        },
        "BCatapultFiesta": {
            "desc": "می‌توانید هم‌زمان تا ::value:: [Catapult]s داشته باشید.\nزمان بازیابی شلیک آن‌ها ::percent_value1:: کاهش می‌یابد.\nاستخدام [Catapult]s زمان بازیابی ندارد.",
        },
        "BMinerals": {
            "desc": "+::res_qty:: [::res_kind::] و +::res_qty1:: [::res_kind1::]",
        },
        "BResourcesBonus": {
            "desc": "+::res_qty:: [::res_kind::]، +::res_qty1:: [::res_kind1::] و +::res_qty2:: [::res_kind2::]",
        },
        "BUnitFree": {
            "desc": "اولین ::value:: نیروی نظامی همیشه رایگان هستند",
        },
        "BPopulation": {
            "desc": "+::value:: [Villager]s و +::value1:: حداکثر [Population]",
        },
        "BNiflheimTowers": {
            "desc": "برج‌های جدیدی که می‌توانند آسیب انجمادی وارد کنند.",
        },
        "BNiflheimBarricades": {
            "desc": "سنگرهای جدیدی که می‌توانند آسیب انجمادی وارد کنند.",
        },
        "BNiflheimUnit": {
            "desc": "نیروهای نظامی شما «تیغه‌های یخی» به دست می‌آورند.",
        },
        "BNiflheimVampirism": {
            "desc": "نیروهای نظامی شما «تیغه‌های خونین» به دست می‌آورند.",
        },
        "BIdavollBlindAbility": {
            "desc": "نیروهای نظامی شما «تیغه‌های مقدس» به دست می‌آورند.",
        },
        "BIdavollThunderUnit": {
            "desc": "نیروهای نظامی شما «تیغه‌های تندر» به دست می‌آورند.",
        },
        "BIdavollThunderTower": {
            "desc": "برج‌های جدیدی که می‌توانند آسیب آذرخشی وارد کنند.",
        },
        "BIdavollThunderBarricades": {
            "desc": "سنگرهای جدیدی که می‌توانند آسیب آذرخشی وارد کنند.",
        },
        "BMuspelheimDoTUnits": {
            "desc": "نیروهای نظامی شما «تیغه‌های آتشین» به دست می‌آورند.",
        },
        "BMuspelheimAoEUnits": {
            "desc": "نیروهای نظامی شما «تیغه‌های شکافنده» به دست می‌آورند.",
        },
        "BMuspelheimTowers": {
            "desc": "برج‌های جدیدی که می‌توانند آسیب سوزاننده وارد کنند.",
        },
        "BMuspelheimBarricades": {
            "desc": "سنگرهای جدیدی که می‌توانند آسیب سوزاننده وارد کنند.",
        },
        "BNidavellirFearUnit": {
            "desc": "نیروهای نظامی شما «تیغه‌های وحشت» به دست می‌آورند.",
        },
        "BNidavellirDoTUnit": {
            "desc": "نیروهای نظامی شما «تیغه‌های زهرآگین» به دست می‌آورند.",
        },
        "BNidavellirTowers": {
            "desc": "برج‌های جدیدی که می‌توانند دشمنان را بترسانند و کند کنند",
        },
        "BNidavellirBarricades": {
            "desc": "سنگرهای جدیدی که می‌توانند دشمنان را مسموم کنند.",
        },
        "BVanaheimTowers": {
            "desc": "برج‌های جدیدی که می‌توانند دشمنان را سردرگم کنند.",
        },
        "BVanaheimBarricades": {
            "desc": "سنگرهای جدیدی که می‌توانند دشمنان را به دام بیندازند.",
        },
        "BVanaheimRootUnit": {
            "desc": "نیروهای نظامی شما «تیغه‌های به دام انداز» به دست می‌آورند.",
        },
        "BVanaheimConfusionUnit": {
            "desc": "نیروهای نظامی شما «تیغه‌های سردرگمی» به دست می‌آورند.",
        },
        "BMultipleTowers": {
            "desc": "می‌توانید تا ::value:: برج در یک منطقه داشته باشید.\n::value3:: ارتقای بعدی رایگان است.",
        },
        "BTowerMultiShot": {
            "desc": "برج‌های شما هم‌زمان ::value:: پرتابه به سوی یک هدف شلیک می‌کنند.\n::value3:: ارتقای بعدی رایگان است.",
        },
        "BTowerMultiTarget": {
            "desc": "تیرهای برج‌های شما تا روی ::value:: هدف کمانه می‌کنند.\n::value3:: ارتقای بعدی رایگان است.",
        },
        "BExplodingTowers": {
            "desc": "برج‌های شما هنگام نابودی منفجر شده و به دشمنان نزدیک آسیب می‌رسانند.\n::value3:: ارتقای بعدی رایگان است.",
        },
        "BCaCTowers": {
            "desc": "برج‌ها هنگام مورد حمله قرار گرفتن، به مهاجم آسیب می‌زنند.\n::value3:: ارتقای بعدی رایگان است.",
        },
        "BInstantConstruction": {
            "desc": "::value:: برج و سنگر بعدی به‌صورت آنی ساخته می‌شوند.",
        },
        "BModsMoreBonusChoice": {
            "desc": "در پایان زمستان، +::value:: پاداش بیشتر برای انتخاب در دسترس خواهید داشت.",
        },
        "BModsMoreBonusPick": {
            "desc": "در پایان زمستان می‌توانید +::value:: پاداش بیشتر انتخاب کنید.",
        },
        "BModsValhallaBenediction": {
            "desc": "بازی را با منابع اضافی آغاز می‌کنید:\n+::res_qty:: [::res_kind::]، +::res_qty1:: [::res_kind1::]، +::res_qty2:: [::res_kind2::]، +::res_qty3:: [::res_kind3::]، +::res_qty4:: [::res_kind4::]",
        },
        "ValhallaFoodBoost": {
            "desc": "::value:: [Fame] به دست آورید و هزینه تصرف مناطق را ::percent_value1:: کاهش دهید.",
        },
        "ValhallaWoodBoost": {
            "desc": "+::value:: [Lore] و افزایش ::percent_value1:: سرعت [Heal].",
        },
        "ValhallaMoneyBoost": {
            "desc": "یک [GiantValkyrie] به دست آورید.",
        },
        "ValhallaStoneBoost": {
            "desc": "ارتقای ساختمان‌ها ::percent_value:: ارزان‌تر می‌شود. علاوه بر این، پاداش ساختمان‌های ارتقایافته ::percent_value1:: قوی‌تر است.",
        },
        "ValhallaIronBoost": {
            "desc": "زمان ساخت در آهنگری ::percent_value:: کاهش می‌یابد. علاوه بر این، هزینه آن‌ها ::percent_value1:: کمتر است.",
        },
        "BPyreHealing": {
            "desc": "هنگامی که [Purification] روشن می‌شود، تمام نیروهای شما درمان می‌شوند.",
        },
        "BCheaperArrows": {
            "desc": "مصرف [Wood] تیرها در نبرد را ::percent:: کاهش می‌دهد.",
        },
        "BWarLures": {
            "desc": "نیروهای نظامی متحد تا زمانی که در منطقه‌ای دارای [Trap] یا [LureSacred] باشند، +::percent:: قدرت حمله و +::percent:: دفاع دریافت می‌کنند.",
        },
        "BTowerArrows": {
            "desc": "[WatchTower]s شما از تیرهای مجهزشده در [Archery] شما استفاده می‌کنند.",
        },
        "BNornArmor": {
            "desc": "می‌توانید +::value:: [NornArmor] بیشتر کنترل کنید",
        },
        "BShredTowers": {
            "desc": "تیرهای برج، مقاومت هدف را کاهش می‌دهند.\n::value3:: ارتقای بعدی رایگان است.",
        },
        "BMoreCaravans": {
            "desc": "می‌توانید +::value:: [Caravan]s بیشتر بخرید و هزینه آن‌ها -::percent_value1:: کاهش می‌یابد.",
        },
    },
    "rule": {
        "ZombieDraugr": {
            "desc": "هر نیرویی که به دست یک مرده متحرک کشته شود، شانس تبدیل شدن به یک [Death] بی‌طرف را دارد.",
        },
        "MoreDraugar": {
            "desc": "[Death]s سریع‌تر در [DeathCamp] بازآفرینی می‌شوند و بیشتر از دروازه‌ها پدیدار می‌گردند.",
        },
        "LichKing": {
            "desc": "[LichKing] در انتظار شماست و توسط [IceGolem]s محافظت می‌شود.",
        },
        "NoWalls": {
            "desc": "هیچ دیوار طبیعی وجود ندارد و تمام مناطق به هم متصل هستند.",
        },
        "BeachOnly": {
            "desc": "تمام مناطق ساحلی، ساحل شنی هستند.",
        },
        "ForceBigSword": {
            "desc": "[BigSword] در مرکز سرزمین قرار دارد و از ابتدا کشف شده است.",
        },
        "ForceHelheim": {
            "desc": "[Helheim] در مرکز سرزمین قرار دارد و از ابتدا کشف شده است.",
        },
        "ForceVolcano": {
            "desc": "[Volcano] در مرکز سرزمین قرار دارد و از ابتدا کشف شده است.",
        },
        "ForceMagmaFlow": {
            "desc": "[MagmaFlow] در مرکز سرزمین قرار دارد و از ابتدا کشف شده است.",
        },
        "ManyLore": {
            "desc": "تعداد [CircleStone]s و [RuneStone]s بیشتر از حد معمول است.",
        },
        "PillarOfGod": {
            "desc": "می‌توانید چند [PillarOfGod]s پیدا کنید و [Scholar]s را به آن‌ها بگمارید تا [Fame] تولید کنند.",
        },
        "BoatResourceFame": {
            "desc": "در آغاز هر سال نو، بازیکنی که بیشترین [Fame] را دارد، منابعی دریافت می‌کند که با قایق می‌رسند.",
        },
        "Eruptions": {
            "desc": "از سال ۸۰۲ به بعد، هر سال فوران‌های آتشفشانی رخ می‌دهد.",
        },
        "AggressiveMyrkalfar": {
            "desc": "اردوگاه‌های تهاجمی زیادی از [MyrkalfarFaction] وجود دارد. مراقب حملات زودهنگام و مکرر آن‌ها باشید.",
        },
        "ManyKobolds": {
            "desc": "[KoboldHouse]s زیادی وجود دارد. [KoboldFaction]s تهاجمی‌تر هستند و سریع‌تر بازتولید و گسترش می‌یابند.",
        },
        "KoboldFame": {
            "desc": "هر قلمرو تصرف‌زدایی‌شده [KoboldFaction] به میزان ::value:: [Fame] می‌دهد.",
        },
        "MoreValkyries": {
            "desc": "در بسیاری از مناطق [Valkyrie]s حضور دارند و تهاجمی‌تر هستند.",
        },
        "ManyFactions": {
            "desc": "تمام جناح‌های بی‌طرف حضور دارند. میزان خطر و دشمنی در هر منطقه کمتر است.",
        },
        "WithGemstone": {
            "desc": "می‌توانید [GemstoneDeposit]s پیدا کنید که [Gemstone] تولید می‌کنند و می‌توان آن‌ها را با [Money] فراوان فروخت.",
        },
        "HappinessGemstone": {
            "desc": "استخراج یا تجارت [Gemstone] باعث افزایش [Happy] می‌شود و انجام ندادن آن [Happy] را کاهش می‌دهد.",
        },
        "StartCenter": {
            "desc": "بازی را در مرکز سرزمین آغاز می‌کنید.",
        },
        "InnerSea": {
            "desc": "مرکز سرزمین پوشیده از آب است.",
        },
        "FrozenZombies": {
            "desc": "هر زمستان، موج‌هایی از دشمنان زامبی یخ‌زده از [Niflheim]s بیرون می‌آیند و به قبایل حمله می‌کنند.",
        },
        "FrozenGate": {
            "desc": "تعداد زیادی [Niflheim]s در سراسر سرزمین گشوده شده است.",
        },
        "BifrostNoLore": {
            "desc": "پس از تصرف [BifrostLore]، می‌توانید تولید [Lore] خود را برای فعال‌سازی آن مصرف کنید.",
        },
        "MarketLowPrice": {
            "desc": "قیمت‌های [MarketPlace]s بر ::value:: تقسیم می‌شود.",
        },
        "MarketFreeSlot": {
            "desc": "[MarketPlace]s جایگاه ساخت‌وساز اشغال نمی‌کنند.",
        },
        "MineFreeSlot": {
            "desc": "[Mine]s نیازی به جایگاه ساخت‌وساز ندارند.",
        },
        "TradeRouteBonus": {
            "desc": "مسیرهای تجاری +::percent_value:: درآمد بیشتر دارند.",
        },
        "BasicUpgrade": {
            "desc": "امکان ارتقای ساختمان‌ها یا ساخت ابزار در آهنگری وجود ندارد.",
        },
        "BasicAltar": {
            "desc": "[Temple] نیازی به [Townhall] ارتقایافته ندارد.",
        },
        "SuperScout": {
            "desc": "[Scout]s می‌توانند بدون نیاز به [ScoutCamp] ارتقایافته، قلمرو دشمن را دیده‌بانی کنند.",
        },
        "MushroomsHappy": {
            "desc": "[Happy] همیشه روی ::value:: ثابت است. هر [SpecterWarrior] روزتان را خراب خواهد کرد.",
        },
        "Elevation": {
            "desc": "نفرینی به‌طور منظم رخ می‌دهد و بخشی از جمعیت شما را به [SpecterWarrior] تبدیل می‌کند.",
        },
        "MushroomsProd": {
            "desc": "تمام تولیدات به میزان ::percent:: افزایش می‌یابد.",
        },
        "DeathSwamp": {
            "desc": "فضای ساخت‌وساز در تمام مناطق کاهش یافته است.",
        },
        "ManySwamp": {
            "desc": "تعداد [MarshBuilding] بیشتر از حد معمول است.",
        },
        "MoreFoodSource": {
            "desc": "تعداد [Shoal]، [Fertility] و [DeerSpawner] بیشتر از حد معمول است.",
        },
        "FoodStarterPack": {
            "desc": "بازی را با +::value:: [Food] آغاز می‌کنید.",
        },
        "VillagerStrike": {
            "desc": "[Villager]s شما از جمع‌آوری [Food] خودداری می‌کنند.",
        },
        "MoreSheep": {
            "desc": "تعداد [Sheep]s بیشتر از حد معمول است.",
        },
        "Biggdrasil": {
            "desc": "[Yggdrasil] بزرگ‌تر است و هزینه تصرف بیشتری دارد، اما تصرف آن تنها ۱ ماه طول می‌کشد.",
        },
        "BetterCauldron": {
            "desc": "یادگار [RelicGoat] را هر قبیله‌ای می‌تواند در کنار یک یادگار دیگر بسازد. این یادگار هیچ [Iron] مصرف نمی‌کند و ساخت آن نصف زمان معمول طول می‌کشد.",
        },
        "RelicHippoStart": {
            "desc": "بازی را با [RelicHippo] آغاز می‌کنید که به شما امکان استخدام یک [Catapult] را می‌دهد.",
        },
        "HeavyPrestige": {
            "desc": "پاداش‌های مرحله‌ای نفوذ تجاری با تناوب بیشتری ارائه می‌شوند.",
        },
        "NoTowerUpgrade": {
            "desc": "[WatchTower] قابل ارتقا نیست.",
        },
        "SkirmisherRuthless": {
            "desc": "[Skirmisher]s مهارت [SkirmisherRuthless] دارند و در برابر حیوانات و موجودات اساطیری کارآمدتر هستند.",
        },
        "SkirmisherSoldOff": {
            "desc": "[Skirmisher]s به میزان ::percent_value:: ارزان‌تر هستند.",
        },
        "ManyFoes": {
            "desc": "میزان خطر و دشمنی در مناطق افزایش یافته است.",
        },
        "ManyTreasure": {
            "desc": "گنجینه‌های گمشده بیشتری نسبت به حالت معمول وجود دارد.",
        },
        "TreasureRespawn": {
            "desc": "گنجینه‌ها در [Ruins] و [BrokenHouse] به‌طور مکرر دوباره پدیدار می‌شوند.",
        },
        "MuspellInvasion": {
            "desc": "[Muspell]s در همه‌جا گشوده شده‌اند و پیوسته [GiantFire]s از آن‌ها بیرون می‌آیند. هیچ‌کس نمی‌تواند آن‌ها را ببندد.",
        },
        "ManyJotuun": {
            "desc": "سرزمین زیر هجوم [GiantFire]s قرار گرفته است.",
        },
        "RareStoneDeposit": {
            "desc": "تعداد [Stones] کمتر از حد معمول است.",
        },
        "RareIronDeposit": {
            "desc": "تعداد [IronDeposit] کمتر است.",
        },
        "MoreIronDeposit": {
            "desc": "تعداد [IronDeposit] بیشتر از حد معمول است.",
        },
        "LowStockDeposit": {
            "desc": "تمام معادن ::percent_value:: کانسنگ کمتری دارند.",
        },
        "BlessJotnar": {
            "desc": "یک [GiantCamp] بزرگ در این سرزمین مشاهده شده است.",
        },
        "HelheimInvasion": {
            "desc": "پیش از پایان زمان، تمام [Helheim]s را تصرف و حفظ کنید.",
        },
        "ManyWyverns": {
            "desc": "[Wyvern]s فراوانی دیده شده‌اند. وقت شکار است!",
        },
        "ManyUndeadWyverns": {
            "desc": "[WyvernUndead] در نقشه پرسه می‌زنند و پس از مدت مشخصی از کشته شدن دوباره ظاهر می‌شوند. هر [WyvernUndead] که شکست دهید، پاداش ارتقای ساختمان‌های نظامی شما را تقویت می‌کند.",
        },
        "NoResourceLore": {
            "desc": "هیچ [Lore] وجود ندارد و نمی‌توانید [Lore] به دست آورید.",
        },
        "NoLoreBuilding": {
            "desc": "تمام ساختمان‌های تولیدکننده [Lore] غیرفعال هستند.",
        },
        "PurchaseTechWithKrowns": {
            "desc": "تمام دانش‌ها را می‌توان با [Money] خریداری کرد. دانش‌ها گران‌تر هستند.",
        },
        "DefendedTownhalls": {
            "desc": "[TownHall]s از ابتدا توسط [WatchTower]s ارتقایافته محافظت می‌شوند.",
        },
        "IsWeakIA": {
            "desc": "باید از متحد ضعیف خود در برابر قبایل دیگر دفاع کنید.",
        },
        "BloodMoonReinforcement": {
            "desc": "پیش از هر [BloodMoon] جدید، نیروهای نظامی کمکی دریافت خواهید کرد.",
        },
        "NoKrownBuilding": {
            "desc": "نمی‌توانید [MarketPlace] یا [TradingPost] بسازید.",
        },
        "ExtraFoodProduce": {
            "desc": "[TownHall] شما [Food] بیشتری تولید می‌کند.",
        },
        "LethalRuins": {
            "desc": "[Scout]s شما پس از پایان غارت گنجینه‌ها می‌میرند.",
        },
        "NoTechMoney": {
            "desc": "دانش‌ها نمی‌توانند [Money] تولید کنند.",
        },
        "NoTHMoney": {
            "desc": "[Townhall] هیچ [Money] تولید نمی‌کند.",
        },
        "NoSailorMoney": {
            "desc": "[Sailor]s و [Sailor02]s هیچ [Money] تولید نمی‌کنند.",
        },
        "MoreReqHappyFoodConsumption": {
            "desc": "جمعیت شما به شادی بیشتر و مصرف غذای بیشتری نیاز دارد.",
        },
        "SkirmisherAccess": {
            "desc": "تمام قبایل به [Skirmisher]s دسترسی دارند.",
        },
        "HealerAccess": {
            "desc": "تمام قبایل به [HealerCamp]s دسترسی دارند.",
        },
        "TrackerAccess": {
            "desc": "تمام قبایل به [Tracker]s دسترسی دارند.",
        },
        "WarchiefStart": {
            "desc": "هر قبیله بازی را با فرماندهان خود آغاز می‌کند.",
        },
        "WarchiefElimination": {
            "desc": "کشتن فرماندهان دشمن تنها راه حذف قبیله آن‌هاست. نمی‌توان به [TownHall]s حمله کرد.",
            "props.desc": "تنها زمانی که فرمانده شما در نبرد حضور دارد، با کشتن نیروهای دشمن یا از دست دادن نیروهای خود در نبرد، [MilitaryXP] کسب می‌کنید.\n\nبه ازای هر ::threshold:: [MilitaryXP]، فرمانده شما +::att::% قدرت حمله و +::def::% دفاع به دست می‌آورد.",
        },
        "NoMilitPaths": {
            "desc": "هیچ مسیر نظامی وجود ندارد. در عوض، [MilitaryXP] به فرماندهان قدرت حمله و دفاع بیشتری می‌دهد.",
        },
        "NidavellirDoor": {
            "desc": "[NidavellirGate] در میانه نورثگارد گشوده شده و به‌شدت محافظت می‌شود.",
        },
        "AggressiveDwarf": {
            "desc": "هرچه به [NidavellirGate] نزدیک‌تر شوید، [DwarfFaction]s تهاجمی‌تر می‌شوند.",
        },
        "SplitLore": {
            "desc": "انواع مختلف دانش با منابع متفاوتی باز می‌شوند.",
        },
        "ManyGrass": {
            "desc": "چندین منطقه [TallGrass] در نقشه وجود دارد.",
        },
        "DangerousGrass": {
            "desc": "موجودات بیشتری در [TallGrass] پنهان شده‌اند.",
        },
        "WargBoss": {
            "desc": "یک [Warg] در جایی پنهان شده و باعث حملات مکرر [SacredWolf]s می‌شود.",
        },
        "FoxesReplaceWolves": {
            "desc": "نقشه تنها شامل [Fox]s است و هیچ [Wolf]s در آن وجود ندارد.",
        },
        "MoreFame": {
            "desc": "از تمام منابع، [Fame] بیشتری به دست می‌آورید.",
        },
        "MoreExploitation": {
            "desc": "تمام مناطق منابع طبیعی بیشتری دارند.",
        },
        "BabyWyvern": {
            "desc": "قبایل دشمن و موجودات وحشی به [BabyWyvernDen] حمله خواهند کرد. باید از آن دفاع کنید.",
        },
        "MarmennillDominion": {
            "desc": "چندین [MarmennillFaction]s از اعماق دریا برخاسته‌اند و قصد معامله دارند.",
        },
        "BefriendDwarves": {
            "desc": "[DwarfFaction]s زیادی وجود دارند و تنها آن‌ها مالک کانسنگ‌ها هستند. اگر به کانسنگ نیاز دارید، سریع با آن‌ها دوست شوید.",
        },
        "DwarvenOreOnly": {
            "desc": "[Stones]s و [IronDeposit]s فقط به مقدار زیاد در اردوگاه‌های دورف‌ها ظاهر می‌شوند.",
        },
        "DwarvenIronOnly": {
            "desc": "[IronDeposit]s فقط به مقدار زیاد در اردوگاه‌های دورف‌ها ظاهر می‌شوند.",
        },
        "RichBeach": {
            "desc": "بیشتر منابع در سواحل متمرکز شده‌اند.",
        },
        "FallenSailorsAttack": {
            "desc": "[SpecterWarrior]s به‌طور مکرر به سواحل شما حمله می‌کنند.",
        },
        "ThickGrass": {
            "desc": "[Scout]s نیروهای پنهان‌شده در [TallGrass] را آشکار نمی‌کنند.",
        },
        "TechFromFountainLore": {
            "desc": "تعداد زیادی [FountainFame]s در جهان وجود دارد و آن‌ها تنها راه کسب دانش هستند.",
        },
        "NoTrees": {
            "desc": "درختان از تولید نقشه حذف می‌شوند",
        },
        "ManyWoodTreasure": {
            "desc": "تعداد [BrokenShores] و [BrokenHouse] گمشده بیشتر از حد معمول است.",
        },
        "NoBurnBuilding": {
            "desc": "ساختمان‌ها آتش نمی‌گیرند",
        },
        "NoUpkeep": {
            "desc": "ساختمان‌ها هیچ هزینه نگهداری ندارند",
        },
        "NoMarket": {
            "desc": "به ساختمان‌هایی که امکان خرید و واردات منابع را می‌دهند دسترسی ندارید.",
        },
        "NoWoodcutter": {
            "desc": "نمی‌توانید [Woodcutter]s بسازید.",
        },
        "FreeBuildingDestroy": {
            "desc": "تخریب یک ساختمان تمام منابع صرف‌شده برای ساخت آن را بازمی‌گرداند.",
        },
        "PoisonousFood": {
            "desc": "نیروهایی که درون [PoisonousSwamp]s کار می‌کنند به مرور زمان سلامتی از دست می‌دهند اما پاداش تولید دریافت می‌کنند.",
        },
        "BuildTH": {
            "desc": "می‌توانید [TownHall]s اضافی بسازید.",
        },
        "ForceWoundedBeast": {
            "desc": "[WoundedBeast] در مرکز نقشه افتاده و به آرامی در حال مرگ است. به کمک شما نیاز دارد.",
        },
        "DeseaseReplaceSickness": {
            "desc": "[Desease] جایگزین [Sickness] می‌شود و میان نیروهای یک منطقه سرایت می‌کند. هرچه تعداد نیروها در یک منطقه بیشتر باشد، احتمال بروز و گسترش [Desease] بیشتر است.",
        },
        "CentralResources": {
            "desc": "اطراف [TownHall] شما منابع زیادی وجود ندارد، اما مناطق دورتر منابع بیشتری دارند.",
        },
        "RealEstate": {
            "desc": "هرچه مناطق از [TownHall] شما دورتر باشند، منابع و جایگاه‌های ساخت‌وساز بیشتری دارند.",
        },
        "Deffdrasil": {
            "desc": "منطقه ایگدراسیل پاداش دفاعی فراهم می‌کند.",
        },
        "Apocalypse": {
            "desc": "[Volcano] در مرکز نقشه به‌تدریج در حال نابود کردن جزیره است.",
        },
        "MuspelheimApocalypse": {
            "desc": "شهاب‌سنگ‌ها و گولم‌ها پدیدار می‌شوند و فوران گدازه مناطق را می‌پوشاند و آن‌ها را برای مدتی غیرقابل استفاده می‌کند.",
        },
        "Oblivion": {
            "desc": "مهی تاریک سرزمین را فرا گرفته است. تنها نیروهای دیده‌بان و برخی ساختمان‌ها می‌توانند نور بتابانند و آن را کنار بزنند.",
        },
        "Nyctophobia": {
            "desc": "نیروهایی که نمی‌توانند تاریکی را پراکنده کنند، اگر بیش از حد در تاریکی بمانند به هیولا تبدیل می‌شوند.",
        },
        "UndeadFoes": {
            "desc": "نقشه پر از دشمنان مرده متحرک است.",
        },
        "NoMarketSupply": {
            "desc": "از پر شدن مجدد موجودی بازارهای مشترک جلوگیری می‌کند",
        },
        "NoNaturalDeposit": {
            "desc": "هیچ معدن طبیعی سنگ یا آهنی وجود ندارد.",
        },
        "NoKrakenRelic": {
            "desc": "[RelicKraken] قابل ساخت نیست.",
        },
        "HeartOfStone": {
            "desc": "آتشفشان شهاب‌سنگ‌ها و گولم‌هایی سرشار از منابع پرتاب می‌کند.",
        },
        "Wonders": {
            "desc": "سرزمین مقدس در مرکز جزیره قرار دارد و نزد جناح‌های بی‌طرف بسیار گرامی است؛ تصرف آن خشمشان را برمی‌انگیزد.",
        },
        "NoFoeAttack": {
            "desc": "بازیکنان از سوی دشمنان عادی مورد حمله قرار نمی‌گیرند.",
        },
        "EventsBoogaloo": {
            "desc": "رویدادهای ناگوار شدیدتر شده و بیشتر رخ می‌دهند.",
        },
        "SpecialBarenton": {
            "desc": "[FountainBarenton] رویدادهای منحصربه‌فردی را در اختیار قبیله‌ای که کنترل آن را دارد قرار می‌دهد.",
        },
        "GoldOre": {
            "desc": "معدن‌چیان می‌توانند از [GoldDeposit]s مقدار [Money] استخراج کنند.",
        },
        "GoldDepositAtStart": {
            "desc": "معدن‌چیان می‌توانند از [GoldDeposit]s مقدار [Money] استخراج کنند.",
        },
        "GodsFavor": {
            "desc": "قربانی کردن نیروها تنها راه کسب [MilitaryXP] است.",
        },
        "GloriousDeaths": {
            "desc": "نیروهای قربانی‌شده در [Altar] به شما [GodsFavor] می‌دهند. به اندازه کافی از آن تولید کنید تا پیروز شوید.",
        },
        "SheepControl": {
            "desc": "می‌توانید [Sheep]s خود را به خارج از قلمروتان بفرستید.",
        },
        "NoTower": {
            "desc": "نمی‌توانید [WatchTower]s یا [Fort]s بسازید.",
        },
        "NoFoes": {
            "desc": "هیچ موجود وحشی وجود ندارد.",
        },
        "NoNeutrals": {
            "desc": "هیچ جناح بی‌طرفی وجود ندارد.",
        },
        "IslandShape": {
            "desc": "نقشه از چندین جزیره جداگانه تشکیل شده است.",
        },
        "NoOreAroundTH": {
            "desc": "معادن سنگ یا آهن در نزدیکی [TownHall] ظاهر نمی‌شوند.",
        },
        "RavenRaid": {
            "desc": "تمام قبایل برای دیده‌بانی و اعزام یورش به [RavenPort]s دسترسی دارند.",
        },
        "FastPrestige": {
            "desc": "پیروزی از طریق نفوذ تجاری سریع‌تر به دست می‌آید.",
        },
        "NoWarbandCap": {
            "desc": "می‌توانید تعداد نامحدودی نیروی نظامی داشته باشید.",
        },
        "NoSupplyMalus": {
            "desc": "نیروهای نظامی دچار جریمه تدارکات نمی‌شوند.",
        },
        "HealerCampOnly": {
            "desc": "[HealerCamp] تنها اردوگاه نظامی است که می‌توانید بسازید.",
        },
        "BrawlerCampOnly": {
            "desc": "[BrawlerCamp] تنها اردوگاهی است که می‌توانید بسازید.",
        },
        "NoMilitaryCamp": {
            "desc": "نمی‌توانید اردوگاه نظامی بسازید.",
        },
        "Vampire": {
            "desc": "فرمانده شما یک [Vampirism] است. هرگاه دشمنی را بکشد، آن دشمن به‌عنوان یک [WeakVampirism] تحت کنترل شما بازمی‌گردد.",
        },
        "HumanSpawn": {
            "desc": "دورف‌های طردشده تنها موجودات نقشه هستند؛ آن‌ها را با فرمانده خود بکشید تا به زیرمجموعه‌های تحت کنترل شما تبدیل شوند.",
        },
        "OwlGolemStart": {
            "desc": "تمام قبایل بازی را با یک [OwlTitan] آغاز می‌کنند. تنها او می‌تواند وارد قلمرو دشمن شود. می‌توانید مانند یک ساختمان ارتقایش دهید تا قوی‌تر شود.",
        },
        "OwlGolemRules": {
            "desc": "وقتی یک [OwlTitan] بمیرد، قبیله‌اش حذف می‌شود. اگر دو نگهبان در یک منطقه با هم روبه‌رو شوند، آن منطقه قفل می‌شود و تا زمانی که تنها یکی زنده بماند نمی‌توانند بگریزند.",
        },
        "NoTHDecolo": {
            "desc": "قبایل در صورت از دست دادن [OwlTitan] خود حذف می‌شوند. منطقه [TownHall] قابل تصرف‌زدایی نیست.",
        },
        "YggdrasilPortals": {
            "desc": "[YggdrasilPortal]s گشوده شده‌اند. بستن آن‌ها به شما نعمتی اعطا می‌کند.",
        },
        "YggdrasilStart": {
            "desc": "[Yggdrasil] در کنار تالار شهر شماست و از ابتدا تصرف شده است.",
        },
        "WarbandFromTerritory": {
            "desc": "به ازای هر منطقه تحت کنترل خود +::value:: [Warband] و در صورت توسعه‌یافته بودن منطقه +::value1:: دریافت می‌کنید.",
        },
        "FindTheBifrost": {
            "desc": "بایفراست را بیابید و برای فرار از قلمرو آن را کاوش کنید. نیازی به تصرف منطقه نیست، اما باید دشمنان محافظ آن را بکشید.",
        },
        "CenterSea": {
            "desc": "کاشی مرکزی دریاست.",
        },
        "RandomVolcano": {
            "desc": "جریان‌های ماگما به‌طور تصادفی پدیدار می‌شوند و مناطق کامل را برای چند ماه غیرقابل استفاده می‌کنند؛ وای به حال موجودات زنده‌ای که به‌موقع آنجا را ترک نکنند.",
        },
        "CantCloseAnimalDens": {
            "desc": "[WolvesCave]s و [Foxhole]s را نمی‌توان تصرف کرد یا بست.",
        },
        "ScarceResources": {
            "desc": "بیشتر مناطق این قلمرو جایگاه‌های ساخت‌وساز کمی دارند و تحت تأثیر [IdavollMalus] هستند که تولید منابع را دشوارتر می‌کند.",
        },
        "WithOasis": {
            "desc": "برخی [Oasis]s حاصلخیز و نادر، جایگاه‌های ساخت‌وساز و منابع بیشتری دارند و به لطف [IdavollBonus] از افزایش تولید برخوردارند.",
        },
        "WormActivity": {
            "desc": "[Oasis]s تصرف‌شده به‌طور دوره‌ای [Sandworm]s را جذب می‌کنند.",
        },
        "NiflheimIsland": {
            "desc": "بازی را در یکی از پنج جزیره مختلف نقشه آغاز می‌کنید. دروازه‌های منتهی به جزایر دیگر را بیابید تا کاوش و گسترش یابید.",
        },
        "NiflheimWinter": {
            "desc": "زمستان ۶ ماه طول می‌کشد.",
        },
        "NiflheimPortal": {
            "desc": "دروازه‌ها پس از کشف شدن به نیروهای نظامی و کاوشگر اجازه جابه‌جایی میان جزایر مختلف را می‌دهند. اگر دو دروازه متصل تصرف شوند، غیرنظامیان نیز می‌توانند از آن‌ها عبور کنند.",
        },
        "NiflheimTownhall": {
            "desc": "در جزایر، می‌توان [TownHall]s اضافی را تعمیر کرد و برای گسترش قلمرو از آن‌ها استفاده نمود.",
        },
        "NidavellirMiners": {
            "desc": "هر قبیله بازی را با یک معدن آغاز می‌کند. معدن‌چیان می‌توانند بدون نیاز به ساختمان به هر منطقه‌ای بروند و استخراج کنند.",
        },
        "NidavellirDeposits": {
            "desc": "معادن کانسنگ، جایگاه‌های ساخت‌وساز مناطق را مسدود می‌کنند. از معدن‌چیان برای از بین بردن آن‌ها و افزایش ظرفیت ساخت منطقه استفاده کنید.",
        },
        "NidavellirFog": {
            "desc": "نیروهای کاوشگر با ورود به یک منطقه مه را فوراً پراکنده می‌کنند. اگر منطقه‌ای مدتی بدون بازدید بماند، دوباره در تاریکی فرو می‌رود.",
        },
        "VanaheimFoes": {
            "desc": "تمام موجودات وحشی نقشه، نسخه‌های بدوی و خطرناک‌تری از حیوانات نورثگارد هستند.",
        },
        "VanaheimClear": {
            "desc": "موجودات وحشی به بیرون از منطقه خود گسترش می‌یابند و به‌تدریج کنترل مناطق پاکسازی‌شده را دوباره به دست می‌گیرند.",
        },
        "WithLavaTile": {
            "desc": "مناطقی که تا زمستان پر از گدازه هستند و در زمستان می‌توانید در آن‌ها کانسنگ بیابید. با این حال، در تابستان ساختمان‌ها آتش می‌گیرند.",
        },
        "NoWoodConsumption": {
            "desc": "هیچ چوبی مصرف نخواهید کرد.",
        },
        "RimesteelReplaceIron": {
            "desc": "هر هزینه [Iron] با [RimeSteel] جایگزین می‌شود",
        },
        "WithMuspelheimForge": {
            "desc": "یک [MuspelheimAnvil] در نزدیکی آتشفشان قرار دارد و می‌توان از آن برای ساخت ارتقاهای منحصربه‌فرد استفاده کرد.",
        },
        "BifrostTower": {
            "desc": "برج‌ها سریع‌تر ساخته می‌شوند، مقاوم‌ترند و بدون نیاز به [Stone] یا [TownHall] ارتقایافته قابل ارتقا هستند؛ اما هزینه نگهداری آن‌ها بیشتر است.",
        },
        "EndOfBonuses804": {
            "desc": "تمام زمستان‌هایی که تا سال ۸۰۴ از آن‌ها جان سالم به در ببرید، دسترسی به پاداش‌های جدید می‌دهند.",
        },
        "FillZonesWithGolems": {
            "desc": "گولم‌های بسیاری در این قلمرو پرسه می‌زنند. کشتن آن‌ها تنها راه به دست آوردن آهن، سنگ و فولاد یخی است.",
        },
        "SharedRimesteel": {
            "desc": "از فولاد یخی می‌توان برای ساخت رون‌های قدرتمندی در [MuspelheimAnvil] استفاده کرد که بر تمام قبایل اثر می‌گذارند.\nذخیره فولاد یخی میان همه بازیکنان مشترک است.",
        },
        "LightalfarCamps": {
            "desc": "این قلمرو سرزمین مادری [LightalfarFaction]s است.",
        },
        "BifrostMidgardIntroRealm": {
            "desc": "این قلمرو قوانین ویژه کمتری دارد و آغاز خوبی برای آشنایی با بایفراست است.",
        },
        "MilitaryXPDoubled": {
            "desc": "کسب [MilitaryXP] افزایش یافته است.",
        },
        "MilitaryCampIncreaseWarband": {
            "desc": "اردوگاه‌های نظامی [Warband] بیشتری فراهم می‌کنند.",
        },
        "FreeMilitaryUnits": {
            "desc": "تمام نیروهای نظامی رایگان هستند.",
        },
        "FreeWarchief": {
            "desc": "فرمانده شما رایگان است.",
        },
        "HigherFoodConsumption": {
            "desc": "مصرف [Food] افزایش یافته است.",
        },
        "FoodGainOnKill": {
            "desc": "به ازای هر نیروی کشته‌شده [Food] دریافت کنید.",
        },
        "ManyDens": {
            "desc": "لانه‌های بیشتری در نقشه وجود دارد.",
        },
        "VillagerWerewolf": {
            "desc": "برخی روستاییان گرگینه هستند! آن‌ها می‌توانند دیگران را گاز بگیرند و نفرین را گسترش دهند. هنگام ماه کامل تغییر شکل می‌دهند، مراقب باشید!",
        },
        "PopGrowth": {
            "desc": "روستاییان سریع‌تر وارد قبیله می‌شوند.",
        },
        "NoScoutLimit": {
            "desc": "هیچ محدودیتی برای تعداد دیده‌بان‌هایی که می‌توانید استخدام کنید وجود ندارد.",
        },
        "ZerkerSeason": {
            "desc": "یک رویداد تکرارشونده شکل تمام برزرکرهای بازیکنان را تغییر می‌دهد و آن‌ها را به نوع جدیدی از برزرکر تبدیل می‌کند.",
        },
        "IncreasedConsumption": {
            "desc": "رویدادی باعث افزایش مصرف [Food]، [Wood] یا [Money] شما خواهد شد.",
        },
        "KoboldKing": {
            "desc": "پادشاه کوبولدها قلمرو خود را در مرکز نقشه برپا کرده است.",
        },
        "KoboldKingFam": {
            "desc": "[KoboldFaction] زیادی در سراسر نقشه وجود دارند؛ نحوه برخورد شما با آن‌ها بر نظر پادشاه اثر می‌گذارد.",
        },
        "FafnirDemands": {
            "desc": "فافنیر نیرومند در مرکز نقشه ایستاده و منتظر پیشکش شماست. خواسته‌هایش را برآورده کنید تا در امان بمانید، وگرنه گرفتار خشم او خواهید شد.",
        },
        "Gemstone": {
            "desc": "می‌توانید [GemstoneDeposit]s پیدا کنید.",
        },
        "SacredLands": {
            "desc": "چهار سنگ در نزدیکی مرکز نقشه قرار دارند. آن‌ها بسته به تولید نقشه، قدرت‌های متفاوتی دارند که می‌توانند به قبیله شما کمک کنند. کنترل تمام سنگ‌ها را به دست بگیرید تا تمام توان آن‌ها آزاد شود.",
        },
        "SacredLandsMilitary": {
            "desc": "موجودات وحشی پرتعدادتر هستند.\nهر نیروی نظامی -::percent_value:: ارزان‌تر است و -::percent_value1:: غذای کمتری مصرف می‌کند.",
        },
        "SacredLandsLore": {
            "desc": "هر دانش +::percent_value:: گران‌تر است.\nتعداد فراوانی [CircleStone]s و ساختمان‌های [Lore]s برای یافتن وجود دارد.",
        },
        "SacredLandsEco": {
            "desc": "هزینه نگهداری ساختمان‌ها ::percent_value:: افزایش می‌یابد.\nبا این حال، بازی را با ۲ [DwarfChampion]s آغاز می‌کنید و می‌توانید [GoldDeposit] پیدا کنید.",
        },
        "SacredLandsFame": {
            "desc": "مناطق جایگاه‌های ساخت‌وساز کمتری دارند، اما همه آن‌ها دارای منابع غذا هستند.",
        },
        "FullScoutedAtStart": {
            "desc": "تمام نقشه از ابتدا دیده‌بانی و آشکار است.",
        },
        "ProductionMoreExpansive": {
            "desc": "ساختمان‌های تولیدی ::percent_value:: گران‌تر هستند. با این حال، نیروهای نظامی ::percent_value1:: ارزان‌ترند.",
        },
        "ManyVegvisir": {
            "desc": "تعداد زیادی [Vegvisir]s وجود خواهد داشت.",
        },
        "WithRimesteel": {
            "desc": "تعدادی [RimeSteelDeposit] در سراسر نقشه پراکنده شده‌اند و یک رگه [RimeSteelDeposit] در مرکز نقشه یافت می‌شود. پس از اتمام، این رگه دوباره احیا می‌شود و امکان استخراج مکرر را می‌دهد.",
        },
        "GodsForge": {
            "desc": "۳ کوره خدایان در ساختمان آهنگری خود خواهید یافت. هر یک پاداش ویژه‌ای به شما می‌دهد.",
        },
        "CastleAssault": {
            "desc": "دژی به‌شدت مستحکم در قلب نقشه ایستاده است. هنگامی که به آن حمله شود، با اعزام نیروهای دفاعی برای دفع یورش از خود دفاع می‌کند.",
        },
        "SideCastle": {
            "desc": "چندین قلعه کوچک‌تر پیرامون دژ اصلی قرار دارند و در دفاع به آن متصل‌اند. این پاسگاه‌ها با تقویت دفاع دژ و اجرای ضدحمله از آن پشتیبانی می‌کنند.",
        },
    },
    "battle": {
        "CallBlood": {
            "name": "ندای خون",
            "description": "قبایل دیگر تشنه خون شما هستند. زنده بمانید و آن‌ها را روانه والهالا کنید.",
        },
        "InnerSea": {
            "name": "دریای درونی",
            "description": "دریای درونی را دور بزنید و تمام رقبای خود را یکی پس از دیگری شکست دهید.",
        },
        "Cursed": {
            "name": "نفرین‌شده",
            "description": "والدمار دراوگارهای جدیدی از میان مردگان احضار می‌کند. با قبایل دیگر هم‌تیم شوید تا محافظان یخی او را شکست دهید و خودش را بکشید.",
        },
        "VikingsGlory": {
            "name": "شکوه وایکینگ",
            "description": "تنها قبایلی که بیشترین شهرت را دارند، پاداش‌ها را از آن خود خواهند کرد.",
        },
        "NewSettlers": {
            "name": "ساکنان جدید",
            "description": "روستاییان فراوانی خواهید داشت؛ به همراه تمام دردسرهایی که با خود می‌آورند.",
        },
        "LazyVillagers": {
            "name": "روستاییان تنبل",
            "description": "روستاییان غذا جمع‌آوری نمی‌کنند. در عوض آن‌ها را در ساختمان‌ها بگمارید.",
        },
        "RaceYggdrasil": {
            "name": "مسابقه به سوی ایگدراسیل",
            "description": "برای تصرف ایگدراسیل باید غذای بسیار زیادی جمع‌آوری کنید. اما فراموش نکنید که باید بتوانید آن را ذخیره هم بکنید.",
        },
        "SwampsDeath": {
            "name": "باتلاق‌های مرگ",
            "description": "فضای زیادی برای ساخت‌وساز ندارید. هوشمندانه انتخاب کنید یا بیشتر از معمول گسترش یابید.",
        },
        "Invasion": {
            "name": "هجوم از هلهایم",
            "description": "برای مقابله با دروازه‌های هلهایم تنها هستید. پیش از پایان زمان گسترش یابید و فشار را حفظ کنید.",
        },
        "MarketSupplier": {
            "name": "تأمین‌کننده چیره‌دست",
            "description": "[MarketPlace]s ارزان و کارآمد هستند. ساخت تعداد زیادی از آن‌ها می‌تواند ایده خوبی باشد.",
        },
        "BeyondSea": {
            "name": "آنسوی دریا",
            "description": "پیروزی در سرزمین اصلی نیست. اسکله بسازید و بهترین بازرگان جهان شناخته‌شده شوید.",
        },
        "ImportedKnowledge": {
            "name": "دانش وارداتی",
            "description": "ثروت بیندوزید و با قدرت پول، دانش خریداری کنید.",
        },
        "WinterHere": {
            "name": "زمستان در راه است",
            "description": "آیا واقعاً می‌توان هر زمستان از پس یک کولاک هولناک برآمد؟ به‌زودی پاسخش را خواهید فهمید.",
        },
        "Oppressed": {
            "name": "دفاع از ستمدیده",
            "description": "هم‌زمان با دفاع از متحد ضعیف‌تر خود، دشمنانتان را نابود کنید.",
        },
        "Surrounded": {
            "name": "در محاصره",
            "description": "چه می‌شود اگر تمام دشمنان پیرامون شما باشند؟ نگذارید بیش از حد گسترش یابند!",
        },
        "SaveBifrost": {
            "name": "بایفراست",
            "description": "برای تصرف [BifrostLore] بشتابید و از آن در برابر قبایل دیگر محافظت کنید!",
        },
        "KeepSimple": {
            "name": "ساده نگهش دار",
            "description": "هیچ ارتقای ساختمان غیرنظامی یا بهبود ابزاری در کار نیست. باید با امکانات بسیار کم کارهای بزرگی انجام دهید.",
        },
        "WiseOne": {
            "name": "فرزانه",
            "description": "[BigSword] را تصرف کنید و با انباشت دانش به پیروزی برسید.",
        },
        "GreedPrice": {
            "name": "بهای طمع",
            "description": "سرزمین را کاوش کنید تا منابعی را که نمی‌توانید تولید کنید بیابید.",
        },
        "Dystopia": {
            "name": "پادآرمان‌شهر",
            "description": "همیشه شاد بودن خبر خوبی است. برای حفظ شادی خود، از پس [SpecterWarrior] برآیید.",
        },
        "HostileLands": {
            "name": "سرزمین‌های متخاصم",
            "description": "در گسترش قلمرو بیش از حد کند نباشید. چریک‌ها قدرتمندند و می‌توانند پیروزی آسانی به ارمغان بیاورند.",
        },
        "Frozen": {
            "name": "دروازه‌های یخ‌زده",
            "description": "آن‌قدر زنده بمانید که انبوه یخ‌زده دشمنانتان را نابود کند. میان دو موج حمله یخ‌زده، اگر می‌توانید خودتان آن‌ها را بکشید.",
        },
        "MuspellWrath": {
            "name": "خشم موسپل",
            "description": "بیش از رقبای خود [GiantFire]s بکشید. لحظه‌ای درنگ نکنید؛ رقبایتان به اندازه شما تشنه نبردند!",
        },
        "Wyverns": {
            "name": "انبوه وایورن‌ها",
            "description": "وایورن‌ها، وایورن‌های زامبی، وایورن‌های غول‌پیکر... بزن بریم به میدان!",
        },
        "ValkyrieGalore": {
            "name": "فراوانی والکیری‌ها",
            "description": "اگر خودتان نمی‌توانید هلهایم را به‌اندازه کافی در کنترل نگه دارید، دست‌کم نگذارید دشمنانتان این کار را بکنند.",
        },
        "GemCutter": {
            "name": "گوهرتراش",
            "description": "فروش گوهرسنگ‌ها بهترین راه برای کسب ثروت است.",
        },
        "OdinsGlory": {
            "name": "در راه شکوه اودین",
            "description": "به‌سرعت گسترش یابید تا پیش از دشمنان به معادن فراوان آهن دست یابید.",
        },
        "BefriendJotnar": {
            "name": "دوستی با یوتنار",
            "description": "از [GiantFaction]s دفاع کنید و نخستین قبیله‌ای باشید که با آن‌ها دوست می‌شود.",
        },
        "KoboldInfestation": {
            "name": "هجوم کوبولدها",
            "description": "برای پیروزی باید قلمروهای زیادی را کنترل کنید؛ اما کوبولدها به‌سرعت گسترش می‌یابند...",
        },
        "MyrkalfarUprising": {
            "name": "قیام میرکالفار",
            "description": "راگناروک بی‌رحم است، میرکالفارها تهاجمی‌اند و فوران‌ها پیاپی رخ می‌دهند. حتی صرفِ زنده ماندن هم چالشی بزرگ خواهد بود.",
        },
        "DeathMatch": {
            "name": "نبرد مرگ",
            "description": "هر سال تورنمنتی همه فرماندهان را روبه‌روی هم قرار می‌دهد. تمرین کنید و قدرت بگیرید تا آخرین نفرِ ایستاده باشید.",
        },
        "NoGodNoMaster": {
            "name": "نه خدایی و نه اربابی",
            "description": "دانش‌ها را باید از راه تجربه آموخت؛ این بار هیچ خدایی به کمک شما نمی‌آید.",
        },
        "NidavellirDoor": {
            "name": "تهدیدهایی از زیرزمین",
            "description": "از حملات دورف‌ها جان سالم به در ببرید و [NidavellirGate] را نابود کنید.",
        },
        "Foxholes": {
            "name": "لانه‌های روباه",
            "description": "به قلمرو [Fox]s وارد شده‌اید. از حملات آن‌ها جان سالم به در ببرید و سایر قبایل را حذف کنید.",
        },
        "HowToTrainYourWyvern": {
            "name": "چگونه وایورن خود را تربیت کنید",
            "description": "از [BabyWyvernDen] رهاشده محافظت کنید تا تخم سر باز کند.",
        },
        "TheGreatHunt": {
            "name": "شکار بزرگ",
            "description": "فقط شما، طبیعت وحشی و یک وارگ رهاشده. او را بیابید و بکشید تا مهارت شکار خود را ثابت کنید.",
        },
        "GloriousLands": {
            "name": "سرزمین‌های باشکوه",
            "description": "این سرزمین تمام منابع مورد نیاز شما را دارد. تنها کاری که باید بکنید گسترش یافتن و انباشت [Fame] سریع‌تر از رقبایتان است.",
        },
        "Minopoly": {
            "name": "انحصار معدن",
            "description": "[DwarfFaction]s مالکیت کانسنگ‌ها را از آن خود کرده‌اند. پس اگر به آن‌ها نیاز دارید، بهتر است رابطه خوبی با آن‌ها داشته باشید.",
        },
        "RisingFromTheAbyss": {
            "name": "برخاسته از ژرفا",
            "description": "[MarmennillFaction]s جزیره را محاصره کرده‌اند و قصد معامله دارند.",
        },
        "NoPersonality": {
            "name": "دانش نویافته",
            "description": "در این سرزمین نمی‌توانید به دانش قبیله خود تکیه کنید. در عوض باید پژوهش کنید و رازی را که در دل این سرزمین نهفته است بیاموزید.",
        },
        "LeftBehind": {
            "name": "جا مانده",
            "description": "هیچ درختی در این سرزمین نمی‌روید، پس باید با بقایای یک سکونتگاه متروکه سر کنید.",
        },
        "Medic": {
            "name": "قرنطینه",
            "description": "این هیولای اساطیری برای زنده ماندن در این سرزمین‌های سمی به کمک شما نیاز دارد. به افراد زیادی نیاز خواهید داشت، اما بیماری سریع گسترش می‌یابد و بی‌رحم است.",
        },
        "BattleRoyale": {
            "name": "فاجعه بزرگ",
            "description": "پیش از آنکه آتشفشان سرزمین را به کلی نابود کند، گسترش یابید و از آن بهره برداری کنید. باید سریع عمل کنید.",
        },
        "FarEye": {
            "name": "دور از چشم",
            "description": "باید تا ژرفای سرزمین گسترش یابید تا به منابع لازم برای تصرف سرزمین افسانه‌ای ایگدراسیل دست پیدا کنید.",
        },
        "LandsAfterMorrowind": {
            "name": "سرزمین‌های فراموشی",
            "description": "دروازه‌های فراموشی را مهروموم کنید و تسلیم تاریکی نشوید.",
        },
        "CarvedStone": {
            "name": "حک‌شده بر سنگ",
            "description": "سرزمین مقدس را تصرف کنید و شگفتی خود را بر آن بنا کنید تا نفوذتان را بر سراسر سرزمین تثبیت نمایید.",
        },
        "GodsFury": {
            "name": "خشم خدایان",
            "description": "نگاه خدایان به شما دوخته شده است و فرصتی برای آسودن نخواهید داشت.",
        },
        "ShardsMisfortune": {
            "name": "تکه‌های بدبختی",
            "description": "گولم‌های فراوانی را که آتشفشان می‌فرستد شکست دهید و از هسته آهنی آن‌ها برای بازسازی شمشیر اودین استفاده کنید.",
        },
        "RoughSeas": {
            "name": "دریاهای طوفانی",
            "description": "دریا همه قبایل را از هم جدا کرده است. از بندرها برای دیده‌بانی و یورش به سرزمین‌ها جهت تأمین هر آنچه نیاز دارید استفاده کنید.",
        },
        "GoldRush": {
            "name": "تب طلا",
            "description": "استخراج از [GoldDeposit] تنها راه تولید [Money] است.",
        },
        "ForValhalla": {
            "name": "در راه والهالا",
            "description": "دلیرترین جنگجویان خود را قربانی کنید تا لطف خدایان را به دست آورید.",
        },
        "Titanomachy": {
            "name": "نبرد تایتان‌ها",
            "description": "تمام قبایل بازی را با یک [OwlTitan] آغاز می‌کنند. اگر دو نگهبان به هم برسند، باید تا پای مرگ بجنگند. وقتی نگهبانی بمیرد، قبیله‌اش حذف می‌شود.\n\nنگهبان خود را به بهترین تبدیل کنید و پیش از آنکه دیگران بیش از حد قوی شوند، شکستشان دهید.",
        },
        "AgeOfVampire": {
            "name": "عصر خون‌آشام‌ها",
            "description": "فرمانده شما و [Dracula] دو شب‌گرد باقی‌مانده هستند. تنها یکی می‌تواند زنده بماند. پیش از آنکه به سراغتان بیاید، او را بکشید.",
        },
        "BattleForMidgard": {
            "name": "نبرد برای میدگارد",
            "description": "ایگدراسیل از قلمروهای بسیاری مورد حمله قرار گرفته است. دروازه‌ها در حال بیدار شدن هستند و ارتش‌ها برای نابودی آن می‌آیند. در برابر حملات ایستادگی کنید و دروازه‌ها را ببندید تا به این ماجرا پایان دهید.",
        },
        "WarIsTheOption": {
            "name": "بی‌هزینه، بی‌رحم",
            "description": "بدون محدودیت نیرو استخدام کنید، اما سربازان شما اشتهایی سیری‌ناپذیر دارند! هر دشمن شکست‌خورده غذا می‌دهد. تمام مخالفان را محو کنید!",
        },
        "NomadicWar": {
            "name": "خشم برزرکر",
            "description": "تمام قبایل می‌توانند در اردوگاه جنگجویان خیابانی برزرکر آموزش دهند، اما مراقب باشید! هر چند ماه یک‌بار، تمام جنگجویان به یک نوع واحد و مهارنشدنی تبدیل می‌شوند.",
        },
        "WolfHunger": {
            "name": "خیانت در مهتاب",
            "description": "گرگینه‌ها میان مردم شما پنهان شده‌اند! هنگام ماه کامل بیدار خواهند شد—پیش از آنکه دیر شود پیدایشان کنید.",
        },
        "LongLivesTheKing": {
            "name": "میان جنگ و صلح",
            "description": "با افزایش اعتبار خود نزد پادشاه کوبولد اعتماد او را جلب کنید و هم‌زمان از او در برابر حملات دشمن دفاع نمایید. بقای او کلید فتح سرزمین شماست.",
        },
        "SacredLands": {
            "name": "سرزمین‌های مقدس",
            "description": "چهار سنگ قدرتمند در مرکز سرزمین قرار دارند که هر یک مسیر متفاوتی به سوی پیروزی را تقویت می‌کنند: سلطه نظامی، شهرت، تجارت و خرد. آن‌ها را هوشمندانه کنترل کنید تا دست بالا را بگیرید.",
        },
        "WarIsNotAnOption": {
            "name": "جنگ راه‌حل نیست",
            "description": "فافنیر به‌طور منظم پیشکش می‌طلبد. قبیله‌ای که کمترین پیشکش را بدهد گرفتار خشم او خواهد شد. سخاوتمند باشید یا نابود شوید.",
        },
        "GodsMonument": {
            "name": "بناهای یادبود کهن",
            "description": "خدایان از بالا نظاره‌گرند و تشنه پیشکش‌اند. از طریق کوره‌های مقدس باید بناهای یادبودی باشکوه برپا کنید تا برکت آن‌ها را به دست آورید. تنها کسانی که آن‌ها را گرامی بدارند از آزمون‌های پیش رو جان سالم به در می‌برند.",
        },
        "Wartime": {
            "name": "طوفان پولک و فولاد",
            "description": "وایورن‌های مرگبار در آسمان اوج می‌گیرند و تنها نیرومندترین ارتش‌ها زنده می‌مانند. نیروهای خود را تقویت کنید، بر دشمنان مسلط شوید و با آتش و فولاد پیروزی را از آن خود سازید.",
        },
        "BreakTheWalls": {
            "name": "دیوارها فرو خواهند ریخت",
            "description": "دژ دشمن را محاصره کنید و دیوارهایش را در هم بشکنید. از نیروهای خود در برابر ضدحملات بی‌امان دفاع کنید و با قدرت و راهبرد به پیروزی برسید.",
        },
    },
    "settings": {
        "ShadowQuality": {
            "props.selectIntValues.line0.name": "هیچ‌کدام",
            "props.selectIntValues.line1.name": "پایین",
            "props.selectIntValues.line2.name": "متوسط",
            "props.selectIntValues.line3.name": "بالا",
            "props.selectIntValues.line4.name": "بسیار بالا",
        },
        "DisplayMode": {
            "props.selectIntValues.line0.name": "تمام‌صفحه",
            "props.selectIntValues.line1.name": "بدون حاشیه",
            "props.selectIntValues.line2.name": "پنجره‌ای",
        },
        "VSync": {
            "props.selectIntValues.line0.name": "خودکار",
            "props.selectIntValues.line1.name": "روشن",
            "props.selectIntValues.line2.name": "خاموش",
        },
        "MasterServerZone": {
            "props.selectStringValues.line0.name": "بین‌المللی",
            "props.selectStringValues.line1.name": "سرزمین اصلی چین",
            "props.selectStringValues.line2.name": "روسیه",
        },
        "ColorBlindMode": {
            "props.selectIntValues.line0.name": "هیچ‌کدام",
            "props.selectIntValues.line1.name": "پروتانوپیا (سرخ‌کوری)",
            "props.selectIntValues.line2.name": "دوترانوپیا (سبزکوری)",
            "props.selectIntValues.line3.name": "تریتانوپیا (آبی‌کوری)",
        },
    },
    "startWith": {
        "RavenKrownColo": {
            "texts.desc": "همه می‌توانند مناطق جدید را با [Money] تصرف کنند.",
        },
        "RavenTHMoney": {
            "texts.desc": "[TownHall] سایر قبایل ::value:: برابر بیشتر [Money] تولید می‌کند و پس از ارتقا ::value1:: برابر می‌شود.",
        },
        "GoatFeastBoost": {
            "texts.desc": "تمام جشن‌های تیمی قوی‌تر هستند.",
        },
        "GoatSheepKillReduc": {
            "texts.desc": "هرگاه قبیله دیگری یک [Sheep] قربانی کند، هزینه جشن بعدی ::percent_value:: کاهش می‌یابد.",
        },
        "WolfMilitaryConsoReduc": {
            "texts.desc": "تمام نیروهای نظامی منابع کمتری مصرف می‌کنند.",
        },
        "WolfMilitaryCostReduc": {
            "texts.desc": "هر بار که قبیله گرگ یک موجود وحشی را بکشد، هزینه نیروی نظامی بعدی سایر قبایل ::percent_value:: کاهش می‌یابد.",
        },
        "StagFameBoost": {
            "texts.desc": "وسعت قلمرو به تمام قبایل [Happy] و [Fame] بیشتری می‌دهد.",
        },
        "StagUnitBoost": {
            "texts.desc": "به ازای هر ::value:: [Fame] اندوخته‌شده توسط قبیله گوزن، تولید و قدرت حمله قبایل متحد ::percent_value2:: افزایش می‌یابد.",
        },
        "BoarTerritoryPop": {
            "texts.desc": "هر منطقه حداکثر جمعیت را به میزان +۲ افزایش می‌دهد.",
        },
        "BoarLoreMaster": {
            "texts.desc": "هر بار که قبیله گراز دانشی را باز کند، قبایل متحد ::percent_value:: از هزینه [Lore] آن را دریافت می‌کنند.",
        },
        "BearWinterMalusReduc": {
            "texts.desc": "در طول زمستان، جریمه تولید تمام قبایل کاهش می‌یابد و پاداش دفاعی دریافت می‌کنند.",
        },
        "BearKaijaBuffOnAllies": {
            "texts.desc": "[BearMaiden] در قلمرو قبایل متحد پاداش سرعت حرکت و دفاع می‌گیرد و سلامتی خود را بازیابی می‌کند.",
        },
        "SnakeClanKnowledge": {
            "texts.desc": "تمام قبایل می‌توانند به دانش قبایل دیگر دسترسی داشته باشند.",
        },
        "SnakeScorchedAllies": {
            "texts.desc": "[WarchiefSnake] می‌تواند از [ScorchedEarth] در مناطق متحدان استفاده کند و آن‌ها دچار جریمه [BadSwidden] نمی‌شوند.",
        },
        "DragonFightCivilians": {
            "texts.desc": "نیروهای غیرنظامی تمام قبایل می‌توانند از قلمرو خود خارج شوند.",
        },
        "DragonEverybodyGotAThrall": {
            "texts.desc": "هنگامی که قبیله اژدها [Slave]s خریداری کند، قبایل متحد ۱ عدد دریافت می‌کنند. آن‌ها [Food] جمع‌آوری می‌کنند و می‌توانند در ساختمان‌های تولیدی گمارده شوند. (حداکثر: ::value::)",
        },
        "OxProductionBoost": {
            "texts.desc": "نیروهای قبایل متحد +::percent_value:: پاداش تولید دارند.",
        },
        "OxProductionBoostUsingMilitary": {
            "texts.desc": "تولید سایر قبایل متناسب با تعداد نیروهای نظامی‌ای که دارند افزایش می‌یابد.",
        },
        "KrakenGhosts": {
            "texts.desc": "هر بار که یکی از نیروهای قبیله دیگر بمیرد، شانس تبدیل شدن به یک [SpecterWarrior] را دارد.\n[SpecterWarrior] بر [Happy] اثر نمی‌گذارد.",
        },
        "KrakenHighTideBuff": {
            "texts.desc": "نیروهای سایر قبایل در مناطق [HighTide] به میزان ::percent_value:: قدرت حمله و دفاع به دست می‌آورند.",
        },
        "HorseDwarves": {
            "texts.desc": "سایر قبایل بازی را با یک [DwarfChampion] آغاز می‌کنند تا در معدن‌کاوی و آهنگری به آن‌ها کمک کند.",
        },
        "HorseSharedUpgrades": {
            "texts.desc": "هر ساختمانی که توسط قبیله اسب ارتقا یابد و هر ابزاری که بسازد، +::percent_value:: پاداش تولید به کارگران هم‌نوع در قبایل متحد نیز می‌دهد.",
        },
        "LynxSpiritAnimals": {
            "texts.desc": "سایر قبایل هنگام کشتن حیوانات، شانس احضار ارواح حیوانات خود برای جنگیدن در کنارشان را دارند.",
        },
        "LynxHunterPathXP": {
            "texts.desc": "هنگامی که قبیله سیاه‌گوش دانشی از مسیر شکارچی باز کند، قبایل متحد ::value:: [MilitaryXP] دریافت می‌کنند.",
        },
        "SquirrelStockpiling": {
            "texts.desc": "تمام قبایل در پیش‌بینی زمستان تولید بیشتری دارند.",
        },
        "SquirrelAllyStoveProduction": {
            "texts.desc": "[Squirrel] مواد اولیه مناطق متحدان را که دارای [Stove] هستند به دست می‌آورد.",
        },
        "RatNoWoundedMalus": {
            "texts.desc": "هیچ نیروی مجروحی نیازی به [Happy] ندارد.",
        },
        "RatSharedPurification": {
            "texts.desc": "تا زمانی که [Purification]s قبیله موش در حال سوختن هستند، روستاییان قبایل متحد ::percent_value:: سریع‌تر وارد می‌شوند.",
        },
        "EagleBoneyard": {
            "texts.desc": "هر بار که منطقه‌ای پاکسازی شود، به یک [Boneyard] تبدیل می‌شود که نیروهای متحد را درمان می‌کند.",
        },
        "EagleVedrfolnir": {
            "texts.desc": "بازی را با [Vedrfolnir] آغاز می‌کنید که پیش از ترک قلمرو، ۱۰ منطقه را برای شما آشکار می‌سازد.",
        },
        "LionKnowledgeRecruit": {
            "texts.desc": "تمام قبایل می‌توانند به‌جای [Money] با صرف [Lore] نیروهای نظامی استخدام کنند.",
        },
        "LionNoTHUpgrade": {
            "texts.desc": "قبایل وایکینگ می‌توانند بدون ارتقای اولیه [TownHall] خود، ساختمان‌ها را ارتقا دهند.",
        },
        "StoatSharedLevy": {
            "texts.desc": "این قبیله از همان ابتدا می‌تواند مالیات‌های دوک‌نشین را با تمام قبایل دیگر به اشتراک بگذارد.",
        },
        "StoatLivabilityBoost": {
            "texts.desc": "افزایش [Livability] در قلمرو یک قبیله وایکینگ، تولید آن منطقه را ::percent_value:: افزایش می‌دهد.",
        },
        "OwlBranchLoreProduce": {
            "texts.desc": "[OwlBranch]s قرار داده‌شده در قلمرو قبایل متحد، [Lore] تولید می‌کنند.",
        },
        "OwlBuildings": {
            "texts.desc": "ساختمان‌های قبایل متحد سریع‌تر و بدون نیاز به روستایی ساخته می‌شوند.",
        },
        "PackWarchiefXP": {
            "texts.desc": "فرماندهان قبایل متحد با باز شدن هر سطح از مسیر نظامی ارتقای سطح می‌گیرند. هر سطح +::percent_value:: پاداش قدرت حمله و دفاع می‌دهد.",
        },
        "PackSharedXP": {
            "texts.desc": "قبایل متحد ::percent_value:: از [MilitaryXP] کسب‌شده توسط قبیله سگ شکاری را دریافت می‌کنند.",
        },
        "TurtleCaravanForEveryone": {
            "texts.desc": "قبایل متحد می‌توانند از [TownHall] خود یک [Caravan] خریداری کنند.",
        },
        "TurtleBuyVillager": {
            "texts.desc": "قبایل متحد می‌توانند [Food] خرج کنند تا [Villager] بعدی فوراً وارد شود.",
        },
        "HippogriffBBQForEveryone": {
            "texts.desc": "کارگران متخصص سایر قبایل در لحظه آغاز [Ignite]، به ازای هر [Brazier] فعال +::percent_value:: تولید به دست می‌آورند.",
        },
        "HippogriffMyForgeIsYourForge": {
            "texts.desc": "نیروهای قبیله هیپوگریف ارتقاهای ساخته‌شده در آهنگری خود را با نیروهای قبایل متحد در همان منطقه به اشتراک می‌گذارند.",
        },
    },
    "bifrostModifier": {
        "FoesHealth": {
            "name": "پوست سپرگونه",
            "desc": "دشمنان <font color=\"::color::\">+::percent_value::</font> <img src=\"/i/ILifePoints\"/> سلامتی دارند.",
        },
        "FoesAttack": {
            "name": "ضربه تیز",
            "desc": "دشمنان <font color=\"::color::\">+::value::</font>  <img src=\"/i/IAttackPower\"/> قدرت حمله دارند.",
        },
        "FoesAttackSpeed": {
            "name": "جنون خشمگین",
            "desc": "دشمنان <font color=\"::color::\">+::percent_value::</font> <img src=\"/i/IAttackSpeed\"/> سرعت حمله دارند.",
        },
        "FoesMoveSpeed": {
            "name": "یورش حریصانه",
            "desc": "دشمنان <font color=\"::color::\">+::percent_value::</font> سرعت حرکت دارند.",
        },
        "FoesAOE": {
            "name": "انفجار بی‌رحم",
            "desc": "دشمنان <font color=\"::color::\">::percent_value::</font> شانس ضربه زدن به چندین هدف دارند.",
        },
        "FoesDodge": {
            "name": "واکنش‌های سریع",
            "desc": "دشمنان <font color=\"::color::\">+::percent_value::</font> <img src=\"/i/IDodge\"/> شانس جاخالی دادن از حملات دارند.",
        },
    },
    "objective": {
        "Bifrost": {
            "texts.name": "بایفراست را بیابید",
            "texts.progress.line0.step": "[HiddenBifrost] را بیابید",
            "texts.progress.line1.step": "[HiddenBifrost] را بگشایید",
            "texts.progress.line2.step": "قلمرو را ترک کنید",
        },
        "Gullveig": {
            "texts.name": "به حملات وانهایم پایان دهید",
            "texts.progress.line0.step": "منشأ حملات را بیابید",
            "texts.progress.line1.step": "با گول‌ویگ روبه‌رو شوید",
            "texts.progress.line2.step": "زنده بمانید تا دوباره بتوانید با گول‌ویگ روبه‌رو شوید",
        },
        "Wyvern": {
            "texts.name": "وایورن را شکست دهید",
            "texts.progress.line0.step": "وایورن را شکست دهید",
        },
        "NidavellirBeacon": {
            "texts.name": "مشعل نیداولیر",
            "texts.progress.line0.step": "[NidavellirBeacon] را تصرف کنید",
        },
        "PillarOfGod": {
            "texts.name": "ستون خدایان",
            "texts.progress.line0.step": "[PillarOfGod] را تصرف کنید",
            "texts.progress.line1.step": "قلمروهای انباشته",
        },
        "GiantBefriend": {
            "texts.progress.line0.step": "با [GiantFaction]s دوست شوید",
        },
        "DwarfBefriend": {
            "texts.progress.line0.step": "با [DwarfFaction]s دوست شوید",
        },
        "KoboldBefriend": {
            "texts.progress.line0.step": "با [KoboldFaction]s دوست شوید",
        },
        "MyrkalfarBefriend": {
            "texts.progress.line0.step": "با [MyrkalfarFaction]s دوست شوید",
        },
        "MuspelheimPortal": {
            "texts.progress.line0.step": "نگهبانان دروازه را بکشید.",
        },
        "NiflheimPortal": {
            "texts.progress.line0.step": "نگهبانان دروازه را بکشید.",
        },
        "IdavollPortal": {
            "texts.progress.line0.step": "نگهبانان دروازه را بکشید.",
        },
        "NidavellirPortal": {
            "texts.progress.line0.step": "نگهبانان دروازه را بکشید.",
        },
        "VanaheimPortal": {
            "texts.progress.line0.step": "نگهبانان دروازه را بکشید.",
        },
        "DummyObjective": {
            "texts.name": "آزمایشی",
            "texts.progress.line0.step": "آزمایشی بدون شمارش",
            "texts.progress.line1.step": "آزمایشی با شمارش",
        },
        "LoreVictory": {
            "texts.progress.line0.step": "[VikingLoreWonder] را تصرف کنید",
            "texts.progress.line1.step": "[Lore] یا [Faith] به [VikingLoreWonder] بفرستید",
        },
    },
    "slider": {
        "Bifrost": {
            "slides.line0.title": "برای گسترش و کاوش سرزمین با هم همکاری کنید",
            "slides.line0.desc": "قبیله شما بدون دانش منحصربه‌فرد و تنها با چند ساختمان آغاز می‌کند. اما می‌توانید آن ساختمان‌ها را در قلمرو متحدانتان بسازید، از ساختمان‌های آن‌ها استفاده کنید و بخشی از منابعی را که تولید می‌کنید به اشتراک بگذارید. قبیله شما همچنین یک پاداش منحصربه‌فرد به متحدانتان می‌دهد.",
            "slides.line1.title": "دفاع خود را بسازید و از زمستان جان سالم به در ببرید",
            "slides.line1.desc": "در زمستان، موجوداتی از قلمروهای گوناگون مناطقی از قلمرو شما را هدف قرار داده و به شما حمله می‌کنند. با ساخت سنگرها و برج‌های دفاعی آماده شوید. برج‌ها سریع‌تر ساخته می‌شوند، مقاوم‌ترند و بدون نیاز به [Stone] یا [TownHall] ارتقایافته قابل ارتقا هستند؛ اما هزینه نگهداری آن‌ها بیشتر است.",
            "slides.line2.title": "قبیله خود را رشد دهید و تخصصی کنید",
            "slides.line2.desc": "هر زمستانی که پیش از سال ۸۰۴ از آن جان سالم به در ببرید، و هر هدفی که بیابید و تکمیل کنید، پاداش‌ها، دانش‌ها و ساختمان‌های جدیدی را باز خواهد کرد.",
            "slides.line3.title": "بایفراست را بیابید و بگریزید",
            "slides.line3.desc": "پیش از آنکه حملات برای بقا بیش از حد نیرومند شوند، با یافتن و گشودن بایفراست از قلمرو بگریزید. دیده‌بان‌ها را می‌توان بدون تصرف منطقه به بایفراست گمارد، اما باید نگهبانان آن را بکشید. سپس به قلمرو بعدی بروید تا به مقصد خود برسید...",
            "slides.line4.title": "با نبرد نهایی روبه‌رو شوید!",
            "slides.line4.desc": "هنگامی که به قلمرو نهایی رسیدید، منشأ حملات را بیابید و آن‌ها را متوقف کنید تا سفر خود را به پایان برسانید.",
            "slides.line5.title": "پاداش‌های منحصربه‌فرد را دریافت کنید",
            "slides.line5.desc": "یک دور بایفراست را با هر قبیله در حالت کلاسیک یا چالشی به پایان برسانید تا یک پوسته روستایی اختصاصی جدید برای آن قبیله باز شود.\nبرای به پایان رساندن بایفراست در هر درجه سختی، یک تزیین جدید باز کنید.",
        },
    },
    "biome": {
        "Christmas": {
            "texts.themeDesc": "سرزمین نورثگارد اکنون زیر برف جاودانه پوشیده شده است. در این زمستان بی‌پایان زنده بمانید و با دشمنان خود بجنگید، در حالی که اقیانوس زیر بادهای قطبی به‌آرامی یخ می‌بندد و غیرقابل دریانوردی می‌شود.",
        },
        "Ragnarok": {
            "texts.themeDesc": "آتشفشانی غول‌پیکر در مرکز نورثگارد سر برآورده است. در برابر دوران آخرالزمانی راگناروک ایستادگی کنید و هم‌زمان با تحمل فوران‌های بی‌امان با دشمنانتان بجنگید.",
        },
        "Halloween": {
            "texts.themeDesc": "همه‌چیز اکنون ترسناک‌تر شده است. مترسک شما دیگر برای دور نگه داشتن عنکبوت‌های موذی کافی نیست!",
        },
        "France": {
            "texts.themeDesc": "در این سرزمین جنوبی همه‌چیز متفاوت به نظر می‌رسد و هیچ‌یک از بناهای کهن نوردیک را اینجا نخواهید یافت.",
        },
        "Valhalla": {
            "texts.themeDesc": "آرامگاه قهرمانان؛ همان‌جا که افسانه‌ها از آن سخن می‌گویند. پس از تمام آن سال‌ها نبرد و گذر از زمستان‌های سخت، حملات بی‌پایان و خطرهای مهلک نورثگارد، سرانجام اینجا هستید. لحظه‌ای درنگ کنید و به این سفر بنگرید؛ خاطراتی که ساختید، زخم‌هایی که هرگز التیام نمی‌یابند، دوستانی که در طول راه یافتید و از دست دادید... همه‌چیز به همین لحظه ختم می‌شود.\n\nشما بر آستان دروازه‌اید. و نگهبانان هیچ قصدی ندارند که اجازه ورودتان را بدهند. که گمان نمی‌کردید همه‌چیز بدون یک نبرد آخر به پایان برسد، مگر نه؟",
        },
    },
}
