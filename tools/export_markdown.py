"""Export standalone instructions with manual artwork checks. Uses only Python 3."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugins" / "fortnite-publisher" / "skills"
STANDARD = SKILLS / "fortnite-publisher"
QA = SKILLS / "fortnite-publisher-qa"


def read(path):
    return path.read_text(encoding="utf-8").strip()


def render(skill):
    sections = [read(skill / "SKILL.md")]
    if skill == QA:
        sections.append(read(skill / "references/qa.md"))
    release = read(skill / "references/release.md")
    start = release.index("- For local files with Python and Pillow")
    end = release.index("| Portal slot", start)
    manual = (
        "- Inspect the supplied files for dimensions, size, visual content and duplicates. "
        "Flag inaccessible files as unverified. Check JPEG or PNG thumbnails under 5 MB "
        "and a transparent PNG logo under 3 MB against the live portal limits."
    )
    sections.append(release[:start] + manual + "\n\n" + release[end:])
    text = "\n\n".join(sections) + "\n"
    replacements = {
        "[the release workflow](references/release.md)": "the release workflow below",
        "[the live QA checklist](references/qa.md)": "the live QA checklist below",
        "references/release.md": "the release workflow below",
        "Use the media helper only if the assets are accessible.": "Check supplied media manually.",
        "Pass a project-specific filename prefix with --prefix if needed. "
        "Use --keep-logo only for an existing correct logo.": "Keep the existing logo if still correct.",
    }
    for original, replacement in replacements.items():
        text = text.replace(original, replacement)
    for term in ("references/", "scripts/", "--prefix", "--keep-logo", "media helper"):
        if term in text:
            raise ValueError(f"Unresolved dependency in {skill.name}: {term}")
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on outdated exports without writing.")
    args = parser.parse_args()
    for item in ("references/release.md", "scripts/check_media.py"):
        if read(STANDARD / item) != read(QA / item):
            raise SystemExit(f"Sync both copies of {item} before exporting.")
    exports = {ROOT / "markdown" / (s.name + ".md"): render(s) for s in (STANDARD, QA)}
    for path, content in exports.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Regenerate {path.name} with python tools/export_markdown.py")
            print(f"Verified {path.name}")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(content.encode("utf-8"))
            print(f"Wrote {path.name}")


if __name__ == "__main__":
    main()
