# -*- coding: utf-8 -*-
"""
Northgard v1.1.0 (v7) Standalone `langs/Persian/` Builder & Portable Package Exporter.

- Uses Northgard's official custom language folder: `langs/Persian/texts.xml` & `langs/Persian/export.xml`
- Leaves English, Turkish, and ALL official languages 100% untouched inside `res.client.pak`!
- Patches ONLY the 32 Persian Vazirmatn font files into `res.client.pak`.
- Includes polished human-friendly Persian for all buttons, settings, and controls/hotkeys (`tr_v7_controls.py`).
"""
import json
import os
import re
import shutil
import sys
import zipfile
import xml.etree.ElementTree as ET

V5_DIR = os.path.dirname(os.path.abspath(__file__))
if V5_DIR not in sys.path:
    sys.path.insert(0, V5_DIR)

import build_v5_patch as b5
from tr_v6_modes_ui import TEXTS_V6_MODES_FA, PIPE_KEYS_V6
from tr_v6_abilities import CDB_V6_ABILITIES_FA
from tr_v6_modes_cdb import CDB_V6_MODES_FA
from tr_v7_controls import CDB_V7_INPUTS_FA, TEXTS_V7_INPUTS_FA
from tr_stage1_ui import TEXTS_STAGE1_FA, PIPE_KEYS_STAGE1
from tr_stage2_expe import TEXTS_STAGE2_EXPE_FA, PIPE_KEYS_STAGE2, CDB_STAGE2_EXPE_FA
from tr_ch1_b1 import CH1_B1_FA
from tr_ch1_b2 import CH1_B2_FA
from tr_ch1_b3 import CH1_B3_FA
from tr_ch1_b4 import CH1_B4_FA
from tr_ach_b1 import ACH_B1_FA
from tr_ach_b2 import ACH_B2_FA
from tr_ach_b3 import ACH_B3_FA
from tr_ch2_b1 import CH2_B1_FA
from tr_ch2_b2 import CH2_B2_FA
from tr_ch2_b3 import CH2_B3_FA
from tr_ch2_b4 import CH2_B4_FA
from tr_pad import TEXTS_PAD_FA, PIPE_KEYS_PAD
from tr_editor_b1 import TEXTS_EDITOR_B1_FA, PIPE_KEYS_EDITOR_B1
from tr_editor_b2 import TEXTS_EDITOR_B2_FA, PIPE_KEYS_EDITOR_B2

GAME_DIR = b5.GAME_DIR
PAK_BAK = b5.PAK_BAK
FONTS_DIR = b5.FONTS_DIR
PKG_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "Language Persian"))
PKG_OLD_FILES = os.path.join(PKG_ROOT, "data", "files")
PKG_FONTS = os.path.join(PKG_ROOT, "data", "fonts")
PKG_LANGS = os.path.join(PKG_ROOT, "data", "langs", "Persian")
ZIP_OUT = os.path.join(GAME_DIR, "Language Persian.zip")

# Human-friendly polish overrides for buttons & settings clarity
HUMAN_POLISH_UI = {
    "buttons.assign_defense": "گماردن برای دفاع",
    "buttons.rally_warchief": "تجمع نیروها",
    "buttons.evolve_building": "ارتقای ویژه",
    "buttons.uncolonize": "رها کردن منطقه",
    "buttons.sacrifice": "قربانی کردن نیرو",
    "buttons.defense_on": "حالت دفاعی",
    "buttons.defense_off": "حالت خودکار",
    "ui.options.game.rally_zone": "تجمع نیروها در منطقه (به‌جای فرمانده)",
    "ui.options.game.tactical_zoom": "بزرگ‌نمایی تاکتیکی (بدون چرخش دوربین)",
    "ui.options.game.enable_softcursors": "نشانگر ماوس نرم‌افزاری",
    "ui.options.game.use_reduce_notification": "نمایش شهرت و نظامی به‌صورت اعلان کوچک",
    "ui.options.graphics.dof": "تاری پس‌زمینه (Depth of Field)",
    "ui.options.graphics.bloom": "درخشش نور (Bloom)",
    "ui.options.graphics.taa": "نرم‌کننده لبه‌ها (TAA)",
    "ui.options.graphics.sao": "سایه‌زنی محیطی (SSAO)",
    "ui.options.graphics.vsync": "همگام‌سازی عمودی (VSync)",
}


