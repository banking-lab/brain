"""Check local note links and agent entry points using the Python standard library."""
from pathlib import Path
import re
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
notes = {}
errors = []
for file in root.rglob("*.md"):
    if any(part in {".git", ".obsidian", ".trash"} for part in file.relative_to(root).parts):
        continue
    key = file.stem
    if file.name == "SKILL.md" and file.parent.parent == root / ".agents/skills":
        key = file.relative_to(root).as_posix()
        header = file.read_text().split("---", 2)
        if (len(header) != 3 or header[0] or
                f"name: {file.parent.name}" not in header[1].splitlines() or
                not re.search(r"^description: \S", header[1], re.M) or not header[-1].strip()):
            errors.append(f"{key}: invalid skill header or empty body")
    if key in notes:
        errors.append(f"Duplicate note name: {file.stem}")
    notes[key] = file

for name in ("README", "AGENTS", "START"):
    if notes.get(name) != root / (name + ".md"):
        errors.append(f"Missing root note: {name}")
for file in notes.values():
    text = file.read_text(encoding="utf-8")
    for link in re.findall(r"\[\[([^\]]+)\]\]", text):
        name = link.split("|")[0].split("#")[0]
        if name and name not in notes:
            errors.append(f"{file.name}: missing note {name}")
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if link.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = (file.parent / unquote(link.split("#")[0])).resolve()
        if root not in target.parents or not target.is_file():
            errors.append(f"{file.name}: invalid path {link}")

# The owner answers by number, so one number must never mean two questions.
asked = {}
choices = root / "07-Decisions/Owner-Choices.md"
section = ""
for number, line in enumerate(choices.read_text(encoding="utf-8").splitlines() if choices.is_file() else (), 1):
    section = line.strip() if line.startswith("## ") else section
    match = re.match(r"\s*(?:\|\s*|- )[*`]*([A-Z]?[0-9]+|[A-Z])[*`]*(?:\s*\||\.\s)", line)
    # A question that was put to the owner stands there a second time, with the date.
    if section == "## Asked and waiting":
        continue
    if match and match[1] in asked:
        errors.append(f"Owner-Choices.md: question {match[1]} stands in lines {asked[match[1]]} and {number}. "
                      "Give the newer one a free number from `shift_left.py ids choice`")
    elif match:
        asked[match[1]] = number

for name in ("CLAUDE.md", "GEMINI.md"):
    file = root / name
    if not file.exists() or file.read_text().strip() != "@AGENTS.md":
        errors.append(f"{name} should only import AGENTS.md")
copilot = root / ".github/copilot-instructions.md"
if not copilot.exists() or "(../AGENTS.md)" not in copilot.read_text():
    errors.append("Missing Copilot pointer to AGENTS.md")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Verified local note links and agent pointers across {len(notes)} Markdown files.")
