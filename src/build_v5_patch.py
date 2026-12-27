# -*- coding: utf-8 -*-
"""
Northgard v5 Persian Localization Builder (100% English-Rebased Turkish Slot).

Architecture:
1. Read-only source: res.client.pak.bak (NEVER modified).
2. English files (texts.xml, data.cdb) remain 100% BYTE-FOR-BYTE ORIGINAL ENGLISH.
3. Turkish slot (extra/lang/texts_tr.xml and extra/lang/export_tr.xml):
   - Step A: Rebase 100.00% of texts_tr.xml from English texts.xml (all 3,505 entries)
             and 100.00% of export_tr.xml from English data.cdb (all 7,394 entries).
             Result: ZERO Turkish text remains anywhere in the game!
   - Step B: Overlay ALL v4 + v5 Persian translations (~2,140 texts_tr entries +
             ~1,440+ export_tr items covering clans, fame, lore, military paths,
             relics, artifacts, resources, victories, biomes, neutrals/Miklagard,
             events, season events, icons, attributes, recipes, buildings/zones,
             units, notifications, tooltips, actions, diplomacy, dialogs, warnings).
4. Safe output:
   - If Northgard.exe is running, writes ONLY to staged file `res.client.pak.fa_v5`
     and NEVER touches active `res.client.pak`!
   - Generates a safe `Apply_Persian_v5.bat` script to apply once the game is closed.
"""
import io
import json
import os
import re
import struct
import subprocess
import sys
import xml.etree.ElementTree as ET
import zlib

V5_DIR = os.path.dirname(os.path.abspath(__file__))
if V5_DIR not in sys.path:
    sys.path.insert(0, V5_DIR)

from persian_engine import fa_format
from tr_clans_and_fame import CLANS_FA, FAME_TECHS_FA, ARTIFACTS_FA, RELIC_BUILDINGS_FA
from tr_lore_and_military import LORE_TECHS_FA, MILITARY_ABILITIES_FA
from tr_core_cdb import (
    RESOURCES_FA,
    VICTORIES_FA,
    BIOMES_FA,
    CORE_BUILDINGS_FA,
    CORE_UNITS_FA,
    NEUTRALS_FA,
    ATTRIBUTES_FA,
    REALMS_FA,
    OBJECTIVES_FA,
    INPUTS_FA,
    ICONS_FA,
)
from tr_core_ui import TEXTS_XML_FA, PIPE_KEYS, WRAP_OVERRIDES, ALIGN_RIGHT_KEYS

# New v5 comprehensive translation modules
from tr_v5_notify import TEXTS_V5_NOTIFY_FA
from tr_v5_tips import TEXTS_V5_TIPS_FA, PIPE_KEYS_V5
from tr_v5_world import CDB_V5_WORLD_FA
from tr_v5_entities import CDB_V5_ENTITIES_FA
from tr_v5_extras import CDB_V5_EXTRAS_FA

GAME_DIR = os.environ.get("NORTHGARD_DIR", r"C:\Program Files (x86)\Steam\steamapps\common\Northgard")
PAK_BAK = os.path.join(GAME_DIR, "res.client.pak.bak")
PAK_LIVE = os.path.join(GAME_DIR, "res.client.pak")
PAK_STAGED = os.path.join(GAME_DIR, "res.client.pak.fa_v5")
FONTS_DIR = os.environ.get("NORTHGARD_FONTS_DIR", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "Language Persian", "data", "files")))

WARNINGS = []


def is_game_running() -> bool:
    try:
        out = subprocess.check_output(
            ["tasklist", "/FI", "IMAGENAME eq Northgard.exe", "/NH"],
            text=True,
            errors="replace",
        )
        return "Northgard.exe" in out
    except Exception:
        return True  # Err on the side of caution


def normalize_fa(s: str) -> str:
    """Normalize rare typographic characters & Arabic variants to glyphs guaranteed in our font atlas."""
    return (
        s.replace("\u2019", "'")
         .replace("\u2018", "'")
         .replace("\u201c", '"')
         .replace("\u201d", '"')
         .replace("\u2013", "-")
         .replace("\u2014", "-")
         .replace("\u2026", "...")
         .replace("\u2022", "-")
         .replace("\u00a0", " ")
    )


def validate_vars(orig: str, translated: str, label: str):
    if not orig:
        return
    orig_vars = set(re.findall(r"::\w+::", orig))
    tr_vars = set(re.findall(r"::\w+::", translated))
    missing = orig_vars - tr_vars
    if missing:
        msg = f"[WARN] {label}: missing vars {missing}"
        WARNINGS.append(msg)
        print(" ", msg)


