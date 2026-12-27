# مشارکت در فارسی‌ساز Northgard (Contributing Guide)

از اینکه می‌خواهید در بهبود این پروژه متن‌باز مشارکت کنید سپاسگزاریم! 🎉

## ساختار کدهای پروژه (`src/`)
تمام **۱۱٬۰۶۷ رشته ترجمه‌شده** به‌صورت فایل‌های ماژولار پایتون با فرمت UTF-8 منطقی (بدون تغییر شکل حروف) در پوشه [`src/`](src/) نگهداری می‌شوند:

- `src/persian_engine.py`: موتور اتصال حروف، راست‌به‌چپ (BiDi) و شکست خط امن برای تگ‌های بازی (`::var::`، `[Tag]`، `<font>`)
- `src/build_fonts.py`: سازنده ۳۲ فایل فونت بیت‌مپ و SDF وزیرمتن (`extra/font/*`)
- `src/build_v5_patch.py` و `src/build_package.py`: سازنده نهایی فایل‌های `texts_tr.xml`، `export_tr.xml` و بسته `Language Persian.zip`
- `src/tr_*.py` (۲۹ ماژول): دیکشنری‌های ترجمه تفکیک‌شده بر اساس بخش‌های بازی:
  - قبایل، شهرت و عتیقه‌ها: `tr_clans_and_fame.py`
  - درخت دانش و مسیرهای نظامی: `tr_lore_and_military.py`
  - بخش داستانی فصل ۱ (حماسه ریگ): `tr_ch1_b1.py` تا `tr_ch1_b4.py`
  - بخش داستانی فصل ۲ (صلیب ویدار): `tr_ch2_b1.py` تا `tr_ch2_b4.py`
  - دستاوردها (۲۸۹ اچیومنت): `tr_ach_b1.py` تا `tr_ach_b3.py`
  - فتح سرزمین و بایفراست: `tr_v6_modes_ui.py`، `tr_v6_modes_cdb.py`
  - ساختمان‌ها، نیروها، توانایی‌ها و رویدادها: `tr_v5_entities.py`، `tr_v6_abilities.py`، `tr_v5_world.py`، `tr_v5_notify.py`، `tr_v5_tips.py`، `tr_v5_extras.py`
  - مأموریت‌ها، کنترل‌ها، دسته بازی و ویرایشگر نقشه: `tr_stage1_ui.py`، `tr_stage2_expe.py`، `tr_v7_controls.py`، `tr_pad.py`، `tr_editor_b1.py`، `tr_editor_b2.py`

## نحوه ویرایش و بازسازی از سورس (Build from Source)
1. پیش‌نیازهای پایتون را نصب کنید:
   ```bash
   pip install -r requirements.txt
   ```
2. مسیر پوشه بازی خود را (که شامل `res.client.pak.bak` یا `res.client.pak` است) در متغیر محیطی `NORTHGARD_DIR` تنظیم کنید:
   ```powershell
   $env:NORTHGARD_DIR = "C:\Program Files (x86)\Steam\steamapps\common\Northgard"
   python src/build_package.py
   ```
3. اسکریپت `build_package.py` به‌طور خودکار:
   - صفر بودن نشت ترکی، پوشش ۱۰۰٪ گلیف‌های فونت و سلامت تمام تگ‌ها و متغیرها را چک می‌کند؛
   - پوشه `Language Persian/` و فایل `Language Persian.zip` را بازسازی می‌کند.

## قوانین ترجمه برای Pull Request
- تمام متغیرها (`::var::`)، تگ‌های آیکون (`[Food]`، `[House]s`) و تگ‌های HTML (`<font>`، `<b>`) را دقیقاً بدون تغییر نگه دارید.
- متن فارسی را به‌صورت ساده و استاندارد UTF-8 بنویسید (موتور `persian_engine.py` اتصال حروف و راست‌به‌چپ را خودکار انجام می‌دهد).
- از کاراکتر خام `<` یا `>` خارج از تگ‌های HTML استفاده نکنید.
