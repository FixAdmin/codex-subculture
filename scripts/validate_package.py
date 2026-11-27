"""Structural validation only; behavioral claims require separate execution evidence."""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMMON = ("mission-state.md", "verification.md", "focused-rework.md", "ui-design-contract.md")


def validate(name: str) -> None:
    directory = ROOT / "skills" / name
    main = (directory / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---(?:\n|$)", main, re.S)
    assert match, "Missing frontmatter"
    metadata = dict(re.findall(r"(?m)^([a-z_-]+):\s*(.+)$", match.group(1)))
    assert metadata.get("name") == name, "Wrong skill name"
    assert metadata.get("description"), "Missing description"
    assert "PROTOCOL_VERSION: 2" in main, "Missing protocol identity"
    for rel in ("references/implementation-brief.md", "scripts/lint_contract.py",
                "agents/openai.yaml", *(f"references/{ref}" for ref in COMMON)):
        assert (directory / rel).is_file(), f"Missing resource: {rel}"
    assert "$" + name in (directory / "agents/openai.yaml").read_text(encoding="utf-8")
    for path in directory.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
            if re.match(r"[a-z][a-z0-9+.-]*:|#", target, re.I):
                continue
            relative = target.split("#", 1)[0]
            assert (path.parent / relative).is_file(), f"Broken link: {path}: {target}"
    peer = ROOT / "skills" / ("subculture-bridge" if name == "subculture" else "subculture")
    for rel in (*(f"references/{ref}" for ref in COMMON), "scripts/lint_contract.py"):
        assert (directory / rel).read_bytes() == (peer / rel).read_bytes(), f"Shared policy drift: {rel}"
    print(f"OK: {name} structure, local links, UI metadata and shared-policy parity")
