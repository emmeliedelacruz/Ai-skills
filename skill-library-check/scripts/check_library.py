#!/usr/bin/env python3
"""Structure check for any repo of AI skills (folders containing SKILL.md).

Usage: python3 check_library.py [repo_root]
Optional settings come from <repo_root>/.ai-staff.json.
"""
import json, pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
cfg_file = root / ".ai-staff.json"
cfg = json.loads(cfg_file.read_text()) if cfg_file.is_file() else {}
max_lines = cfg.get("max_skill_lines", 500)
readme_file = root / "README.md"
readme = readme_file.read_text(errors="replace") if readme_file.is_file() else ""

skills = sorted(p for p in root.rglob("SKILL.md") if not {".git", "node_modules"} & set(p.relative_to(root).parts))
if not skills:
    sys.exit(f"No SKILL.md files under {root}")

seen, failures = {}, 0
for skill in skills:
    folder = skill.parent
    bad, warn = [], []
    text = skill.read_text(errors="replace").replace("\r\n", "\n")

    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not front:
        bad.append("no frontmatter")
    else:
        name = re.search(r"^name:\s*[\"']?([^\s\"']+)", front[1], re.M)
        if not name or name[1] != folder.name:
            bad.append(f"name '{name[1] if name else None}' does not match folder '{folder.name}'")
        if not re.search(r"^description:", front[1], re.M):
            bad.append("no description")

    if folder.name in seen:
        bad.append(f"duplicate skill name, also at {seen[folder.name]}")
    seen[folder.name] = folder.relative_to(root)

    for doc in folder.rglob("*.md"):
        if doc.name == "CHANGELOG.md":
            continue
        # Ignore fenced examples so sample links are not reported.
        body = re.sub(r"```.*?```", "", doc.read_text(errors="replace"), flags=re.S)
        links = re.findall(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)", body)
        links += re.findall(r"`((?:\.\./|references/|templates/)[\w\-./]+\.md)`", body)
        for link in sorted(set(links)):
            if "://" not in link and "<" not in link and not (doc.parent / link).is_file() and not (folder / link).is_file():
                bad.append(f"broken link in {doc.relative_to(folder)}: {link}")

    if cfg.get("require_symlinks"):
        link = root / ".claude" / "skills" / folder.name
        if ".claude" not in folder.parts and not (link.is_symlink() and link.resolve() == folder.resolve()):
            bad.append("not symlinked into .claude/skills")

    if not (folder / "CHANGELOG.md").is_file() and not cfg.get("inline_changelog"):
        (bad if cfg.get("require_changelog") else warn).append("no CHANGELOG.md")
    elif not cfg.get("inline_changelog") and re.search(r"^#+\s*changelog\s*$", text, re.I | re.M):
        warn.append("changelog also inside SKILL.md")
    if cfg.get("require_readme_listing", True) and folder.name not in readme:
        bad.append("not listed in README.md")
    if len(text.split("\n")) > max_lines:
        warn.append(f"over {max_lines} lines; move detail into references/")

    failures += bool(bad)
    notes = "; ".join(bad + [f"WARN {w}" for w in warn])
    print(f"{'BAD' if bad else 'OK '}  {str(folder.relative_to(root)):50} {notes}")

print(f"\n{len(skills)} skills: " + (f"{failures} need fixes" if failures else "all checks passed"))
sys.exit(1 if failures else 0)
