import io
import os
import struct
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

PAK_PATH = r"YOUR_NORTHGARD_DIR"
OUT_DIR = r"YOUR_LOCAL_PATH"
os.makedirs(OUT_DIR, exist_ok=True)

VAZIR_REG = r"YOUR_LOCAL_PATH"
VAZIR_MED = r"YOUR_LOCAL_PATH"
VAZIR_BOLD = r"YOUR_LOCAL_PATH"

# Exact Persian/Arabic codepoints needed (Presentation Forms + Base + Digits + Punctuation)
def get_persian_codepoints():
    cps = set()
    # Punctuation & Persian letters base
    cps.update([0x060C, 0x061B, 0x061F, 0x0640])  # ، ؛ ؟ ـ
    for c in range(0x0621, 0x064B):
        cps.add(c)
    cps.update([0x067E, 0x0686, 0x0698, 0x06A9, 0x06AF, 0x06CC, 0x06C0, 0x0629, 0x0649])
    # Persian & Arabic digits
    for c in range(0x06F0, 0x06FA):
        cps.add(c)
    for c in range(0x0660, 0x066A):
        cps.add(c)
    # Presentation Forms-A (Persian letters پ چ ژ گ ک ی etc., including Farsi Yeh FBFC-FBFF)
    for c in range(0xFB50, 0xFBB2):
        cps.add(c)
    for c in range(0xFBD3, 0xFC00):
        cps.add(c)
    # Presentation Forms-B (Arabic letters + Lam-Alef ligatures)
    for c in range(0xFE80, 0xFEFD):
        cps.add(c)
    # Guillemets & ZWNJ
    cps.update([0x00AB, 0x00BB, 0x200C, 0x200D, 0x200E, 0x200F])
    return sorted(cps)


# Exact 1D squared Euclidean Distance Transform (Felzenszwalb & Huttenlocher, O(n))
def edt_1d(f):
    n = len(f)
    v = np.zeros(n, dtype=np.int32)
    z = np.zeros(n + 1, dtype=np.float64)
    k = 0
    v[0] = 0
    z[0] = -1e20
    z[1] = 1e20
    for q in range(1, n):
        fq = f[q]
        while True:
            vk = v[k]
            s = ((fq + q * q) - (f[vk] + vk * vk)) / (2.0 * (q - vk))
            if s <= z[k]:
                k -= 1
            else:
                break
        k += 1
        v[k] = q
        z[k] = s
        z[k + 1] = 1e20
    d = np.empty(n, dtype=np.float64)
    k = 0
    for q in range(n):
        while z[k + 1] < q:
            k += 1
        dq = q - v[k]
        d[q] = dq * dq + f[v[k]]
    return d


def edt_2d(binary_mask):
    """Distance from each 0-pixel to nearest 1-pixel."""
    INF = 1e12
    h, w = binary_mask.shape
    f = np.where(binary_mask, 0.0, INF)
    # Pass along columns
    g = np.empty_like(f)
    for x in range(w):
        g[:, x] = edt_1d(f[:, x])
    # Pass along rows
    d = np.empty_like(g)
    for y in range(h):
        d[y, :] = edt_1d(g[y, :])
    return np.sqrt(d)


def compute_sdf(alpha_hi, scale=4, px_range=4.0):
    """Fast exact windowed Euclidean SDF in pure NumPy (only computes within clamping radius)."""
    inside = alpha_hi >= 128
    h, w = inside.shape
    th, tw = h // scale, w // scale
    if not inside.any():
        return np.zeros((th, tw), dtype=np.uint8)

    # Find exact boundary pixels (inside pixels adjacent to outside, and outside adjacent to inside)
    max_r = int(math.ceil((px_range * 0.5 + 0.5) * scale))
    # Pad inside mask with False
    padded = np.pad(inside, max_r, mode="constant", constant_values=False)

    # Compute min squared distance to opposite class using vectorized shifted views
    best_sq = np.full((h, w), float((max_r + 1) ** 2), dtype=np.float32)
    for dy in range(-max_r, max_r + 1):
        dy2 = dy * dy
        for dx in range(-max_r, max_r + 1):
            d2 = dy2 + dx * dx
            if d2 == 0 or d2 > max_r * max_r:
                continue
            shifted = padded[max_r + dy : max_r + dy + h, max_r + dx : max_r + dx + w]
            diff = shifted ^ inside
            if diff.any():
                np.minimum(best_sq, np.where(diff, float(d2), best_sq), out=best_sq)

    dist = np.sqrt(best_sq) / float(scale)
    signed_hi = np.where(inside, dist, -dist)
    signed = signed_hi[:th * scale, :tw * scale].reshape(th, scale, tw, scale).mean(axis=(1, 3))
    norm = 0.5 + signed / px_range
    return np.clip(np.round(norm * 255.0), 0, 255).astype(np.uint8)