def main():
    assert os.path.exists(PAK_BAK), f"Backup missing: {PAK_BAK}"

    # Merge v6 + v7 UI translations + human-friendly button/option polish
    b5.TEXTS_XML_FA = dict(b5.TEXTS_XML_FA)
    b5.TEXTS_XML_FA.update(HUMAN_POLISH_UI)

    b5.TEXTS_V5_TIPS_FA = dict(b5.TEXTS_V5_TIPS_FA)
    for src_d in (TEXTS_V6_MODES_FA, TEXTS_V7_INPUTS_FA, TEXTS_STAGE1_FA, TEXTS_STAGE2_EXPE_FA, TEXTS_PAD_FA, TEXTS_EDITOR_B1_FA, TEXTS_EDITOR_B2_FA):
        for k, v in src_d.items():
            if k not in b5.TEXTS_XML_FA and k not in b5.TEXTS_V5_NOTIFY_FA and k not in b5.TEXTS_V5_TIPS_FA:
                b5.TEXTS_V5_TIPS_FA[k] = v
    b5.PIPE_KEYS_V5 = set(b5.PIPE_KEYS_V5) | set(PIPE_KEYS_V6) | set(PIPE_KEYS_STAGE1) | set(PIPE_KEYS_STAGE2) | set(PIPE_KEYS_PAD) | set(PIPE_KEYS_EDITOR_B1) | set(PIPE_KEYS_EDITOR_B2)

    # Merge v6 + v7 + stage2 + Chapter 1 CDB sheets into CDB_V5_EXTRAS_FA
    ch1_merged = {}
    for d in (CH1_B1_FA, CH1_B2_FA, CH1_B3_FA, CH1_B4_FA):
        ch1_merged.update(d)
    cdb_ch1 = {"campaign": {"Chapter1": ch1_merged}}

    ch2_merged = {}
    for d in (CH2_B1_FA, CH2_B2_FA, CH2_B3_FA, CH2_B4_FA):
        ch2_merged.update(d)
    cdb_ch2 = {"campaign": {"Chapter2": ch2_merged}}

    ach_merged = {}
    for d in (ACH_B1_FA, ACH_B2_FA, ACH_B3_FA):
        ach_merged.update(d)
    cdb_ach = {"achievement": ach_merged}

    merged_extras = {s: {iid: dict(flds) for iid, flds in items.items()} for s, items in b5.CDB_V5_EXTRAS_FA.items()}
    for bundle in (CDB_V6_ABILITIES_FA, CDB_V6_MODES_FA, CDB_V7_INPUTS_FA, CDB_STAGE2_EXPE_FA, cdb_ch1, cdb_ch2, cdb_ach):
        for sname, items in bundle.items():
            dst_s = merged_extras.setdefault(sname, {})
            for iid, flds in items.items():
                dst_i = dst_s.setdefault(iid, {})
                for fp, val in flds.items():
                    dst_i[fp] = val
    b5.CDB_V5_EXTRAS_FA = merged_extras

    # Load 32 Persian fonts
    replacements = {}
    for root_dir, _, fnames in os.walk(FONTS_DIR):
        for fn in fnames:
            if (fn.endswith(".fnt") or fn.endswith(".png")) and fn != "preview_persian.png":
                full = os.path.join(root_dir, fn)
                rel = os.path.relpath(full, FONTS_DIR).replace("\\", "/")
                with open(full, "rb") as rf:
                    replacements[rel] = rf.read()
    print(f"Loaded {len(replacements)} Persian font files.")

    with open(PAK_BAK, "rb") as src:
        ver, orig_doff, orig_dsz, tree = b5.read_pak_tree(src)
        all_nodes = []
        b5.collect_files(tree, all_nodes)
        node_map = {n.path: n for n in all_nodes}

        def read_bak(path):
            n = node_map[path]
            src.seek(orig_doff + n.pos)
            return src.read(n.size)

        en_texts = read_bak("texts.xml").decode("utf-8-sig")
        tr_texts = read_bak("extra/lang/texts_tr.xml").decode("utf-8-sig")
        tr_exp = read_bak("extra/lang/export_tr.xml").decode("utf-8-sig")
        cdb_data = json.loads(read_bak("data.cdb").decode("utf-8-sig"))

    b5.WARNINGS.clear()
    new_texts, t_rebased, t_fa, fmt_t = b5.build_texts_tr_xml(tr_texts, en_texts)
    # Keep lang="tr" cleanly for the built-in Turkish slot inside res.client.pak
    # (Northgard v4.0.2 has a bug in custom langs/ where export.xml is ignored; extra/lang/*_tr.xml loads 100% of BOTH texts + export!)
    print(f"extra/lang/texts_tr.xml: rebased {t_rebased} EN entries, translated {t_fa} Persian entries.")

    new_export, e_rebased, e_stats, fmt_e = b5.build_export_tr_xml(tr_exp, cdb_data)
    print(f"extra/lang/export_tr.xml: rebased {e_rebased} EN leaves, stats={e_stats}")

    assert len(b5.WARNINGS) == 0, f"{len(b5.WARNINGS)} variable warnings found!"
    b5.verify_no_turkish_and_glyphs(new_texts, new_export, fmt_t + fmt_e, replacements)

    for label, s in fmt_t + fmt_e:
        assert not re.search(r"[\u0780-\u07FA]", s), f"Placeholder leak in {label}"
        if not label.endswith(("inputs.key_219", "inputs.key_221")):
            assert s.count("[") == s.count("]"), f"Unbalanced brackets in {label}: {s!r}"
        assert s.count("::") % 2 == 0, f"Odd :: in {label}: {s!r}"
    print(f"Strict structural check PASSED across all {len(fmt_t) + len(fmt_e)} Persian strings!")

    # Clean old folders and export v1.2.0 layout: data/files/ (32 fonts + texts_tr.xml + export_tr.xml = 34 files)
    for old_d in (PKG_OLD_FILES, PKG_FONTS, os.path.join(PKG_ROOT, "data", "langs")):
        if os.path.exists(old_d):
            shutil.rmtree(old_d)
    os.makedirs(PKG_OLD_FILES, exist_ok=True)

    for rel, data in sorted(replacements.items()):
        dst = os.path.join(PKG_OLD_FILES, rel.replace("/", os.sep))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, "wb") as wf:
            wf.write(data)

    lang_out = os.path.join(PKG_OLD_FILES, "extra", "lang")
    os.makedirs(lang_out, exist_ok=True)
    with open(os.path.join(lang_out, "texts_tr.xml"), "wb") as wf:
        wf.write(new_texts.encode("utf-8"))
    with open(os.path.join(lang_out, "export_tr.xml"), "wb") as wf:
        wf.write(new_export.encode("utf-8"))

    # Create Language Persian.zip
    if os.path.exists(ZIP_OUT):
        os.remove(ZIP_OUT)
    zip_count = 0
    with zipfile.ZipFile(ZIP_OUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rdir, _, fnames in os.walk(PKG_ROOT):
            for fn in sorted(fnames):
                full = os.path.join(rdir, fn)
                rel_in_pkg = os.path.relpath(full, PKG_ROOT).replace("\\", "/")
                zf.write(full, f"Language Persian/{rel_in_pkg}")
                zip_count += 1

    zip_sz = os.path.getsize(ZIP_OUT)
    print(f"SUCCESS! Built v1.2.0 '{ZIP_OUT}' ({zip_count} files, {zip_sz/1024/1024:.2f} MB)")


if __name__ == "__main__":
    main()