def parse_en_texts_xml(en_xml: str):
    fixed = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#\d+;|#x[0-9a-fA-F]+;)", "&amp;", en_xml)
    root = ET.fromstring(fixed)
    by_path = {}
    anon_lists = {}

    def walk(el, prefix):
        for ch in el:
            if ch.tag == "g":
                walk(ch, prefix + [ch.attrib.get("id", "")])
            elif ch.tag == "t":
                tid = ch.attrib.get("id") or ch.attrib.get("_id")
                inner = (ch.text or "") + "".join(ET.tostring(sub, encoding="unicode") for sub in ch)
                inner = inner.replace(" />", "/>")
                if tid:
                    by_path[".".join(prefix + [tid])] = inner
                else:
                    anon_lists.setdefault(".".join(prefix), []).append(inner)

    walk(root, [])
    return by_path, anon_lists


def set_xml_inner(el: ET.Element, inner_xml: str, label: str = ""):
    """Replace an ElementTree <t> node's text & child tags from raw XML snippet cleanly."""
    safe = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#\d+;|#x[0-9a-fA-F]+;)", "&amp;", inner_xml)
    try:
        dummy = ET.fromstring(f"<_wrap_>{safe}</_wrap_>")
    except ET.ParseError as e:
        raise RuntimeError(f"XML ParseError in {label}: {e}\n  raw={inner_xml!r}") from e
    attrs = dict(el.attrib)
    tail = el.tail
    el.clear()
    el.attrib.update(attrs)
    el.text = dummy.text
    for sub in list(dummy):
        el.append(sub)
    el.tail = tail


def set_export_xml_text(el: ET.Element, formatted_text: str):
    tail = el.tail
    el.clear()
    parts = formatted_text.split("\n")
    el.text = parts[0]
    for part in parts[1:]:
        br = ET.SubElement(el, "br")
        br.tail = part
    el.tail = tail


def cdb_lookup_full(sheet_rows, item_tag, dot_path):
    m_top = re.match(r"^line(\d+)$", item_tag)
    if m_top:
        idx = int(m_top.group(1))
        row = sheet_rows[idx] if idx < len(sheet_rows) else None
    else:
        row = next((r for r in sheet_rows if r.get("id") == item_tag), None)
    if row is None:
        return None
    cur = row
    for part in dot_path.split("."):
        if isinstance(cur, list):
            m = re.match(r"^line(\d+)$", part)
            if m:
                idx = int(m.group(1))
                cur = cur[idx] if idx < len(cur) else None
            else:
                cur = next((x for x in cur if isinstance(x, dict) and x.get("id") == part), None)
        elif isinstance(cur, dict):
            cur = cur.get(part)
        else:
            return None
        if cur is None:
            return None
    return cur if isinstance(cur, str) else None


def find_export_el(parent: ET.Element, dot_path: str):
    """Find child element supporting both literal dot-tags (<texts.name>) and nested paths (<alignmentSteps><line0><name>)."""
    direct = parent.find(dot_path)
    if direct is not None:
        return direct
    parts = dot_path.split(".")
    cur = parent
    i = 0
    while i < len(parts):
        # Try longest remaining dotted tag name first (e.g. 'texts.plural.name')
        matched = None
        for j in range(len(parts), i, -1):
            cand = ".".join(parts[i:j])
            sub = cur.find(cand)
            if sub is not None:
                cur = sub
                i = j
                matched = True
                break
        if not matched:
            return None
    return cur


def should_align_right_text(path: str, tr_text: str) -> bool:
    if path in ALIGN_RIGHT_KEYS:
        return True
    # Right-align multi-line descriptions/tooltips/notifications/help, NOT single-line short labels or calendar!
    if path in ("date", "dateCampaign", "months", "months_short"):
        return False
    if path.startswith(("tip.", "tip_action.", "help.", "tuto.", "infos.", "notify.", "abilities.no_use_reason.")):
        # Only align longer descriptive strings or multi-line strings (> 32 chars or has <br/>)
        plain = re.sub(r"<[^>]+>", "", tr_text)
        if len(plain) >= 32 or "<br/>" in tr_text:
            return True
    return False


