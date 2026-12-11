"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = (float(v) for v in box)
    px1 = max(0, min(img_w, int(round(x1 / 1000.0 * img_w))))
    py1 = max(0, min(img_h, int(round(y1 / 1000.0 * img_h))))
    px2 = max(0, min(img_w, int(round(x2 / 1000.0 * img_w))))
    py2 = max(0, min(img_h, int(round(y2 / 1000.0 * img_h))))
    return [px1, py1, px2, py2]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(image_path) as raw:
        im = ImageOps.exif_transpose(raw).convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    stroke = max(3, int(round(min(w, h) / 150)))
    font = ImageFont.load_default()

    def _draw_box(box, color, label: str, label_bottom: bool = False):
        if box is None:
            return
        x1, y1, x2, y2 = norm1000_to_pixels(box, w, h)
        draw.rectangle([x1, y1, x2, y2], outline=color, width=stroke)
        tb = draw.textbbox((0, 0), label, font=font)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        pad = 3
        lx = max(0, min(w - tw - 2 * pad, x1))
        if label_bottom:
            ly = min(h - th - 2 * pad, y2 + 2)
        else:
            ly = max(0, y1 - th - 2 * pad - 2)
        draw.rectangle([lx, ly, lx + tw + 2 * pad, ly + th + 2 * pad], fill=color)
        draw.text((lx + pad, ly + pad), label, fill=(255, 255, 255), font=font)

    _draw_box(gold_box, GOLD_COLOR, "GOLD", label_bottom=False)
    _draw_box(pred_box, PRED_COLOR, "PRED", label_bottom=True)

    if caption:
        tb = draw.textbbox((0, 0), caption, font=font)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        pad = 4
        draw.rectangle([0, 0, min(w, tw + 2 * pad), min(h, th + 2 * pad)], fill=(0, 0, 0))
        draw.text((pad, pad), caption, fill=(255, 255, 255), font=font)

    im.save(out, format="PNG")
    return out
