#!/usr/bin/env python3
"""Build one Claude Code plugin folder per skill bucket under plugins/, holding only files a plugin directory accepts.

The plugin directory accepts, from an organization that is not Verified, only Markdown, text, JSON, YAML and
PNG, JPEG, GIF, WebP or ICO images, with no file that starts with `#!`, and at most 500 KiB of non-image files per
plugin. skills/ stays the source: this script copies each shipped skill into plugins/<bucket>/skills/<skill>/, drops
the files only other harnesses read (apm.yml, agents/), and turns each script into a Markdown file holding it as one
fenced code block, with a note in SKILL.md telling the agent to write the block out before running or copying it.
It also lists those plugins in .claude-plugin/marketplace.json, so adding the repository as a marketplace offers only
plugins that pass validation, never the repository root.

Usage: python3 scripts/build-plugins.py [--check]
  --check  build into a scratch folder, change nothing, and exit 1 if plugins/ is stale or a rule fails.
Needs: Python 3 standard library.
"""

import filecmp
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote

REPOSITORY = Path(__file__).resolve().parent.parent
OUTPUT = REPOSITORY / "plugins"
PREFIX = "dyrits-"

ALLOWED_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
DROPPED = {"apm.yml", "agents", ".DS_Store", "__pycache__"}
TEXT_LIMIT = 500 * 1024
LANGUAGES = {".py": "python", ".sh": "bash", ".mjs": "javascript", ".js": "javascript", ".ts": "typescript"}
LINK = re.compile(r"(\]\()([^)\s]+)(\))")


def language(path, text):
    if path.suffix in LANGUAGES:
        return LANGUAGES[path.suffix]
    first = text.split("\n", 1)[0]
    if first.startswith("#!"):
        if "python" in first:
            return "python"
        if "node" in first:
            return "javascript"
        return "bash"
    return ""


def as_markdown(relative, text):
    """A script as one fenced block, with a fence longer than any backtick run inside it."""
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    body = text if text.endswith("\n") else text + "\n"
    return (
        f"# `{relative}`\n\n"
        f"This skill ships `{relative}` as Markdown, because the plugin directory accepts no scripts. "
        f"Write the fenced block below, without its fence lines, to a file named `{Path(relative).name}`, "
        f"then use that file wherever the skill names `{relative}`.\n\n"
        f"{fence}{language(Path(relative), text)}\n{body}{fence}\n"
    )


def needs_wrapping(path):
    if path.suffix.lower() not in ALLOWED_SUFFIXES:
        return True
    if path.suffix.lower() in IMAGE_SUFFIXES:
        return False
    return path.read_bytes().startswith(b"#!")


def bundled_note(wrapped):
    listed = ", ".join(f"`{name}` (in `{name}.md`)" for name in wrapped)
    return (
        "> **Bundled scripts.** This plugin copy of the skill ships its scripts as Markdown: "
        f"{listed}. Before you run or copy one, write the fenced code block of its `.md` file to a file with the "
        "script's own name (in a scratch folder when these instructions run it, at the destination when they copy "
        "it, made executable where they say so), and use that path wherever these instructions name the script.\n\n"
    )


def insert_note(text, note):
    """Put the note right after the YAML frontmatter, so the skill still starts with it."""
    match = re.match(r"---\n.*?\n---\n\n?", text, re.DOTALL)
    end = match.end() if match else 0
    return text[:end] + note + text[end:]


def relink(text, source_dir, skill_dir, wrapped):
    """Point Markdown links at a wrapped script's .md file."""
    def replace(match):
        target = match.group(2)
        path, _, anchor = target.partition("#")
        if "://" in path or not path:
            return match.group(0)
        resolved = (source_dir / unquote(path)).resolve()
        try:
            relative = resolved.relative_to(skill_dir.resolve()).as_posix()
        except ValueError:
            return match.group(0)
        if relative not in wrapped:
            return match.group(0)
        return match.group(1) + path + ".md" + ("#" + anchor if anchor else "") + match.group(3)
    return LINK.sub(replace, text)


def build_skill(source, destination):
    files = [p for p in sorted(source.rglob("*"))
             if p.is_file() and not any(part in DROPPED for part in p.relative_to(source).parts)]
    wrapped = [p.relative_to(source).as_posix() for p in files if needs_wrapping(p)]
    for path in files:
        relative = path.relative_to(source).as_posix()
        if relative in wrapped:
            target = destination / (relative + ".md")
            content = as_markdown(relative, path.read_text(encoding="utf-8"))
        elif path.suffix.lower() == ".md":
            target = destination / relative
            content = relink(path.read_text(encoding="utf-8"), path.parent, source, wrapped)
            if relative == "SKILL.md" and wrapped:
                content = insert_note(content, bundled_note(wrapped))
        else:
            target = destination / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")


def bucket_summary(bucket_dir):
    """The bucket README's heading and first paragraph."""
    lines = (bucket_dir / "README.md").read_text(encoding="utf-8").split("\n")
    title = lines[0].lstrip("# ").strip()
    paragraph = next(line.strip() for line in lines[1:] if line.strip() and not line.startswith("-"))
    return title, re.split(r"(?<=\.) ", paragraph)[0]