def parse_bfnt(data):
    b = io.BytesIO(data)
    magic = b.read(5)
    assert magic == b"BFNT\x00"
    ver = struct.unpack("<B", b.read(1))[0]
    name = b.read(struct.unpack("<H", b.read(2))[0]).decode("utf-8")
    size = struct.unpack("<h", b.read(2))[0]
    tile = b.read(struct.unpack("<H", b.read(2))[0]).decode("utf-8")
    line_height, base_line = struct.unpack("<hh", b.read(4))
    default_char = struct.unpack("<i", b.read(4))[0]
    glyphs = []
    while True:
        cid = struct.unpack("<i", b.read(4))[0]
        if cid == 0:
            break
        x, y, w, h, dx, dy, adv = struct.unpack("<HHHHhhh", b.read(14))
        kerns = []
        while True:
            prev = struct.unpack("<i", b.read(4))[0]
            if prev == 0:
                break
            koff = struct.unpack("<h", b.read(2))[0]
            kerns.append((prev, koff))
        glyphs.append((cid, x, y, w, h, dx, dy, adv, kerns))
    return {
        "ver": ver,
        "name": name,
        "size": size,
        "tile": tile,
        "line_height": line_height,
        "base_line": base_line,
        "default_char": default_char,
        "glyphs": glyphs,
    }


def write_bfnt(info):
    out = bytearray()
    out += b"BFNT\x00"
    out += struct.pack("<B", info["ver"])
    nb = info["name"].encode("utf-8")
    out += struct.pack("<H", len(nb)) + nb
    out += struct.pack("<h", info["size"])
    tb = info["tile"].encode("utf-8")
    out += struct.pack("<H", len(tb)) + tb
    out += struct.pack("<hh", info["line_height"], info["base_line"])
    out += struct.pack("<i", info["default_char"])
    for cid, x, y, w, h, dx, dy, adv, kerns in info["glyphs"]:
        out += struct.pack("<iHHHHhhh", cid, x, y, w, h, dx, dy, adv)
        for prev, koff in kerns:
            out += struct.pack("<ih", prev, koff)
        out += struct.pack("<i", 0)
    out += struct.pack("<i", 0)
    return bytes(out)


def render_glyph_bitmap(font, ch, base_line, outline=0):
    """Render a single glyph as RGBA image and return (img, dx, dy, adv)."""
    if ch in ("\u200c", "\u200d", "\u200e", "\u200f"):
        return None, 0, base_line, 0
    adv = max(1, int(round(font.getlength(ch))))
    fsize = font.size
    canvas_w = max(fsize * 3, adv * 3) + 20
    canvas_h = fsize * 3 + 20
    ox = canvas_w // 3
    oy = int(canvas_h * 0.65)

    mask = Image.new("L", (canvas_w, canvas_h), 0)
    draw = ImageDraw.Draw(mask)
    draw.text((ox, oy), ch, fill=255, font=font, anchor="ls")
    bbox = mask.getbbox()
    if bbox is None:
        return None, 0, base_line, adv

    x0, y0, x1, y1 = bbox
    if outline > 0:
        pad = outline + 1
        x0 = max(0, x0 - pad)
        y0 = max(0, y0 - pad)
        x1 = min(canvas_w, x1 + pad)
        y1 = min(canvas_h, y1 + pad)
        fg = mask.crop((x0, y0, x1, y1))
        # Dilate for black outline
        bg = fg.filter(ImageFilter.MaxFilter(outline * 2 + 1))
        # Slight smooth
        w, h = fg.size
        rgba = np.zeros((h, w, 4), dtype=np.uint8)
        fg_a = np.array(fg, dtype=np.float32) / 255.0
        bg_a = np.array(bg, dtype=np.float32) / 255.0
        # Composite white fg over black outline
        out_a = fg_a + bg_a * (1.0 - fg_a)
        rgb_v = np.where(out_a > 1e-5, (fg_a * 255.0) / np.maximum(out_a, 1e-5), 0.0)
        rgba[:, :, 0] = np.clip(rgb_v, 0, 255).astype(np.uint8)
        rgba[:, :, 1] = rgba[:, :, 0]
        rgba[:, :, 2] = rgba[:, :, 0]
        rgba[:, :, 3] = np.clip(out_a * 255.0, 0, 255).astype(np.uint8)
        img = Image.fromarray(rgba, "RGBA")
    else:
        fg = mask.crop((x0, y0, x1, y1))
        w, h = fg.size
        rgba = np.zeros((h, w, 4), dtype=np.uint8)
        rgba[:, :, 0] = 255
        rgba[:, :, 1] = 255
        rgba[:, :, 2] = 255
        rgba[:, :, 3] = np.array(fg)
        img = Image.fromarray(rgba, "RGBA")

    dx = x0 - ox
    dy = base_line + (y0 - oy)
    return img, dx, dy, adv


