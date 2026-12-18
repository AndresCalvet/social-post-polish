#!/usr/bin/env python3
"""Inspect raster export dimensions and create mobile and guide previews."""
import argparse
import json
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageOps
except ImportError:
    raise SystemExit("Pillow is required. Install it in your environment to use this tool.")

FORMATS = {
    "feed-45": (1080, 1350),
    "feed-34": (1080, 1440),
    "square": (1080, 1080),
    "vertical": (1080, 1920),
    "vertical-ad": (1080, 1920),
    "linkedin-link": (1200, 627),
}


def guides(width, height, preset):
    margin = round(width * 96 / 1080)
    result = {"reference_margin": [margin, margin, width-margin, height-margin]}
    if preset in ("feed-45", "feed-34", "square"):
        crop_w = min(width, round(height * 3/4))
        crop_h = min(height, round(width * 4/3))
        x, y = (width-crop_w)//2, (height-crop_h)//2
        result["simulated_center_crop_3_4"] = [x, y, x+crop_w, y+crop_h]
    if preset in ("vertical", "vertical-ad"):
        x = round(width * .06)
        result["reference_safe_zone"] = [
            x, round(height * .14), width-x, height-round(height * .35)
        ]
    return result


def save_new(image, directory, filename):
    path = directory / filename
    index = 1
    while path.exists():
        path = directory / f"{Path(filename).stem}-{index}.png"
        index += 1
    # Exclusive creation prevents accidental overwrite of an original.
    with path.open("xb") as target:
        image.save(target, format="PNG")
    return str(path)


def inspect(path, preset, preview_width, directory, index):
    with Image.open(path) as original:
        img = ImageOps.exif_transpose(original).convert("RGBA")
    w, h = img.size
    rectangles = guides(w, h, preset)
    expected = FORMATS.get(preset)
    output = {
        "file": str(path),
        "dimensions": [w, h],
        "ratio": round(w/h, 4),
        "preset": preset,
        "expected_dimensions": list(expected) if expected else None,
        "matches_preset": (w, h) == expected if expected else None,
        "guides_xyxy": rectangles,
    }
    if directory is not None:
        directory.mkdir(parents=True, exist_ok=True)
        preview = img.resize((preview_width, max(1, round(h * preview_width/w))), Image.Resampling.LANCZOS)
        prefix = f"{index:02d}-{path.stem}"
        output["mobile_preview"] = save_new(preview, directory, prefix+"-mobile.png")
        marked = img.copy()
        draw = ImageDraw.Draw(marked)
        colors = ["#00C6FF", "#FFBF00", "#F23D88"]
        for i, (_, rect) in enumerate(rectangles.items()):
            if rect[2] > rect[0] and rect[3] > rect[1]:
                draw.rectangle((rect[0], rect[1], min(w-1, rect[2]), min(h-1, rect[3])), outline=colors[i], width=max(2, round(w/300)))
        output["guides_preview"] = save_new(marked, directory, prefix+"-guides.png")
        output["guide_colors"] = dict(zip(rectangles, colors))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", nargs="+", type=Path)
    parser.add_argument("--format", choices=["auto", *FORMATS], default="auto")
    parser.add_argument("--preview-width", type=int, default=390)
    parser.add_argument("--preview-dir", type=Path)
    args = parser.parse_args()
    if not 100 <= args.preview_width <= 2000:
        parser.error("--preview-width must be between 100 and 2000.")
    results = []
    failed = False
    for i, path in enumerate(args.images, 1):
        try:
            result = inspect(path, args.format, args.preview_width, args.preview_dir, i)
            failed |= result["matches_preset"] is False
            results.append(result)
        except (OSError, ValueError) as exc:
            results.append({"file": str(path), "error": str(exc)})
            failed = True
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
