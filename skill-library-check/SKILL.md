---
name: skill-library-check
description: >
  Validate the structure of any repo of AI skills: frontmatter, name matching the folder, duplicate names, broken
  links, changelogs and the README index. Trigger on "check the skills", "validate the library", "did I break
  anything", or after adding, renaming, deleting or moving a skill. Do NOT use to write a skill's content or to
  test its output; chief-of-ai-staff runs evals.
---

# Skill Library Check

## Steps

1. Run `python3 <this skill>/scripts/check_library.py <repo>`.
2. Fix every `BAD` line, showing the diff first. A `WARN` is a judgment call.
3. Run it again until it passes.

## What it checks

- Frontmatter exists, `name` equals the folder name, `description` is present.
- No two skills share a name.
- Relative Markdown links resolve.
- Every skill is named in `README.md`.
- `CHANGELOG.md` sits beside each skill (warning unless required).
- `SKILL.md` stays under 500 lines (warning).
- With `require_symlinks`, every skill is linked from `.claude/skills/`.
- With `inline_changelog`, a changelog inside `SKILL.md` is accepted.

Change the last three in `.ai-staff.json` at the repo root: `require_readme_listing`, `require_changelog`,
`max_skill_lines`.

## Output

One line per problem skill, what you fixed, and anything that needs the owner's call.
