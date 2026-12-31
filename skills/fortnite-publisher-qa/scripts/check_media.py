"""Read-only local Fortnite thumbnail checks. Never contacts Epic or any editor."""
import argparse
import hashlib
import json
import re
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    raise SystemExit("Pillow is unavailable. Check media manually using references/release.md.")

SLOTS = {
    "Landscape-Title": (1920, 1080),
    "Landscape-Art": (1920, 1080),
    "Portrait-Title": (1440, 1920),
    "Portrait-Art": (1440, 1920),
    "Logo": (1440, 608),
}


def inspect(folder, prefix="", keep_logo=False):
    files = [p for p in folder.iterdir() if not p.is_symlink() and p.is_file()
             and p.suffix.lower() in (".png", ".jpg", ".jpeg")]
    result = {}
    errors = []
    seen = {}
    for slot, size in SLOTS.items():
        logo = slot == "Logo"
        if logo and keep_logo:
            result[slot] = "Verify existing logo in the portal"
            continue
        lead = re.escape(prefix) + "[-_ ]+" if prefix else "(?:.+[-_ ])?"
        pattern = lead + slot.replace("-", "[-_ ]+")
        hits = sorted([p for p in files if re.fullmatch(pattern, p.stem, re.I)])
        if len(hits) != 1:
            errors.append(f"{slot} needs one match. Found {len(hits)}.")
            result[slot] = [p.name for p in hits]
            continue
        file = hits[0]
        item = result[slot] = {"file": file.name, "bytes": file.stat().st_size}
        if item["bytes"] >= (3 if logo else 5) * 1_000_000:
            errors.append(f"{slot} exceeds the conservative file limit. Check the portal.")
            continue
        item["sha256"] = hashlib.sha256(file.read_bytes()).hexdigest()
        try:
            with Image.open(file) as raw:
                item["format"] = raw.format
                item["dimensions"] = list(raw.size)
                expected = "PNG" if file.suffix.lower() == ".png" else "JPEG"
                if raw.format != expected or (logo and raw.format != "PNG"):
                    errors.append(f"{slot} has the wrong file type.")
                if raw.size != size:
                    errors.append(f"{slot} needs {size[0]} x {size[1]}.")
                    continue
                if getattr(raw, "is_animated", False):
                    errors.append(f"{slot} must be a still image.")
                    continue
                image = ImageOps.exif_transpose(raw).convert("RGBA")
                if image.size != size:
                    errors.append(f"{slot} displays with a different orientation.")
                alpha_min, alpha_max = image.getchannel("A").getextrema()
                if alpha_max == 0 or (logo and alpha_min == 255):
                    errors.append(f"{slot} has invalid transparency.")
                key = hashlib.sha256(image.tobytes()).digest()
                if key in seen:
                    errors.append(f"{slot} has identical pixels to {seen[key]}.")
                seen[key] = slot
        except (OSError, ValueError, Image.DecompressionBombError, SyntaxError):
            errors.append(f"{slot} could not be decoded.")
    return {"files": result, "errors": errors,
            "next": "Check visual content, ownership, slot mapping and current portal rules."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--prefix", default="", help="Restrict all filenames to this project prefix.")
    parser.add_argument("--keep-logo", action="store_true", help="Manually verify retained portal logo.")
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("Choose a readable, project-specific media folder.")
    report = inspect(args.folder, args.prefix, args.keep_logo)
    print(json.dumps(report, indent=2))
    raise SystemExit(1 if report["errors"] else 0)
