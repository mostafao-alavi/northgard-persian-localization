# -*- coding: utf-8 -*-
"""
Persian translations for Northgard Stage 1 UI & remaining texts:
Covers (root) name lists, issue_report, remaining ui, specialCampaign,
tip, tip_action, temp.owl, campaign, and inputs.
"""

PIPE_KEYS_STAGE1 = {
    "ia_names",
    "men_names",
    "women_names",
    "carolingian_ia_names",
    "carolingian_men_names",
    "carolingian_women_names",
}

TEXTS_STAGE1_FA = {
    # (root) — Character & AI names (pipe-separated)
    "ia_names": (
        "آروید|آسگر|آودون|بالدر|بارد|بیورن|برانت|کانوت|کولبی|کوری|"
        "اینار|ایریک|ارلینگ|فیسکه|فلوکی|فری|گارث|گونار|هالشتاین|هاکسه|"
        "هولگر|ایوار|جریک|کلد|کنود|لامونت|لیف|اولاف|اولسن|اشتاین|"
        "اسون|تورسن|توروالدز|هیندائورف|برینهیلد|فریدیس|گانهیلد|رانویگ|سیو|تورون|"
        "ویگدیس|هارالد|ماگنوس|اولف"
    ),
    "men_names": (
        "دیارف|گیلس|توروید|رف|هریدار|رودمار|یارن|یارنسگید|بالی|آرون|"
        "آسگائوت|آگرام|والاندر|سباشدیان|اورین|بریهوک|برودی|گاردی|اینگیمار|بویی|"
        "تورلاک|آرن|براگی|فرودی|فلوکی|اوردر|تورسون|اسلوتی|گنوپی|سوئیت|"
        "واری|اوتار|یارونگ|یاروند|کالف|تروست|اینگی|ارپ|ساکسی|والگارد|"
        "هریتار|هالموند|آلفگیر|سولوی|سیگوهات|گودوائر|واندیل|اسنایبیورن|تورد|آسلاک|"
        "آرنی|کتیل|اینگمار|انگیل|یومار|آنوند|تیدریک|گیتریک|هاف|برتاکولر|"
        "بینیر|اشتاینهوف|بیارکو|کوری|گوتورک|اسکگ|اسکوپتی|سیگفوس|برسی|هام|"
        "آودون|هریلفا|آرنویلد|آرنید|گودرود|اسنوری|آینریف|راگنار|ولیف|ایریک|"
        "اونگول|هیورد|سیگهارد|آودبیورن|گاملی|تیودسوف|سیگهلم|گیرموند|گریمولف|سیگفاست|"
        "یورث|اسکولی|رودمار|لوپت|براگی|گائتیر|گونلیف|اوروک|اوروکیا|کائتیلفاست|"
        "سیگفرست|هوسکولد|مورسی|توربرگ|اودینکار|استیر|اولائه|گریمولف|گریم|گائوت|"
        "گریملوف|تورگائوف|اسکوپتی|اویبیورن|بورک|اینگوار|اسکولد|کوتکل|اسکتیل|کنوتر|"
        "اشتاینکتیل|فرودی|بارد|اورن|کاره|اسوالد|ایوار|آلوی|لودین|گری|"
        "بیارنی|کولدولف|آوتی|کوپتمان|اسکوف|تورفست|هاگی|هائنگ|گوتیره|وکل|"
        "اورست|مورد|اولفیک|گیلس|آلتی|اشتاینتور|فیرت‌گایست|ویگبیورگ|تورستن|فوگر|"
        "کروت|نیخو|هماک|ساکام"
    ),
    "women_names": (
        "آسا|اورمهیلد|یودیس|گیرید|گایلائوگ|یولفرید|فلوکسر|رانویگ|لیوفو|توروه|"
        "تورگارد|یارنگرد|هانگرد|گینلائوگ|فریدیس|آرنکالتا|گودنی|آسنی|سالبیورگ|گودفرید|"
        "توفا|فریدا|هالبرتا|ایری|آسا|تورا|بوتهیلد|ملکورکا|آسترید|سیو|"
        "لیو|بورگیلد|دوتا|اسکولک|هالبرا|گونوار|مید|هیلده|فریگرد|گرید|"
        "اودیندیس|اودبیورد|راگنید|استرید|هرفنا|مالکورکا|سائون|آشیلد|گرلود|تورید|"
        "گودنی|اسوالا|سالا|راگنهیلد|تراس|تراسلا|اینگا|ویگدیس|کادلین|لودا|"
        "لوتا|لوسا|لورا|گیرنی|ایسگرد|اینگا|تونا|اینگون|برینهیلد|سوانهیلد|"
        "ویگدیس|هرکیا|گیرد|گیرید|گیرنی|شاتون|گرو|اولوف|اینگگارد|هروار|"
        "هرور|فریفگرد|فریدگارد|فریدال|فریدوه|توفا|فریده|فریدبورگ|اوسک|اوسکمائر|"
        "اوسکی|اوسکا|اوسکو|مالتیلدا|ماتیلد|هرکیا|دریفا|آسفریدا|اینگرید|اینگرید|"
        "آسفنی|اشتاینون|اشتاینون|اینگلتوره|ابی|ابی|ابنیس|ابیست|هولمفرید|ایری|"
        "یوفرید|نودبیورگ|نیبدیورگ|گودنی|گوبنی"
    ),
    "carolingian_ia_names": (
        "آدلاید|آلینور|روترود|برت|ژیزل|فاستراد|ارمنترد|جودیت|گالسوینت|اتون|"
        "پپن|لوئی|شارل|روبر|اوگ|آلن|ریشار|هربر|آرنول"
    ),
    "carolingian_men_names": (
        "آلاریک|آمبرواز|سیژبر|گونتران|شیلدریک|تئودبر|سولپیس|اوزب|اودوآکر|آویت|"
        "ایریکس|فلورنتن|آدالبرون|هیلپریک|بودمر|برتریش|شاریبر|گایلن|گوندبالد|گریموالد|"
        "داگون|کلودیون"
    ),
    "carolingian_women_names": (
        "کلوتیلد|برونهو|فردگوند|آلبوئن|چیویداله|بنونت|اسپولت|آرتو|روکولن|آلپاید|"
        "آمالیا|آرنگوند|بازین|کلوتیلد|گویسوینت|لئوکادی|ونراند|پلکترود|موژیان|تترادی|"
        "برتیلا|اود"
    ),
    "shiro_games": "شیرو گیمز",

    # issue_report
    "issue_report.title": "گزارش مشکل",
    "issue_report.button": "گزارش یک مشکل",
    "issue_report.explanation": "مشکل خود را به انگلیسی یا فرانسوی با بیشترین جزئیات ممکن شرح دهید <i>(پیش از بروز مشکل چه کار می‌کردید؟ آیا اتفاق خاصی باعث آن شد؟ و غیره...)</i>",
    "issue_report.max_warning": "<font color=\"#T\" opacity=\"0.5\"><i>::chars:: کاراکتر باقی‌مانده، ::lines:: خط باقی‌مانده</i></font>",
    "issue_report.send": "ارسال",
    "issue_report.send_failure": "<i>هنگام ارسال گزارش شما خطایی رخ داد</i>",
    "issue_report.send_success": "<i>گزارش شما با موفقیت ارسال شد!</i>",
    "issue_report.exception.title": "متأسفیم",
    "issue_report.exception.explanation": "مشکلی رخ داده و ممکن است بازی اکنون ناپایدار باشد. برای کمک به ما در رفع این مشکل در آینده، می‌توانید به انگلیسی یا فرانسوی توضیح دهید پیش از بروز مشکل چه کار می‌کردید. از درک شما سپاسگزاریم.",
    "issue_report.exception.keep_playing": "ادامه",
    "issue_report.exception.keep_playing_warning": "اگر به بازی ادامه دهید، ممکن است مشکلات بیشتری رخ دهد",
    "issue_report.exception.exit": "خروج از بازی",

    # ui.options.controls.hotkeys & competitive_events
    "ui.options.controls.hotkeys.i.key1": "Space",
    "ui.options.controls.hotkeys.m.key1": "Tab",
    "ui.options.controls.hotkeys.n.key1": "Alt",
    "ui.options.controls.hotkeys.o.key1": "Backspace",
    "ui.options.controls.hotkeys.p.key1": "Ctrl",
    "ui.options.controls.hotkeys.p.held": "true",
    "ui.options.controls.hotkeys.u.key1": "Enter",
    "ui.options.controls.hotkeys.z.key1": "Ctrl",
    "ui.options.controls.hotkeys.z.held": "true",
    "ui.options.controls.hotkeys.z1.key1": "Shift",
    "ui.options.controls.hotkeys.z1.held": "true",
    "ui.competitive_events.valhalla_feast.win": "پیشکش شما خدایان را خشنود ساخت. لطف و برکت آنان بر قبیله شما می‌تابد.\n                ::bonus::",

    # specialCampaign
    "specialCampaign.ui.play_intro": "پخش میان‌پرده و مقدمه",
    "specialCampaign.foothold_goat": "هالوارد و قبیله هیدرون به پایان کار خود رسیدند.",
    "specialCampaign.skirmish_renfort": "گروه جستجوی مزدوران تا ::value:: ماه دیگر می‌رسد.",
    "specialCampaign.giants_giantAttack": "[GiantFaction]s به شما حمله می‌کنند.",
    "specialCampaign.fire_giant_attack": "[GiantFire]s به شما حمله می‌کنند.",
    "specialCampaign.undead_giant_attack": "[UndeadGiantDragon]s به شما حمله می‌کنند.",
    "specialCampaign.bifrost_bifrostEvent": "هودرانگ به‌زودی در گیالارهورن خواهد دمید. آماده باشید!",
    "specialCampaign.carloman_attack": "کارلومان حمله‌ای علیه شما آغاز کرده است.",
    "specialCampaign.lothaire_attack": "لوتار حمله‌ای علیه شما آغاز کرده است.",
    "specialCampaign.egil_attack": "اگیل حمله‌ای علیه شما آغاز کرده است.",
    "specialCampaign.surtr_attack": "سورتور حمله‌ای علیه شما آغاز کرده است.",
    "specialCampaign.mystery_attack": "گرگ‌ها دارند می‌آیند.",
    "specialCampaign.footholdSwampDesc": "این منطقه به دلیل بخارهای سمی، آب آلوده و حشرات ناقل بیماری غیرقابل سکونت است.",
    "specialCampaign.footholdSwampName": "باتلاق سمی",
    "specialCampaign.giantSwordName": "یادگار باستانی یوتون",
    "specialCampaign.giantHeroNameA": "یافنادر",
    "specialCampaign.giantHeroDescA": "قهرمان نیرومند کارگران یوتون‌هایم، که برای کمک به شما در سرنگونی اربابانی که این سرزمین را به ارث برده‌اند آمده است.",
    "specialCampaign.giantHeroFlavorA": "ابزار تولید پشم را تصاحب کنید!",
    "specialCampaign.giantHeroDescB": "داور هولناک یوتون‌هایم، مجری ارشد اقتدار موروثی اربابان و مدافع مالکیت خصوصی.",
    "specialCampaign.giantHeroFlavorB": "قانون منم!",
    "specialCampaign.giantBuildingAName": "لانه فیولسوین",
    "specialCampaign.giantBuildingBName": "لانه اسکریمیر",
    "specialCampaign.chooseGiantClan": "یک جناح را انتخاب کنید یا در درهم‌کوبیدن جناح دیگر کمک کنید.",
    "specialCampaign.chooseGiantSkrymirDesc": "اسکریمیر پادشاه یوتون‌هایم و مالک این سرزمین است. مردم او عمیقاً باور دارند این مالکیت حق برخورداری از محصولات گوسفندان را به آن‌ها می‌دهد.",
    "specialCampaign.chooseGiantFjolsvinDesc": "فیولسوین رهبر کارگران یوتون‌هایم است. این جناح باور دارد تلاش و کار سخت آن‌ها در توزیع کالاها باید بر مالکیت موروثی اولویت داشته باشد.",
    "specialCampaign.chooseGiantConfirm": "پیوستن به جناح",
    "specialCampaign.greatOutpost": "پایگاه تجاری اصلی",
    "specialCampaign.rig_invasion": "ریگ کنترل یک پایگاه تجاری را به دست گرفته است!",
    "specialCampaign.reinforcements": "نیروهای کمکی در راه‌اند!",
    "specialCampaign.wurmSlayerForge": "روستاییان خود را به عنوان [Smith]s بگمارید. امکان ساخت ابزارها و سلاح‌های بهتر را فراهم می‌کند. همچنین می‌توانید شمشیر نیرومند اژدهاکش را با استفاده از [RimeSteel] بسازید.",
    "specialCampaign.wurmSlayerSmith": "تنها یک آهنگر از قبیله خرس می‌تواند شمشیر نامدار اژدهاکش را بسازد.",
    "specialCampaign.forgeWurm_desc": "ساخت اژدهاکش",
    "specialCampaign.forgeWurmTip": "روستاییان خود را به عنوان [Smith]s بگمارید و اژدهاکش را بسازید.",
    "specialCampaign.startForge": "مقدار کافی [RimeSteel] جمع‌آوری کنید تا بتوانید ساخت اژدهاکش را آغاز کنید.",
    "specialCampaign.bannerRecovering": "[::unit::] به‌شدت زخمی شده و پس از بهبودی برای نبرد با هریمگاندر بازخواهد گشت.",
    "specialCampaign.lothaire_gift": "لوتار به‌تازگی هدیه‌ای برای گایانت‌ها فرستاد. روابط شما با جناح‌هایی که با آن‌ها دوستی ندارید تیره شد.",
    "specialCampaign.neustria_attack": "یک پایگاه آزادشده مورد حمله قرار گرفته است!",
    "specialCampaign.fenrir_heal": "نزد من بیایید، زخم‌هایتان را التیام می‌بخشم!",
    "specialCampaign.fenrir_shield": "نزد من بیایید، شما را در برابر این محافظت می‌کنم!",
    "specialCampaign.ability_locked": "برای باز کردن این مهارت باید اهداف را تکمیل کنید.",
    "specialCampaign.ability_used": "این شمشیر هم‌اکنون در حال استفاده است.",
    "specialCampaign.ally_helping": "یک متحد هم‌اکنون در حال کمک به شماست.",

    # tip & tip_action
    "tip.population_reserve_desc": "\n\t\tاین‌ها روستاییان اضافی هستند که در [TownHall] شما منتظرند و به‌محض ایجاد جا برای آن‌ها ظاهر می‌شوند.\n\t\tذخیره جمعیت حداکثر می‌تواند <font color=\"#R\">::max::</font> نفر را در خود جای دهد.\n        ",
    "tip.slaves_desc": "\n\t\tاین تعداد فعلی [Slave]s در قبیله شماست.\n\t\tهرچه تعداد آن‌ها نسبت به جمعیت وایکینگ‌های شما بیشتر باشد، [Blood] شما سریع‌تر مصرف می‌شود.\n        ",
    "tip.hawk_desc": "\n\t\tبه ازای هر موجودی که در [Boneyard] کشته شود، یک [Hawk] برای جمع‌آوری منابع طبیعی منطقه فراخوانده می‌شود.\n\t\t[Falconry]s حداکثر تعداد قابل فراخوانی را افزایش می‌دهند.\n\n\t\tهم‌اکنون می‌توانید حداکثر <font color=\"#R\">::max::</font> عدد فراخوانی کنید\n        ",
    "tip.calendar.overwork_time": "\n\t\t\tواحدهای شما در حال اضافه‌کاری هستند!\n\t\t\tاین وضعیت ::day_number:: روز ادامه خواهد داشت.\n            ",
    "tip.calendar.ignite_time": "\n\t\t\t[FurnaceKeeper] شما به مدت ::day_number:: روز تولید بیشتری دارد.\n            ",
    "tip.calendar.purification_time": "\n\t\t\t[Purification] شعله‌ور شده است!\n\t\t\tاین وضعیت ::day_number:: روز ادامه خواهد داشت.\n            ",
    "tip_action.shared_levy_explanation": "\n\t\tتغییر به فراخوان‌های مشترک:\n\n\t\t::techDesc::\n\n\t\tدر طول فراخوان‌های مشترک باید هزینه [Money] بپردازید. هرچه اثرات فراخوان قوی‌تر باشد، هزینه آن بیشتر خواهد بود (حداکثر: [Money] ::max::).\n        ",
    "tip_action.sacrifice_win_res": "$icon(Villager): <font color=\"#G\">+::common_cost::</font>$icon(Blood)<br/>    $icon(SlavePop) : <font color=\"#G\">+::slave_cost::</font>$icon(Blood)",

    # temp.owl
    "temp.owl.ceremonial_bonfire_alternate_desc": "[OwlNorn]s را به [CeremonialBonfire] بگمارید تا پیشروی آن‌ها را متوقف کرده و [Lore] به دست آورید.",
    "temp.owl.warning_place_tech": "این دانش در این منطقه هیچ اثری نخواهد داشت.",
    "temp.owl.at_least": "حداقل",
    "temp.owl.no_place_branch_when_warring": "[OwlBranch]s را نمی‌توان در مناطق جنگی قرار داد.",
    "temp.owl.grove_alternate_desc": "+::value:: [Lore] تولید می‌کند.",
    "temp.owl.sheep_alternate_desc": "مصرف [Food] کارگران متخصص در منطقه را در طول زمستان به میزان ::percent_value::% کاهش می‌دهد.",
    "temp.owl.meat_alternate_desc": "+::value:: [Happy] فراهم می‌کند.",
    "temp.owl.max_branch_in_zone_reached": "این منطقه هم‌اکنون به حداکثر تعداد مجاز [OwlBranch]s رسیده است.",
    "temp.owl.no_same_tech_twice_in_zone": "این منطقه هم‌اکنون دارای این دانش [OwlBranch] است.",
    "temp.owl.blessing_branch": "برکت قبیله جغد",
    "temp.owl.mutual_interests": "\n\t\t\tهر دو شما بر اساس تعداد دانش‌هایی که هر دو به دست آورده‌اید، [Lore] تولید می‌کنید.\n\n\t\t\tاگر این قبیله در قلمرو شما [OwlBranch]s داشته باشد، از مزایای آن‌ها بهره‌مند خواهید شد.\n            ",
    "temp.owl.branches_impacting_you": "[OwlBranch]s در قلمرو شما.",
    "temp.owl.scout_to_destroy": "یک [::scout::] را به این ساختمان بگمارید تا آن را نابود کند.",
    "temp.owl.blizzard_alt_desc": "امسال هوا سرد است. این زمستان یک [Blizzard] خواهیم داشت، پس باید مقدار زیادی [Food] ذخیره کنیم!",
    "temp.owl.earthquake_alt_desc": "لرزش‌هایی گزارش شده است. یک زمین‌لرزه بزرگ به ساختمان‌های ما آسیب جدی می‌زند، مگر اینکه [Lore] برای تعمیر آن‌ها ذخیره کنیم.",
    "temp.owl.terraforming_ground.attack_power": "+::value::% قدرت حمله",
    "temp.owl.terraforming_ground.build_repair_speed": "+::value::% سرعت ساخت و تعمیر",
    "temp.owl.terraforming_ground.healer_healing": "::value::% درمان سریع‌تر برای شفاگران",
    "temp.owl.become_neutral_with_owl": "برای بهره‌مندی از [OwlBranch]s مربوط به ::owl:: باید روابط مطلوبی با او داشته باشید.",
    "temp.owl.owl_diplo_neutral": "شما از شاخه‌های آن‌ها بهره‌مند می‌شوید.",
    "temp.owl.need_link": "ابتدا باید دانش قبلی را پژوهش کنید",
    "temp.owl.need_one_blessing_link": "برای باز کردن برکت نهایی، حداقل یک برکت باید پژوهش شده باشد",
    "temp.owl.tech_kind_growth": "رشد",
    "temp.owl.tech_kind_wealth": "ثروت",
    "temp.owl.tech_kind_might": "قدرت",
    "temp.owl.owl_self": "<b><font color=\"#R\">قبیله شما</font></b>",
    "temp.owl.owl_other": "<b>قبیله جغد</b>",
    "temp.owl.runic_roots_current": "(فعلی +<font color=\"#G\">::value::</font>)",
    "temp.owl.runic_roots_gain": "+<font color=\"#G\">::value::</font> در صورت قرارگیری اینجا.",
    "temp.owl.parasitic_fruits_addition": "\n\t\t\t<b><font color=\"#R\">قبیله شما</font></b> به دست می‌آورد:\n\n\t\t\t::techDesc::\n            ",
    "temp.owl.branch_inspect.place_only": "::input:: قرار دادن این [OwlBranch]",
    "temp.owl.branch_inspect.see_only": "::input:: مشاهده این [OwlBranch]",
    "temp.owl.branch_inspect.place_and_see": "::placeInput:: قرار دادن یا ::seeInput:: مشاهده این [OwlBranch]",
    "temp.owl.titan_victory": "به آن کمک کنید سرزمین‌های دشمن را از تصرف خارج کند تا به پیروزی برسید.",
    "temp.owl.titan_base_victory": "پس از بیدار شدن نگهبان، به آن کمک کنید سرزمین را پس بگیرد و قلمروهای دشمن را به نام ایگدراسیل از تصرف خارج کند تا به پیروزی برسید.",
    "temp.owl.titan_unit_victory": "به آن کمک کنید ::goal:: سرزمین دشمن را پس بگیرد و پیروزی را برای درخت جهان و قبیله شما رقم بزند.",
    "temp.owl.belongs_to": "متعلق به ::player::",
    "temp.owl.impacts": "بر ::player:: اثر می‌گذارد و اگر <b>روابط مطلوب</b> با ::creator:: داشته باشد می‌تواند از آن سود ببرد.",
    "temp.owl.need_relation": "این قبیله از این دانش بهره‌مند نمی‌شود مگر اینکه با آن‌ها <b>روابط مطلوب</b> داشته باشید.",
    "temp.owl.unknown_player": "ناشناس",
    "temp.owl.wisdom": "خرد جغد",
    "temp.owl.skuld_bonus_attack_current": "<font color=\"#R\">(فعلی <font color=\"#G\">::value::%</font>)</font>",
    "temp.owl.verdandi_boost_current": "<font color=\"#R\">(فعلی <font color=\"#G\">::value::%</font>)</font>",
    "temp.owl.urdr_lore_prod_current": "<font color=\"#R\">(فعلی <font color=\"#G\">::value::</font>)</font>",
    "temp.owl.beware_already_owned": "این قبیله هم‌اکنون این دانش را دارد",
    "temp.owl.iron_wood_neutral_warning": "یک یا چند بازیکن با جناح حاضر در این منطقه دوست هستند. اثر این شاخه غیرفعال است.",

    # campaign
    "campaign.back": "بازگشت به منو",
    "campaign.chapter": "فصل ::x::",
    "campaign.act": "پرده ::x::",
    "campaign.cinematic_play": "پخش",
    "campaign.cinematic_locked": "قفل‌شده",
    "campaign.cinematic_act_ending": "پایان پرده",
    "campaign.cinematic_prologue": "پیش‌درآمد",
    "campaign.cinematic_epilogue": "پس‌گفتار",
    "campaign.main_objectives": "اهداف",
    "campaign.bonus": "پاداش",
    "campaign.bonus_objectives": "اهداف فرعی",
    "campaign.bonus_hidden": "اهداف فرعی پس از تکمیل این فصل برای نخستین بار آشکار خواهند شد.",
    "campaign.select_bannerman": "انتخاب پرچمدار",
    "campaign.change_bannerman": "تغییر پرچمدار",
    "campaign.skip": "رد کردن »",
    "campaign.allied_banner": "متحد",
    "campaign.no_build": "ساختمان در این فصل در دسترس نیست",
    "campaign.all_bonuses_unlocked": "تبریک! اکنون می‌توانید از قهرمانان بخش داستانی به عنوان فرمانده جنگ در حالت‌های تک‌نفره و چندنفره استفاده کنید!",
    "campaign.fame_bear": "تبار موروثی",
    "campaign.select_advisor": "انتخاب مشاور",
    "campaign.change_advisor": "تغییر مشاور",
    "campaign.tip_select_advisor": "باید یک مشاور انتخاب کنید",
    "campaign.advisor": "مشاور",
    "campaign.bonuses": "پاداش‌ها",
    "campaign.objectives": "اهداف",
    "campaign.resolution": "فرجام",
    "campaign.complete_mission_advisor": "مأموریت را با این مشاور تکمیل کنید",
    "campaign.advisor_alive": "(در حالی که [!::advisorId::] همچنان زنده است)",

    # inputs (standard keyboard keycaps kept recognizable)
    "inputs.key_8": "Backspace",
    "inputs.key_9": "Tab",
    "inputs.key_13": "Enter",
    "inputs.key_16": "Shift",
    "inputs.key_17": "Ctrl",
    "inputs.key_18": "Alt",
    "inputs.key_27": "Esc",
    "inputs.key_33": "Page Up",
    "inputs.key_34": "Page Down",
    "inputs.key_35": "End",
    "inputs.key_36": "Home",
    "inputs.key_45": "Insert",
    "inputs.key_46": "Delete",
    "inputs.key_19": "Pause Break",
    "inputs.key_20": "Caps Lock",
    "inputs.key_144": "Num Lock",
    "inputs.key_145": "Scroll Lock",
}