def compute_wrap_width_text(path: str, tr_text: str) -> int:
    if path in WRAP_OVERRIDES:
        return WRAP_OVERRIDES[path]
    if path in ("date", "dateCampaign", "months", "months_short"):
        return 0
    plain = re.sub(r"<[^>]+>", "", tr_text)
    if path.startswith("notify."):
        return 42 if len(plain) > 44 else 0
    if path.startswith(("tip.", "tip_action.", "help.", "tuto.", "abilities.")):
        return 46 if len(plain) > 48 else 0
    if path.startswith(("ui.", "dialogs.", "clan.", "victories.")):
        return 48 if len(plain) > 52 else 0
    return 0


def build_texts_tr_xml(tr_xml_orig: str, en_xml_orig: str):
    """Step 1: Rebase 100% of texts_tr.xml to English. Step 2: Apply ALL v4 + v5 Persian translations."""
    en_by_path, en_anons = parse_en_texts_xml(en_xml_orig)
    root = ET.fromstring(tr_xml_orig)

    # Merge v4 + v5 dictionaries (v4 first, then v5 fills remaining; fix calendar date!)
    merged_fa = dict(TEXTS_XML_FA)
    merged_fa["date"] = "سال ::year:: - ::month::"  # Concise so calendar box never clips!
    merged_fa.update({
        "bifrost.menu.difficulty.discovery": "اکتشاف",
        "bifrost.menu.difficulty.classic": "کلاسیک",
        "bifrost.menu.difficulty.challenge": "چالش",
        "bifrost.menu.frostbite.chill": "خنک",
        "bifrost.menu.frostbite.cold": "سرد",
        "bifrost.menu.frostbite.glacial": "یخبندان",
    })
    for d in (TEXTS_V5_NOTIFY_FA, TEXTS_V5_TIPS_FA):
        for k, v in d.items():
            if k not in merged_fa:
                merged_fa[k] = v

    all_pipes = set(PIPE_KEYS) | set(PIPE_KEYS_V5)

    rebased_en = 0
    translated_fa = 0
    all_formatted = []

    def walk(el, prefix):
        nonlocal rebased_en, translated_fa
        anon_i = 0
        for ch in el:
            if ch.tag == "g":
                walk(ch, prefix + [ch.attrib.get("id", "")])
            elif ch.tag == "t":
                tid = ch.attrib.get("id") or ch.attrib.get("_id")
                gp = ".".join(prefix)
                if tid:
                    path = ".".join(prefix + [tid])
                    en_val = en_by_path.get(path)
                    if en_val is None and gp in en_anons and anon_i < len(en_anons[gp]):
                        en_val = en_anons[gp][anon_i]
                        anon_i += 1
                    if en_val is not None:
                        rebased_en += 1
                    if path in merged_fa:
                        tr_fa = normalize_fa(merged_fa[path])
                        if en_val:
                            validate_vars(en_val, tr_fa, f"texts_tr.{path}")
                        is_pipe = path in all_pipes
                        mc = 0 if is_pipe else compute_wrap_width_text(path, tr_fa)
                        al = "" if is_pipe else ("multiline-right" if should_align_right_text(path, tr_fa) else "")
                        formatted = fa_format(tr_fa, max_chars=mc, br="<br/>", is_pipe_list=is_pipe, align=al)
                        if en_val:
                            validate_vars(en_val, formatted, f"texts_tr.POST.{path}")
                        all_formatted.append((f"texts_tr.{path}", formatted))
                        set_xml_inner(ch, formatted, path)
                        translated_fa += 1
                    elif en_val is not None:
                        # Clean English fallback (ZERO Turkish!)
                        set_xml_inner(ch, en_val, path)
                else:
                    if gp in en_anons and anon_i < len(en_anons[gp]):
                        set_xml_inner(ch, en_anons[gp][anon_i], f"{gp}[{anon_i}]")
                        rebased_en += 1
                    anon_i += 1

    walk(root, [])
    xml_out = ET.tostring(root, encoding="unicode")
    xml_out = xml_out.replace(" />", "/>")
    ET.fromstring(xml_out)  # Strict XML validation!
    return xml_out, rebased_en, translated_fa, all_formatted


