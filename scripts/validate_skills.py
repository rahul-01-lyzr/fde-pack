#!/usr/bin/env python3
"""Validate all skills against the open Agent Skills (agentskills.io) standard."""

from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)#]+)")
MAX_NAME_LEN = 64
MAX_DESC_LEN = 1024
MAX_RECOMMENDED_LINES = 250


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("Missing opening YAML frontmatter '---'")
    end_idx = text.find("\n---\n", 4)
    if end_idx == -1:
        raise ValueError("Missing closing YAML frontmatter '---'")
    raw_yaml = text[4:end_idx]
    body = text[end_idx + 5 :]

    data: dict[str, str] = {}
    current_key: str | None = None
    multiline_lines: list[str] = []

    def flush() -> None:
        nonlocal current_key, multiline_lines
        if current_key is not None:
            data[current_key] = " ".join(
                line.strip() for line in multiline_lines if line.strip()
            )
            current_key = None
            multiline_lines = []

    for line in raw_yaml.splitlines():
        if not line.strip():
            continue
        if not line.startswith(" ") and ":" in line:
            flush()
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val in (">-", ">", "|-", "|"):
                current_key = key
                multiline_lines = []
            else:
                data[key] = val.strip('"').strip("'")
        elif current_key is not None:
            multiline_lines.append(line)
        else:
            raise ValueError(f"Unparseable frontmatter line: {line!r}")

    flush()
    return data, body


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir.name}: missing SKILL.md"]

    content = skill_md.read_text(encoding="utf-8")
    try:
        fm, body = parse_frontmatter(content)
    except ValueError as exc:
        return [f"{skill_dir.name}: {exc}"]

    name = fm.get("name", "")
    desc = fm.get("description", "")

    if not name:
        errors.append(f"{skill_dir.name}: frontmatter missing 'name'")
    else:
        if len(name) > MAX_NAME_LEN:
            errors.append(f"{skill_dir.name}: name exceeds {MAX_NAME_LEN} chars")
        if not NAME_RE.match(name):
            errors.append(f"{skill_dir.name}: invalid name format '{name}'")
        if name != skill_dir.name:
            errors.append(
                f"{skill_dir.name}: frontmatter name '{name}' != directory name '{skill_dir.name}'"
            )

    if not desc:
        errors.append(f"{skill_dir.name}: frontmatter missing 'description'")
    else:
        if len(desc) > MAX_DESC_LEN:
            errors.append(
                f"{skill_dir.name}: description length {len(desc)} > {MAX_DESC_LEN}"
            )
        if "use when" not in desc.lower():
            errors.append(
                f"{skill_dir.name}: description should explicitly include 'Use when ...' trigger guidance"
            )

    line_count = len(content.splitlines())
    if line_count > MAX_RECOMMENDED_LINES:
        errors.append(
            f"{skill_dir.name}: SKILL.md is {line_count} lines (recommended <= {MAX_RECOMMENDED_LINES} for lean progressive disclosure)"
        )

    for rel_link in LINK_RE.findall(body):
        target = (skill_dir / rel_link).resolve()
        if not target.exists():
            errors.append(f"{skill_dir.name}: broken relative link '{rel_link}'")

    # Verify every reference file in references/ is actually linked from SKILL.md
    refs_dir = skill_dir / "references"
    if refs_dir.is_dir():
        linked_names = {Path(link).name for link in LINK_RE.findall(body)}
        for ref_file in sorted(refs_dir.glob("*.md")):
            if ref_file.name not in linked_names:
                errors.append(
                    f"{skill_dir.name}: unreferenced file in references/: '{ref_file.name}'"
                )

    return errors


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    skills_root = repo_root / "skills"
    if not skills_root.is_dir():
        print(f"ERROR: skills directory not found at {skills_root}", file=sys.stderr)
        return 1

    skill_dirs = sorted(p for p in skills_root.iterdir() if p.is_dir())
    if not skill_dirs:
        print("ERROR: no skill directories found", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    for skill_dir in skill_dirs:
        errs = validate_skill(skill_dir)
        if errs:
            all_errors.extend(errs)
            print(f"[FAIL] {skill_dir.name}")
        else:
            lines = len((skill_dir / "SKILL.md").read_text(encoding="utf-8").splitlines())
            refs = len(list((skill_dir / "references").glob("*.md"))) if (skill_dir / "references").is_dir() else 0
            print(f"[PASS] {skill_dir.name} ({lines} lines, {refs} reference files)")

    if all_errors:
        print("\nValidation errors:", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"\nAll {len(skill_dirs)} skills passed agentskills.io & link validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
