#!/usr/bin/env python3
"""Validate ARTEX Skill Hub manifest and SKILL.md frontmatter."""
import hashlib, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
errors = []
manifest = json.load(open(os.path.join(ROOT, "skills.json"), encoding="utf-8"))
by_id = {x["id"]: x for x in manifest.get("skills", [])}
dirs = sorted(d for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d)))
if set(dirs) != set(by_id):
    errors.append("skills.json ids differ from skills/ directories")
for d in dirs:
    p = os.path.join(SKILLS, d, "SKILL.md")
    if not os.path.isfile(p):
        errors.append(f"{d}: missing SKILL.md"); continue
    raw = open(p, "rb").read()
    text = raw.decode("utf-8", "replace")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        errors.append(f"{d}: missing frontmatter"); continue
    fm = m.group(1)
    def field(k):
        mm = re.search(r"^" + re.escape(k) + r":\s*(.+)$", fm, re.M)
        return mm.group(1).strip().strip('"\'') if mm else ""
    if field("name") != d:
        errors.append(f"{d}: name mismatch")
    if not field("description"):
        errors.append(f"{d}: missing description")
    item = by_id.get(d, {})
    if not item.get("license"):
        errors.append(f"{d}: missing manifest license field")
    if item.get("sha256") != hashlib.sha256(raw).hexdigest():
        errors.append(f"{d}: sha256 mismatch")
if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"validated {len(dirs)} skills")