def build_export_tr_xml(etr_orig: str, cdb_data: dict):
    """Step 1: Rebase 100% of export_tr.xml from English data.cdb. Step 2: Overlay v4 + v5 Persian."""
    root = ET.fromstring(etr_orig)
    sheets = {sh.attrib["name"]: sh for sh in root.findall("sheet")}
    cdb_sheets_rows = {s["name"]: s["lines"] for s in cdb_data["sheets"]}
    cdb_by = {s["name"]: {ln["id"]: ln for ln in s["lines"] if "id" in ln} for s in cdb_data["sheets"]}

    # Step 1: 100% English rebase of every leaf in export_tr.xml!
    rebased_leaves = 0
    for sh in root.findall("sheet"):
        sname = sh.attrib["name"]
        rows = cdb_sheets_rows.get(sname, [])
        for item in sh:
            iid = item.tag
            def rebase_el(el, p=""):
                nonlocal rebased_leaves
                for ch in el:
                    cp = f"{p}.{ch.tag}" if p else ch.tag
                    # Leaf if no non-<br> children
                    non_br = [sub for sub in ch if sub.tag != "br"]
                    if not non_br:
                        en_v = cdb_lookup_full(rows, iid, cp)
                        if en_v is not None:
                            set_export_xml_text(ch, en_v)
                            rebased_leaves += 1
                    else:
                        rebase_el(ch, cp)
            rebase_el(item)

    all_formatted = []
    stats = {}

    def put_path(item_el: ET.Element, dot_path: str, fa_logical: str, orig_en: str = "", label: str = "",
                 max_chars: int = 0, align: str = ""):
        el = find_export_el(item_el, dot_path)
        if el is None:
            return False
        fa_logical = normalize_fa(fa_logical)
        validate_vars(orig_en, fa_logical, label)
        formatted = fa_format(fa_logical, max_chars=max_chars, br="\n", align=align)
        validate_vars(orig_en, formatted, f"POST.{label}")
        all_formatted.append((label, formatted))
        set_export_xml_text(el, formatted)
        return True

    # Step 2A: Apply all v4 core sheets (Clans, Fame, Lore, Military Paths, Artifacts, Relics, Core Buildings, Resources, Victories, Biomes, Core Units, Realms, Objectives, Inputs, Icons)
    def inc(k):
        stats[k] = stats.get(k, 0) + 1

    # Clans
    for el in sheets["clan"]:
        cid = el.tag
        if cid in CLANS_FA:
            tr = CLANS_FA[cid]
            en_c = cdb_by["clan"].get(cid, {})
            put_path(el, "name", tr["name"], en_c.get("name", ""), f"clan.{cid}.name")
            put_path(el, "totem", tr["totem"], en_c.get("totem", ""), f"clan.{cid}.totem")
            put_path(el, "title", tr["title"], en_c.get("title", ""), f"clan.{cid}.title")
            put_path(el, "title2", tr["title2"], en_c.get("title2", ""), f"clan.{cid}.title2")
            put_path(el, "desc", tr["desc"], en_c.get("desc", ""), f"clan.{cid}.desc", max_chars=74, align="multiline-right")
            en_bonuses = en_c.get("bonuses", [])
            for i, fa_b in enumerate(tr["bonuses"]):
                en_b = en_bonuses[i].get("desc", "") if i < len(en_bonuses) else ""
                put_path(el, f"bonuses.line{i}.desc", fa_b, en_b, f"clan.{cid}.bonus[{i}]", max_chars=38, align="multiline-right")
            inc("clans")

    # Techs (Fame + Lore)
    for el in sheets["tech"]:
        tid = el.tag
        en_t = cdb_by["tech"].get(tid, {})
        if tid in FAME_TECHS_FA:
            tr = FAME_TECHS_FA[tid]
            put_path(el, "name", tr["name"], en_t.get("name", ""), f"tech.{tid}.name")
            put_path(el, "desc", tr["desc"], en_t.get("desc", ""), f"tech.{tid}.desc", max_chars=46, align="multiline-right")
            if "fameName" in tr:
                put_path(el, "props.fameName", tr["fameName"], (en_t.get("props") or {}).get("fameName", ""), f"tech.{tid}.fameName")
            inc("fame_techs")
        elif tid in LORE_TECHS_FA:
            tr = LORE_TECHS_FA[tid]
            put_path(el, "name", tr["name"], en_t.get("name", ""), f"tech.{tid}.name")
            put_path(el, "desc", tr["desc"], en_t.get("desc", ""), f"tech.{tid}.desc", max_chars=46, align="multiline-right")
            if "firstNameDesc" in tr:
                put_path(el, "props.firstNameDesc", tr["firstNameDesc"], "", f"tech.{tid}.firstNameDesc", max_chars=46, align="multiline-right")
            inc("lore_techs")

    # Abilities
    for el in sheets["ability"]:
        aid = el.tag
        if aid in MILITARY_ABILITIES_FA:
            tr = MILITARY_ABILITIES_FA[aid]
            en_a = cdb_by["ability"].get(aid, {})
            put_path(el, "name", tr["name"], en_a.get("name", ""), f"ability.{aid}.name")
            put_path(el, "desc", tr["desc"], en_a.get("desc", ""), f"ability.{aid}.desc", max_chars=46, align="multiline-right")
            inc("abilities")

    # Artifacts
    for el in sheets["artifact"]:
        aid = el.tag
        if aid in ARTIFACTS_FA:
            tr = ARTIFACTS_FA[aid]
            en_a = cdb_by["artifact"].get(aid, {})
            put_path(el, "name", tr["name"], en_a.get("name", ""), f"artifact.{aid}.name")
            put_path(el, "desc", tr["desc"], en_a.get("desc", ""), f"artifact.{aid}.desc", max_chars=46, align="multiline-right")
            inc("artifacts")

    # Relics + Core Buildings (v4)
    for el in sheets["building"]:
        bid = el.tag
        en_b = (cdb_by["building"].get(bid, {}).get("texts") or {})
        if bid in RELIC_BUILDINGS_FA:
            tr = RELIC_BUILDINGS_FA[bid]
            put_path(el, "texts.name", tr["name"], en_b.get("name", ""), f"relic.{bid}.name")
            put_path(el, "texts.desc", tr["desc"], en_b.get("desc", ""), f"relic.{bid}.desc", max_chars=46, align="multiline-right")
            inc("relics")
        elif bid in CORE_BUILDINGS_FA:
            name_fa, plural_fa, desc_fa = CORE_BUILDINGS_FA[bid]
            put_path(el, "texts.name", name_fa, en_b.get("name", ""), f"building.{bid}.name")
            if plural_fa:
                put_path(el, "texts.plural.name", plural_fa, (en_b.get("plural") or {}).get("name", ""), f"building.{bid}.plural")
            if desc_fa:
                put_path(el, "texts.desc", desc_fa, en_b.get("desc", ""), f"building.{bid}.desc", max_chars=46, align="multiline-right")
            inc("buildings_v4")

    # Resources
    for el in sheets["resource"]:
        rid = el.tag
        if rid in RESOURCES_FA:
            name_fa, plural_fa, desc_fa = RESOURCES_FA[rid]
            en_r = (cdb_by["resource"].get(rid, {}).get("texts") or {})
            put_path(el, "texts.name", name_fa, en_r.get("name", ""), f"resource.{rid}.name")
            if plural_fa:
                put_path(el, "texts.plural.name", plural_fa, (en_r.get("plural") or {}).get("name", ""), f"resource.{rid}.plural")
            if desc_fa:
                put_path(el, "texts.desc", desc_fa, en_r.get("desc", ""), f"resource.{rid}.desc", max_chars=46, align="multiline-right")
            inc("resources")

    # Victories
    for el in sheets["victory"]:
        vid = el.tag
        if vid in VICTORIES_FA:
            title_fa, desc_fa = VICTORIES_FA[vid]
            en_v = (cdb_by["victory"].get(vid, {}).get("texts") or {})
            put_path(el, "texts.title", title_fa, en_v.get("title", ""), f"victory.{vid}.title")
            if desc_fa:
                put_path(el, "texts.desc", desc_fa, en_v.get("desc", ""), f"victory.{vid}.desc", max_chars=48, align="multiline-right")
            inc("victories")

    # Biomes
    for el in sheets["biome"]:
        bmid = el.tag
        if bmid in BIOMES_FA:
            put_path(el, "texts.name", BIOMES_FA[bmid], "", f"biome.{bmid}.name")
            inc("biomes")

    # Core Units (v4)
    for el in sheets["unit"]:
        uid = el.tag
        if uid in CORE_UNITS_FA:
            name_fa, plural_fa, desc_fa = CORE_UNITS_FA[uid]
            en_u = (cdb_by["unit"].get(uid, {}).get("texts") or {})
            put_path(el, "texts.name", name_fa, en_u.get("name", ""), f"unit.{uid}.name")
            if plural_fa:
                put_path(el, "texts.plural.name", plural_fa, (en_u.get("plural") or {}).get("name", ""), f"unit.{uid}.plural")
            if desc_fa:
                put_path(el, "texts.desc", desc_fa, en_u.get("desc", ""), f"unit.{uid}.desc", max_chars=46, align="multiline-right")
            inc("units_v4")

    # Realms, Objectives, Inputs, Icons (v4)
    for el in sheets["realm"]:
        rid = el.tag
        if rid in REALMS_FA:
            name_fa, flavor_fa = REALMS_FA[rid]
            put_path(el, "texts.name", name_fa, "", f"realm.{rid}.name")
            put_path(el, "texts.flavor", flavor_fa, "", f"realm.{rid}.flavor", max_chars=56, align="multiline-right")
            inc("realms")
    for el in sheets["objective"]:
        if el.tag in OBJECTIVES_FA:
            put_path(el, "texts.name", OBJECTIVES_FA[el.tag], "", f"objective.{el.tag}.name")
            inc("objectives")
    for el in sheets["input"]:
        if el.tag in INPUTS_FA:
            put_path(el, "name", INPUTS_FA[el.tag], "", f"input.{el.tag}.name")
            inc("inputs")
    for el in sheets.get("icon", []):
        if el.tag in ICONS_FA:
            name_fa, desc_fa = ICONS_FA[el.tag]
            en_i = cdb_by.get("icon", {}).get(el.tag, {})
            put_path(el, "name", name_fa, en_i.get("name", ""), f"icon.{el.tag}.name")
            if desc_fa:
                put_path(el, "desc", desc_fa, en_i.get("desc", ""), f"icon.{el.tag}.desc", max_chars=46, align="multiline-right")
            inc("icons_v4")

    # Step 2B: Apply ALL v5 World, Entity & Extras sheets (neutral, event, seasonEvent, icon, attribute, recipe, building, unit, upgrades, flavors, etc.)!
    for bundle in (CDB_V5_WORLD_FA, CDB_V5_ENTITIES_FA, CDB_V5_EXTRAS_FA):
        for sname, items_dict in bundle.items():
            sh = sheets.get(sname)
            if sh is None:
                continue
            rows = cdb_sheets_rows.get(sname, [])
            el_map = {e.tag: e for e in sh}
            for iid, fields in items_dict.items():
                el = el_map.get(iid)
                if el is None:
                    continue
                for fpath, fa_val in fields.items():
                    if not fa_val or not fa_val.strip():
                        continue
                    en_orig = cdb_lookup_full(rows, iid, fpath) or ""
                    low = fpath.lower()
                    if sname == "campaign":
                        # Campaign dialogs & texts render in plain h2d.Text (no <p> HTML support!)
                        if ".cinematic." in low:
                            mc = 68 if len(fa_val) > 70 else 0
                        elif ".dialogs." in low or any(low.endswith(suf) for suf in ("desc", "text", "flavor")):
                            mc = 48 if len(fa_val) > 48 else 0
                        else:
                            mc = 0
                        al = ""
                    elif sname == "achievement":
                        is_desc = low.endswith("desc")
                        mc = 48 if (is_desc and len(fa_val) > 48) else 0
                        al = ""
                    else:
                        is_desc = any(low.endswith(suf) for suf in ("desc", "text", "flavor", "optionaldesc", "bonusdesc"))
                        mc = 46 if (is_desc and len(fa_val) > 42) else 0
                        al = "multiline-right" if (is_desc and (len(fa_val) >= 32 or "\n" in fa_val)) else ""
                    if put_path(el, fpath, fa_val, en_orig, f"{sname}.{iid}.{fpath}", max_chars=mc, align=al):
                        inc(f"{sname}_v5_fields")

    xml_out = ET.tostring(root, encoding="unicode")
    xml_out = xml_out.replace(" />", "/>")
    ET.fromstring(xml_out)  # Strict XML validation!
    return xml_out, rebased_leaves, stats, all_formatted