def build_readme(bucket_dir, skills):
    """The bucket README, with its skill links pointing into skills/ and only the shipped skills listed."""
    out = []
    for line in (bucket_dir / "README.md").read_text(encoding="utf-8").split("\n"):
        match = re.match(r"- \[([\w-]+)\]\(\./([\w-]+)/SKILL\.md\)", line)
        if match and match.group(2) not in skills:
            continue
        out.append(re.sub(r"\]\(\./([\w-]+)/SKILL\.md\)", r"](./skills/\1/SKILL.md)", line))
    return "\n".join(out)


def build(output):
    manifest = json.loads((REPOSITORY / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    buckets = {}
    for entry in manifest["skills"]:
        _, bucket, name = Path(entry).parts[-3:]
        buckets.setdefault(bucket, []).append(name)
    if output.exists():
        shutil.rmtree(output)
    for bucket, names in sorted(buckets.items()):
        bucket_dir = REPOSITORY / "skills" / bucket
        root = output / bucket
        names = sorted(names)
        for name in names:
            build_skill(bucket_dir / name, root / "skills" / name)
        title, paragraph = bucket_summary(bucket_dir)
        plugin = {
            "name": PREFIX + bucket,
            "version": manifest["version"],
            "description": f"{title} skills for agentic engineering: {paragraph[0].lower()}{paragraph[1:]}",
            "author": manifest["author"],
            "repository": manifest["repository"],
            "license": manifest["license"],
            "keywords": ["engineering", "skills", bucket],
        }
        (root / ".claude-plugin").mkdir(parents=True, exist_ok=True)
        (root / ".claude-plugin" / "plugin.json").write_text(json.dumps(plugin, indent=2) + "\n", encoding="utf-8")
        (root / "README.md").write_text(build_readme(bucket_dir, set(names)), encoding="utf-8")
        shutil.copyfile(REPOSITORY / "LICENSE", root / "LICENSE")


def marketplace_text(output):
    """.claude-plugin/marketplace.json, listing one entry per generated plugin."""
    path = REPOSITORY / ".claude-plugin" / "marketplace.json"
    marketplace = json.loads(path.read_text(encoding="utf-8"))
    entries = []
    for root in sorted(p for p in output.iterdir() if p.is_dir()):
        plugin = json.loads((root / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        entries.append({
            "name": plugin["name"],
            "source": f"./plugins/{root.name}",
            "description": plugin["description"],
            "category": "engineering",
            "keywords": plugin["keywords"],
        })
    marketplace["plugins"] = entries
    return json.dumps(marketplace, indent=2) + "\n"


def violations(output):
    """The plugin directory's file rules this script can check."""
    found = []
    for root in sorted(p for p in output.iterdir() if p.is_dir()):
        text_bytes = 0
        for path in sorted(root.rglob("*")):
            if not path.is_file():
                continue
            relative = path.relative_to(output).as_posix()
            suffix = path.suffix.lower()
            if path.name != "LICENSE" and suffix not in ALLOWED_SUFFIXES:
                found.append(f"{relative}: file type not accepted")
            if suffix in IMAGE_SUFFIXES:
                continue
            data = path.read_bytes()
            text_bytes += len(data)
            if data.startswith(b"#!"):
                found.append(f"{relative}: starts with #!")
            if b"\0" in data:
                found.append(f"{relative}: holds a NUL byte")
            try:
                data.decode("utf-8")
            except UnicodeDecodeError:
                found.append(f"{relative}: not UTF-8")
        if text_bytes > TEXT_LIMIT:
            found.append(f"{root.name}: {text_bytes} bytes of non-image files, over {TEXT_LIMIT}")
    return found


def same_tree(left, right):
    comparison = filecmp.dircmp(left, right)
    if comparison.left_only or comparison.right_only or comparison.funny_files:
        return False
    _, mismatch, errors = filecmp.cmpfiles(left, right, comparison.common_files, shallow=False)
    if mismatch or errors:
        return False
    return all(same_tree(left / name, right / name) for name in comparison.common_dirs)


def main():
    check = "--check" in sys.argv[1:]
    if check:
        with tempfile.TemporaryDirectory() as scratch:
            built = Path(scratch) / "plugins"
            build(built)
            problems = violations(built)
            if not OUTPUT.exists() or not same_tree(built, OUTPUT):
                problems.append("plugins/ is stale: run python3 scripts/build-plugins.py")
            marketplace = REPOSITORY / ".claude-plugin" / "marketplace.json"
            if marketplace.read_text(encoding="utf-8") != marketplace_text(built):
                problems.append(".claude-plugin/marketplace.json is stale: run python3 scripts/build-plugins.py")
    else:
        build(OUTPUT)
        (REPOSITORY / ".claude-plugin" / "marketplace.json").write_text(marketplace_text(OUTPUT), encoding="utf-8")
        problems = violations(OUTPUT)
    for problem in problems:
        print(f"ERROR: {problem}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
