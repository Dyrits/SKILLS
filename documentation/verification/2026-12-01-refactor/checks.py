"""Static checks for the refactor skill: relative links resolve, no em-dashes, and the name matches the folder. Usage: python3 -I checks.py REPOSITORY"""
import os
import re
import sys

root = sys.argv[1]
skill = os.path.join(root, "skills/upkeep/refactor")
files = [os.path.join(skill, "SKILL.md"), os.path.join(root, "documentation/skills/upkeep/refactor.md")]
failures = 0
for path in files:
    text = open(path).read()
    for target in re.findall(r"\]\(([^)#\s]+)", text):
        if not target.startswith("http") and not os.path.exists(os.path.join(os.path.dirname(path), target)):
            print("BROKEN LINK", os.path.relpath(path, root), "->", target)
            failures += 1
    if "—" in text:
        print("EM-DASH", os.path.relpath(path, root), text.count("—"))
        failures += 1
name = re.search(r"^name: (.+)$", open(files[0]).read(), re.M)
if not name or name.group(1) != os.path.basename(skill):
    print("NAME MISMATCH")
    failures += 1
print("links, em-dashes, name:", "FAIL" if failures else "PASS")
sys.exit(1 if failures else 0)