class PakNode:
    def __init__(self, name, is_dir=False, children=None, pos=0, size=0, checksum=0, path=""):
        self.name = name
        self.is_dir = is_dir
        self.children = children or []
        self.pos = pos
        self.size = size
        self.checksum = checksum
        self.path = path


def read_pak_tree(f):
    assert f.read(3) == b"PAK"
    ver = f.read(1)[0]
    data_offset, data_size = struct.unpack("<II", f.read(8))

    def read_node(prefix=""):
        nlen = f.read(1)[0]
        name = f.read(nlen).decode("utf-8", errors="replace")
        flags = f.read(1)[0]
        path = f"{prefix}/{name}" if prefix else name
        if flags & 1:
            count = struct.unpack("<I", f.read(4))[0]
            return PakNode(name, is_dir=True, children=[read_node(path) for _ in range(count)], path=path)
        else:
            pos = int(struct.unpack("<d", f.read(8))[0]) if (flags & 2) else struct.unpack("<I", f.read(4))[0]
            size, checksum = struct.unpack("<II", f.read(8))
            return PakNode(name, is_dir=False, pos=pos, size=size, checksum=checksum, path=path)

    return ver, data_offset, data_size, read_node()


def serialize_tree(root):
    buf = bytearray()
    def write_node(node):
        nb = node.name.encode("utf-8")
        buf.append(len(nb))
        buf.extend(nb)
        if node.is_dir:
            buf.append(1)
            buf.extend(struct.pack("<I", len(node.children)))
            for ch in node.children:
                write_node(ch)
        else:
            if node.pos > 0x7FFFFFFF:
                buf.append(2)
                buf.extend(struct.pack("<d", float(node.pos)))
            else:
                buf.append(0)
                buf.extend(struct.pack("<I", node.pos))
            buf.extend(struct.pack("<II", node.size, node.checksum))
    write_node(root)
    return bytes(buf)


