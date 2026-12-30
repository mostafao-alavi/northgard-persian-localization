<div align="center">

# فارسی‌ساز کامل و متن‌باز بازی Northgard: Definitive Edition 🇮🇷
### 100% Complete Open-Source Persian (Farsi) Localization & 1-Click Installer for Northgard

[![Release](https://img.shields.io/github/v/release/mostafao-alavi/northgard-persian-localization?style=for-the-badge&color=2ea44f&label=Download)](https://github.com/mostafao-alavi/northgard-persian-localization/releases/latest)
[![Northgard Version](https://img.shields.io/badge/Northgard-Definitive%20Edition%20v4.0+-blue?style=for-the-badge)](https://github.com/mostafao-alavi/northgard-persian-localization/releases/latest)
[![Strings](https://img.shields.io/badge/Translated-11%2C067%20Strings%20(100%25)-orange?style=for-the-badge)](#-پوشش-۱۰۰-ترجمه-۱۱٬۰۶۷-رشته-فارسی)
[![Font](https://img.shields.io/badge/Font-Vazirmatn%20(Bitmap%20%2B%20SDF)-purple?style=for-the-badge)](#-ویژگی‌های-فنی-و-سورس-باز)
[![Zero Dependencies](https://img.shields.io/badge/Installer-1--Click%20Windows%20BAT-informational?style=for-the-badge)](#-نحوه-نصب-در-۳۰-ثانیه)
[![License: MIT](https://img.shields.io/badge/License-MIT%20Open%20Source-yellow?style=for-the-badge)](LICENSE)

**فارسی‌ساز ۱۰۰٪ کامل، رایگان و کاملاً متن‌باز بازی استراتژیک Northgard با فونت اختصاصی وزیرمتن (Vazirmatn)، راست‌چین کامل، پوشش هر دو فصل بخش داستانی و ۲۸۹ دستاورد، و نصب تک‌کلیک بدون نیاز به هیچ پیش‌نیازی!**

[⬇️ دانلود مستقیم `Language Persian.zip`](https://github.com/mostafao-alavi/northgard-persian-localization/releases/latest) • [📸 تصاویر داخل بازی](#-تصاویر-داخل-بازی) • [⚙️ راهنمای نصب](#-نحوه-نصب-در-۳۰-ثانیه) • [🧩 سورس کامل (`src/`)](src/) • [🇬🇧 English Guide](#-english-overview)

</div>

---

<div dir="rtl">

## ✨ ویژگی‌های کلیدی (نسخه نهایی v1.2.0)

- **پوشش ۱۰۰٪ کل بازی (۱۱٬۰۶۷ رشته فارسی):** از منوها، تمام ۲۲ قبیله، درخت دانش، مسیرهای نظامی، ۵۵۲ توانایی، ساختمان‌ها، نیروها، نوتیفیکیشن‌ها و حالت‌های فتح سرزمین و بایفراست گرفته تا **هر دو فصل بخش داستانی (۱٬۷۳۲ فیلد)**، **هر ۲۸۹ دستاورد (۵۷۸ فیلد)**، **دسته بازی** و **ویرایشگر نقشه**!
- **کاملاً متن‌باز (MIT License):** تمامی ۲۹ ماژول دیکشنری ترجمه (`src/tr_*.py`)، موتور اتصال حروف و راست‌به‌چپ (`src/persian_engine.py`)، سازنده فونت وزیرمتن (`src/build_fonts.py`) و پچر پاورشل/سی‌شارپ (`Language Persian/data/patch_pak.ps1`) به‌صورت کامل و شفاف در مخزن منتشر شده‌اند.
- **نصب تک‌کلیک و بدون پیش‌نیاز:** فقط فایل `Language Persian.zip` را استخراج کرده و روی `Install_Persian.bat` دوبار کلیک کنید — بدون نیاز به Python یا هیچ ابزار جانبی.
- **پایه ۱۰۰٪ انگلیسی (۰ نشت ترکی) با حفظ کامل زبان انگلیسی:** فارسی‌سازی از صفر روی پایه انگلیسی ساخته شده و روی اسلات `Türkçe` داخل `res.client.pak` اعمال می‌شود تا **هر دو فایل `texts` و `export` به‌طور ۱۰۰٪ در بازی بارگذاری شوند** و در عین حال زبان انگلیسی و سایر ۱۰ زبان رسمی بازی کاملاً دست‌نخورده باقی بمانند.
- **فونت اختصاصی وزیرمتن (Vazirmatn):** هر ۱۶ فونت بیت‌مپ و SDF بازی (۳۲ فایل `.fnt` و `.png`) با گلیف‌های فارسی وزیرمتن بازسازی شده‌اند (۰ گلیف گمشده در کل ۱۱٬۰۶۷ رشته).
- **بکاپ خودکار و بازگشت تک‌کلیک:** هنگام نصب به‌صورت خودکار از `res.client.pak` بکاپ (`res.client.pak.bak`) گرفته می‌شود و هر زمان خواستید با `Uninstall_Restore_Original.bat` بازی به حالت اولیه برمی‌گردد.

---

## 📊 پوشش ۱۰۰٪ ترجمه (۱۱٬۰۶۷ رشته فارسی)

| بخش بازی | وضعیت | جزئیات |
| :--- | :---: | :--- |
| **بخش داستانی — فصل ۱ (حماسه ریگ / Rig's Saga)** | ✅ ۱۰۰٪ | ۸۷۶ فیلد: تمام ۱۱ مرحله، دیالوگ‌ها، زیرنویس‌های سینماتیک و مأموریت‌ها |
| **بخش داستانی — فصل ۲ (صلیب ویدار / Cross of Vidar)** | ✅ ۱۰۰٪ | ۸۵۶ فیلد: تمام ۱۲ مرحله، دیالوگ‌ها، زیرنویس‌ها و پایان‌بندی |
| **همه ۲۲ قبیله (Clans)** | ✅ ۱۰۰٪ | نام، توتم، توضیحات، مزایای آغازین، ۴۴ پاداش شهرت و ۲۹ عتیقه |
| **درخت دانش (Lore) و برکات خدایان** | ✅ ۱۰۰٪ | همه ۱۵۳ دانش و برکت با توضیحات کامل |
| **مسیرهای نظامی (Military Paths)** | ✅ ۱۰۰٪ | رهبری، نگهبان، لژیون‌ها و تمام ۳۵ مهارت و سطوح |
| **توانایی‌ها (Abilities)** | ✅ ۱۰۰٪ | هر ۵۵۲ توانایی نیروها، قهرمانان و قبایل |
| **ساختمان‌ها، ارتقاها، نیروها و منابع** | ✅ ۱۰۰٪ | ۴۰۴ ساختمان و ارتقا، ۲۴۴ نیرو، ۷۳ منبع، ۴۵ شرط پیروزی و ۱۸ اقلیم |
| **جناح‌های بی‌طرف و رویدادها** | ✅ ۱۰۰٪ | میکلاگارد (Miklagard)، یوتنار، کوبولدها، دورف‌ها، میرکالفار و تمام رویدادهای فصلی |
| **فتح سرزمین (Conquest) و بایفراست (Bifröst)** | ✅ ۱۰۰٪ | تمام منوها، نبردها، قوانین، پاداش‌ها، مودیفایرها و اهداف |
| **مأموریت‌ها و گنجینه‌ها (Expeditions & Treasures)** | ✅ ۱۰۰٪ | تمام مأموریت‌ها، پرچم‌ها (Banners) و تزئینات |
| **دستاوردها (Achievements)** | ✅ ۱۰۰٪ | تمام ۲۸۹ دستاورد (۵۷۸ فیلد عنوان و شرط کامل) |
| **منوها، اعلان‌ها، کنترل‌ها، دسته بازی و ویرایشگر نقشه** | ✅ ۱۰۰٪ | تمام منوها، ۴۸۳ اعلان، تنظیمات، کلیدهای میانبر، دسته بازی (۹۶) و ویرایشگر نقشه (۲۶۹) |

---

## 📸 تصاویر داخل بازی

| منوی اصلی و مأموریت‌ها | انتخاب قبیله و جزئیات (نوستریا) |
| :---: | :---: |
| ![منوی اصلی Northgard فارسی](docs/screenshots/01-main-menu.jpg) | ![انتخاب قبیله Northgard فارسی](docs/screenshots/02-clan-selection.jpg) |

| زیرنویس سینماتیک بخش داستانی | صفحه مراحل و بیوگرافی بخش داستانی |
| :---: | :---: |
| ![زیرنویس سینماتیک فارسی](docs/screenshots/04-cinematic-subtitles.jpg) | ![بخش داستانی Northgard فارسی](docs/screenshots/05-story-mode.jpg) |

| درخت دانش و ایمان (Faith / Lore) | درخت دانش داخل بازی |
| :---: | :---: |
| ![درخت دانش نوستریا فارسی](docs/screenshots/03-faith-tree.jpg) | ![درخت دانش داخل بازی فارسی](docs/screenshots/06-lore-tree-ingame.jpg) |

| گیم‌پلی، تالار شهر و اهداف داخل بازی |
| :---: |
| ![گیم‌پلی Northgard فارسی](docs/screenshots/07-gameplay-hud.jpg) |

---

## ⚙️ نحوه نصب در ۳۰ ثانیه

1. از بخش **[Releases](https://github.com/mostafao-alavi/northgard-persian-localization/releases/latest)** فایل **`Language Persian.zip`** (حجم ~۳.۴۶ مگابایت) را دانلود کنید.
2. مطمئن شوید بازی `Northgard` کاملاً **بسته** است.
3. فایل زیپ را استخراج کرده و پوشه `Language Persian` (یا محتویات آن) را داخل **پوشه اصلی بازی** (در کنار `Northgard.exe` و `res.client.pak`) کپی کنید.
4. روی **`Install_Persian.bat`** دوبار کلیک کنید و حدود ۲۰ تا ۳۰ ثانیه صبر کنید تا پیام `[SUCCESS]` ظاهر شود.
5. بازی را اجرا کرده و از مسیر زیر زبان **`Türkçe`** را انتخاب کنید:
   ```text
   Options -> General -> Language -> Türkçe
   ```

> **چرا از اسلات `Türkçe` استفاده شده و نه پوشه `langs/Persian`؟**
> در بررسی بایت‌کد بازی (`hlboot.dat` ← `src/const/Texts.hx`) مشخص شد که در Northgard Definitive Edition یک باگ کپی‌پیست در لودر زبان‌های سفارشی وجود دارد که باعث می‌شود فایل `export.xml` (درخت دانش، قبایل، بخش داستانی و دستاوردها) برای پوشه `langs/` نادیده گرفته شود. استفاده از اسلات `Türkçe` باعث می‌شود **۱۰۰٪ هر دو فایل `texts` و `export`** بدون دستکاری فایل اجرایی بازی و با سازگاری کامل روی همه نسخه‌ها لود شوند (در حالی که زبان انگلیسی و سایر ۱۰ زبان رسمی بازی دست‌نخورده می‌مانند).

### 🔄 حذف فارسی‌ساز و بازگشت به حالت اولیه
کافی است بازی را ببندید و روی **`Uninstall_Restore_Original.bat`** دوبار کلیک کنید تا فایل اصلی از روی `res.client.pak.bak` بازگردانی شود.

---

## 🛠️ ویژگی‌های فنی و سورس باز

- **موتور فارسی‌ساز اختصاصی (`src/persian_engine.py`):** اتصال حروف، BiDi امن با Placeholderهای Strong-RTL، حفظ کامل متغیرهای `::var::` و تگ‌های `[Tag]` و `<font>`، و شکست خط هوشمند متناسب با کادرهای بازی.
- **سازنده فونت وزیرمتن (`src/build_fonts.py`):** افزودن گلیف‌های فارسی (شامل Presentation Forms A/B و «ی» فارسی) به انتهای اطلس‌های `BFNT` اصلی بازی بدون حذف حروف لاتین.
- **پچر امن بدون وابستگی (`Language Persian/data/patch_pak.ps1`):** بازنویسی جریانی آرشیو `Heaps.io PAK v0` با C# داخلی ویندوز، چک‌سام `Adler-32`، پشتیبانی از آفست‌های ۶۴ بیتی (`float64`) و راستی‌آزمایی خودکار تمام ۱۸٬۷۴۱ فایل.
- **راهنمای مشارکت و ساخت از سورس:** برای ویرایش ترجمه‌ها یا بازسازی بسته از سورس، فایل [CONTRIBUTING.md](CONTRIBUTING.md) را ببینید.

---

## ⭐ حمایت و مشارکت

اگر این فارسی‌ساز برایتان مفید بود، با دادن **ستاره (Star ⭐)** به این مخزن کمک کنید گیمرهای ایرانی بیشتری آن را پیدا کنند!
پیشنهادها، اصلاحات ترجمه و Pull Requestهای شما همیشه با آغوش باز پذیرفته می‌شوند.

</div>

---

## 🇬🇧 English Overview

**Northgard Persian (Farsi) Localization** is a **100% complete, fully open-source (MIT)** Persian translation pack and 1-click installer for **Northgard: Definitive Edition (v4.0+)**.

- **11,067 localized strings (100% coverage):** All 22 clans, Lore tree, Military Paths, 552 abilities, buildings & upgrades, units, neutral factions (Miklagard, Jötnar, Kobolds, Dwarves, etc.), Conquest, Bifröst, Expeditions & Treasures, **100% of both Story Mode campaigns (Rig's Saga + Cross of Vidar — 1,732 fields)**, **all 289 Achievements (578 fields)**, Gamepad UI, and Map Editor.
- **100% Open Source (`src/`):** Includes the complete Python localization pipeline (`persian_engine.py`, `build_fonts.py`, `build_v5_patch.py`, `build_package.py`), all 29 modular UTF-8 translation dictionaries (`src/tr_*.py`), and the zero-dependency PowerShell/C# Heaps PAK patcher (`patch_pak.ps1`).
- **Custom Vazirmatn Bitmap & SDF Fonts:** All 16 non-CJK Heaps `BFNT` atlases (32 files) extended with Persian glyphs while preserving all original Latin glyphs (`0` missing glyphs across all 11,067 strings).
- **Technical Note (Why the `Türkçe` slot is used):** Disassembly of `hlboot.dat` (`src/const/Texts.hx`) revealed a bug in Northgard's custom `langs/` loader where `export.xml` is mistakenly passed to `Texts.applyLang` instead of `Data.applyLang`, causing all CastleDB strings (Clans, Lore, Story Mode, Achievements) to be ignored in `langs/`. Patching `extra/lang/texts_tr.xml` and `extra/lang/export_tr.xml` (rebased 100% from English with `0` Turkish leaks) guarantees full 100% localization while keeping English and all other 10 official languages untouched.

### Quick Install
1. Download **`Language Persian.zip`** from the [Latest Release](https://github.com/mostafao-alavi/northgard-persian-localization/releases/latest).
2. Extract it into your Northgard game folder (next to `res.client.pak`).
3. Close the game and run **`Install_Persian.bat`** (automatically creates `res.client.pak.bak`).
4. Launch Northgard and select **Options → General → Language → Türkçe**.
5. To restore original files anytime, run **`Uninstall_Restore_Original.bat`**.