def render_glyph_sdf(ttf_path, fsize, ch, base_line, scale=4, pad=3, px_range=4.0):
    """Render a single glyph as RGB SDF image and return (img, dx, dy, adv)."""
    if ch in ("\u200c", "\u200d", "\u200e", "\u200f"):
        return None, 0, base_line, 0
    font_1x = ImageFont.truetype(ttf_path, fsize)
    adv = max(1, int(round(font_1x.getlength(ch))))
    font_hi = ImageFont.truetype(ttf_path, fsize * scale)

    canvas_w = (max(fsize * 3, adv * 3) + 20) * scale
    canvas_h = (fsize * 3 + 20) * scale
    ox = (canvas_w // 3 // scale) * scale
    oy = (int(canvas_h * 0.65) // scale) * scale

    mask = Image.new("L", (canvas_w, canvas_h), 0)
    draw = ImageDraw.Draw(mask)
    draw.text((ox, oy), ch, fill=255, font=font_hi, anchor="ls")
    bbox = mask.getbbox()
    if bbox is None:
        return None, 0, base_line, adv

    # Align crop box to scale grid with padding
    x0 = max(0, (bbox[0] // scale - pad) * scale)
    y0 = max(0, (bbox[1] // scale - pad) * scale)
    x1 = min(canvas_w, ((bbox[2] + scale - 1) // scale + pad) * scale)
    y1 = min(canvas_h, ((bbox[3] + scale - 1) // scale + pad) * scale)

    crop_hi = np.array(mask.crop((x0, y0, x1, y1)))
    sdf = compute_sdf(crop_hi, scale=scale, px_range=px_range)
    rgb = np.stack([sdf, sdf, sdf], axis=-1)
    img = Image.fromarray(rgb, "RGB")

    dx = (x0 - ox) // scale
    dy = base_line + (y0 - oy) // scale
    return img, dx, dy, adv


def pack_extra_glyphs(orig_img, rendered_items, is_sdf=False):
    """Append rendered glyph images below orig_img without touching existing glyphs."""
    orig_w, orig_h = orig_img.size
    atlas_w = max(orig_w, 512)
    margin = 2

    # Shelf-pack below orig_h + margin
    cur_x = margin
    cur_y = orig_h + margin
    row_h = 0
    placements = []
    for cid, gimg, dx, dy, adv in rendered_items:
        if gimg is None:
            placements.append((cid, 0, 0, 0, 0, dx, dy, adv))
            continue
        gw, gh = gimg.size
        if cur_x + gw + margin > atlas_w:
            cur_x = margin
            cur_y += row_h + margin
            row_h = 0
        placements.append((cid, cur_x, cur_y, gw, gh, dx, dy, adv))
        cur_x += gw + margin
        if gh > row_h:
            row_h = gh

    new_h = cur_y + row_h + margin
    # Round up height to multiple of 4
    new_h = ((new_h + 3) // 4) * 4

    if is_sdf:
        new_img = Image.new("RGB", (atlas_w, new_h), (0, 0, 0))
    else:
        new_img = Image.new("RGBA", (atlas_w, new_h), (0, 0, 0, 0))
    new_img.paste(orig_img, (0, 0))

    for (cid, gimg, dx, dy, adv), (_, px, py, gw, gh, _, _, _) in zip(rendered_items, placements):
        if gimg is not None:
            new_img.paste(gimg, (px, py))

    return new_img, placements


def main():
    with open(PAK_PATH, "rb") as f:
        f.read(4)
        data_offset, _ = struct.unpack("<II", f.read(8))
        files = {}
        def read_entry(prefix=""):
            n = f.read(1)[0]
            name = f.read(n).decode("utf-8", errors="replace")
            flags = f.read(1)[0]
            path = f"{prefix}/{name}" if prefix else name
            if flags & 1:
                for _ in range(struct.unpack("<I", f.read(4))[0]):
                    read_entry(path)
            else:
                pos = int(struct.unpack("<d", f.read(8))[0]) if (flags & 2) else struct.unpack("<I", f.read(4))[0]
                size, csum = struct.unpack("<II", f.read(8))
                files[path] = (pos, size, csum)
        read_entry()

        def read_pak(path):
            pos, size, _ = files[path]
            f.seek(data_offset + pos)
            return f.read(size)

        cps = get_persian_codepoints()
        font_list = [
            k for k in sorted(files)
            if k.startswith("extra/font/") and k.endswith(".fnt")
            and not any(x in k for x in ["_cjk_", "_ja_", "_ko_"])
        ]

        print(f"Processing {len(font_list)} fonts with {len(cps)} Persian codepoints...")

        for fn in font_list:
            png_path = fn.replace(".fnt", ".png")
            info = parse_bfnt(read_pak(fn))
            orig_img = Image.open(io.BytesIO(read_pak(png_path)))
            existing_cids = {g[0] for g in info["glyphs"]}
            to_add = [c for c in cps if c not in existing_cids]

            is_sdf = "/sdf/" in fn
            is_bold = "bold" in fn
            is_italic = "italic" in fn
            outline = 2 if "outline" in fn else 0
            ttf = VAZIR_BOLD if is_bold else (VAZIR_MED if is_italic else VAZIR_REG)
            # Match visual scale of Noto Sans
            fsize = max(8, info["size"])

            rendered = []
            if is_sdf:
                sc = 2
                for c in to_add:
                    gimg, dx, dy, adv = render_glyph_sdf(ttf, fsize, chr(c), info["base_line"], scale=sc, pad=3, px_range=4.0)
                    rendered.append((c, gimg, dx, dy, adv))
            else:
                font_obj = ImageFont.truetype(ttf, fsize)
                for c in to_add:
                    gimg, dx, dy, adv = render_glyph_bitmap(font_obj, chr(c), info["base_line"], outline=outline)
                    rendered.append((c, gimg, dx, dy, adv))

            new_img, placements = pack_extra_glyphs(orig_img, rendered, is_sdf=is_sdf)
            for cid, px, py, gw, gh, dx, dy, adv in placements:
                info["glyphs"].append((cid, px, py, gw, gh, dx, dy, adv, []))

            # Save outputs mirroring PAK path
            out_fnt = os.path.join(OUT_DIR, fn.replace("/", os.sep))
            out_png = os.path.join(OUT_DIR, png_path.replace("/", os.sep))
            os.makedirs(os.path.dirname(out_fnt), exist_ok=True)
            with open(out_fnt, "wb") as wf:
                wf.write(write_bfnt(info))
            new_img.save(out_png, "PNG", optimize=True)
            print(f"  OK {fn}: +{len(placements)} glyphs, img {orig_img.size} -> {new_img.size}")

    # Render a quick visual preview using noto_sans_bold_18 to verify joining & baseline
    import arabic_reshaper
    from bidi.algorithm import get_display

    sample_fnt = parse_bfnt(open(os.path.join(OUT_DIR, "extra", "font", "noto_sans_bold_18.fnt"), "rb").read())
    sample_png = Image.open(os.path.join(OUT_DIR, "extra", "font", "noto_sans_bold_18.png"))
    gmap = {g[0]: g for g in sample_fnt["glyphs"]}

    lines = [
        "تک‌نفره - بخش داستانی - چندنفره",
        "بارگذاری بازی - تنظیمات - خروج از بازی",
        "نبرد - فتح سرزمین - بایفراست",
    ]
    prev_im = Image.new("RGBA", (520, 140), (24, 28, 36, 255))
    y_cur = 18
    for line in lines:
        disp = get_display(arabic_reshaper.reshape(line))
        x_cur = 20
        for ch in disp:
            g = gmap.get(ord(ch)) or gmap.get(sample_fnt["default_char"])
            if not g:
                continue
            _, gx, gy, gw, gh, dx, dy, adv, _ = g
            if gw > 0 and gh > 0:
                crop = sample_png.crop((gx, gy, gx + gw, gy + gh))
                prev_im.alpha_composite(crop, (x_cur + dx, y_cur + dy))
            x_cur += adv
        y_cur += sample_fnt["line_height"] + 12

    preview_path = os.path.join(OUT_DIR, "preview_persian.png")
    prev_im.save(preview_path)
    print(f"\nSaved visual preview to {preview_path}")


if __name__ == "__main__":
    main()