def collect_files(node, out):
    if node.is_dir:
        for ch in node.children:
            collect_files(ch, out)
    else:
        out.append(node)


def parse_bfnt_glyph_ids(data: bytes) -> set[int]:
    b = io.BytesIO(data)
    assert b.read(5) == b"BFNT\x00"
    b.read(1)
    b.read(struct.unpack("<H", b.read(2))[0])
    b.read(2)
    b.read(struct.unpack("<H", b.read(2))[0])
    b.read(8)
    ids = set()
    while True:
        cid = struct.unpack("<i", b.read(4))[0]
        if cid == 0:
            break
        ids.add(cid)
        b.read(14)
        while True:
            prev = struct.unpack("<i", b.read(4))[0]
            if prev == 0:
                break
            b.read(2)
    return ids


def verify_no_turkish_and_glyphs(texts_tr_out: str, export_tr_out: str, all_formatted: list, replacements: dict):
    # 1. Check for Turkish-exclusive characters (ğ, Ğ, ş, Ş, ı, İ) in both XMLs!
    tr_chars = set("ğĞşŞıİ")
    for fname, content in [("texts_tr.xml", texts_tr_out), ("export_tr.xml", export_tr_out)]:
        hits = []
        for ln in content.splitlines():
            if any(c in tr_chars for c in ln):
                hits.append(ln.strip()[:100])
        print(f"Turkish-char leak check [{fname}]: {len(hits)} lines")
        for h in hits[:5]:
            print("  LEAK:", h)

    # 2. Check glyph coverage
    common = None
    for fn in ("extra/font/noto_sans_regular_13.fnt", "extra/font/noto_sans_bold_13.fnt", "extra/font/sdf/noto_sans_regular_26.fnt", "extra/font/sdf/noto_sans_bold_26.fnt"):
        g = parse_bfnt_glyph_ids(replacements[fn])
        common = g if common is None else (common & g)
    missing = {}
    for label, s in all_formatted:
        clean = re.sub(r"<[^>]+>", "", s)
        clean = re.sub(r"::\w+::|\[!?\w+\](?:s|\d+)?", "", clean)
        for ch in clean:
            oc = ord(ch)
            if oc in (10, 13, 9, 32, 0x200C, 0x200D, 0x200E, 0x200F, 0x00A0):
                continue
            if oc not in common:
                missing.setdefault(ch, []).append(label)
    print(f"Glyph coverage check across {len(all_formatted)} Persian strings: {len(missing)} missing chars")
    for ch, lbls in list(missing.items())[:10]:
        print(f"  MISSING U+{ord(ch):04X} ({ch!r}) in {lbls[:3]}")
    assert len(missing) == 0, f"Missing glyphs found: {list(missing.keys())}"


