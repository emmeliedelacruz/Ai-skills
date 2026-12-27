#!/usr/bin/env python3
"""Run every evals/<skill>/check.py in a repo and report skills with no evals.

Usage: python3 run_evals.py [repo_root]
"""
import pathlib, subprocess, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
skills = sorted({p.parent.name for p in root.rglob("SKILL.md") if not {".git", "node_modules"} & set(p.parts)})
checks = sorted(root.glob("evals/*/check.py"))
failed = 0

print("| skill | result |\n|---|---|")
for check in checks:
    try:
        run = subprocess.run([sys.executable, check.name], cwd=check.parent, capture_output=True, text=True, timeout=300)
        ok, out = run.returncode == 0, run.stdout + run.stderr
    except subprocess.TimeoutExpired:
        ok, out = False, "timed out after 300s"
    failed += not ok
    print(f"| {check.parent.name} | {'PASS' if ok else 'FAIL'} |")
    if not ok:
        print(out.strip()[-2000:], file=sys.stderr)

missing = [s for s in skills if s not in {c.parent.name for c in checks}]
print(f"\n{len(checks)} evals run, {failed} failed.")
print(f"Skills with no evals ({len(missing)}): {', '.join(missing) or 'none'}")
sys.exit(1 if failed else 0)