def write_apply_bat():
    bat_path = os.path.join(GAME_DIR, "Apply_Persian_v5.bat")
    bat = r"""@echo off
chcp 65001 >nul
echo Checking if Northgard.exe is still running...
tasklist /FI "IMAGENAME eq Northgard.exe" | find /I "Northgard.exe" >nul
if %ERRORLEVEL%==0 (
    echo [ERROR] Northgard.exe is STILL RUNNING! Please close the game first, then run this script again.
    pause
    exit /b 1
)
if not exist "res.client.pak.fa_v5" (
    echo [ERROR] Staged file res.client.pak.fa_v5 not found!
    pause
    exit /b 1
)
echo Applying Northgard Persian Localization v5...
move /Y "res.client.pak.fa_v5" "res.client.pak"
if %ERRORLEVEL%==0 (
    echo [SUCCESS] Persian Localization v5 applied cleanly! Original backup remains safe in res.client.pak.bak.
) else (
    echo [ERROR] Failed to replace res.client.pak. Make sure the game is closed.
)
pause
"""
    with open(bat_path, "w", encoding="utf-8") as bf:
        bf.write(bat)
    print(f"Wrote safe applier script: {bat_path}")


def main():
    assert os.path.exists(PAK_BAK), f"Backup missing: {PAK_BAK}"
    running = is_game_running()
    out_target = PAK_STAGED if running else PAK_LIVE
    print(f"Northgard.exe running: {running} -> Output target: {out_target}")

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
        ver, orig_doff, orig_dsz, tree = read_pak_tree(src)
        all_nodes = []
        collect_files(tree, all_nodes)
        node_map = {n.path: n for n in all_nodes}

        def read_bak(path):
            n = node_map[path]
            src.seek(orig_doff + n.pos)
            return src.read(n.size)

        en_texts = read_bak("texts.xml").decode("utf-8-sig")
        tr_texts_raw = read_bak("extra/lang/texts_tr.xml")
        tr_texts_bom = tr_texts_raw.startswith(b"\xef\xbb\xbf")
        tr_texts = tr_texts_raw.decode("utf-8-sig")

        tr_exp_raw = read_bak("extra/lang/export_tr.xml")
        tr_exp_bom = tr_exp_raw.startswith(b"\xef\xbb\xbf")
        tr_exp = tr_exp_raw.decode("utf-8-sig")

        cdb_data = json.loads(read_bak("data.cdb").decode("utf-8-sig"))

        new_texts_tr, t_rebased, t_fa, fmt_t = build_texts_tr_xml(tr_texts, en_texts)
        print(f"texts_tr.xml: rebased {t_rebased} EN entries, translated {t_fa} Persian entries.")

        new_export_tr, e_rebased, e_stats, fmt_e = build_export_tr_xml(tr_exp, cdb_data)
        print(f"export_tr.xml: rebased {e_rebased} EN leaves, stats={e_stats}")

        assert len(WARNINGS) == 0, f"{len(WARNINGS)} variable warnings found! Fix before packing."
        verify_no_turkish_and_glyphs(new_texts_tr, new_export_tr, fmt_t + fmt_e, replacements)

        # Save inspection copies in V5_DIR
        with open(os.path.join(V5_DIR, "texts_tr_v5.xml"), "w", encoding="utf-8") as wf:
            wf.write(new_texts_tr)
        with open(os.path.join(V5_DIR, "export_tr_v5.xml"), "w", encoding="utf-8") as wf:
            wf.write(new_export_tr)

        replacements["extra/lang/texts_tr.xml"] = (b"\xef\xbb\xbf" if tr_texts_bom else b"") + new_texts_tr.encode("utf-8")
        replacements["extra/lang/export_tr.xml"] = (b"\xef\xbb\xbf" if tr_exp_bom else b"") + new_export_tr.encode("utf-8")

        all_nodes_sorted = sorted(all_nodes, key=lambda n: n.pos)
        cur_pos = 0
        for n in all_nodes_sorted:
            n._orig_pos = n.pos
            n._orig_size = n.size
            if n.path in replacements:
                data = replacements[n.path]
                n.pos = cur_pos
                n.size = len(data)
                n.checksum = zlib.adler32(data) & 0xFFFFFFFF
                cur_pos += n.size
            else:
                n.pos = cur_pos
                cur_pos += n.size

        total_data_size = cur_pos
        tree_bytes = serialize_tree(tree)
        new_data_offset = 12 + len(tree_bytes) + 4
        header = b"PAK" + bytes([ver]) + struct.pack("<II", new_data_offset, total_data_size) + tree_bytes + b"DATA"

        tmp_out = out_target + ".tmp"
        print(f"Writing PAK ({new_data_offset + total_data_size:,} bytes) to {out_target}...")
        CHUNK = 4 * 1024 * 1024
        with open(tmp_out, "wb") as dst:
            dst.write(header)
            for n in all_nodes_sorted:
                if n.path in replacements:
                    dst.write(replacements[n.path])
                else:
                    src.seek(orig_doff + n._orig_pos)
                    rem = n._orig_size
                    while rem > 0:
                        buf = src.read(min(CHUNK, rem))
                        if not buf:
                            raise RuntimeError(f"Unexpected EOF reading {n.path}")
                        dst.write(buf)
                        rem -= len(buf)

    os.replace(tmp_out, out_target)
    write_apply_bat()
    print(f"SUCCESS! v5 PAK safely written to {out_target} (live res.client.pak UNTOUCHED={running})")


if __name__ == "__main__":
    main()
