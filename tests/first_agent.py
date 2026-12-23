"""Check the first-agent routes without depending on live docs deployment."""

import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skill = (root / "skills/veryfront/SKILL.md").read_text(encoding="utf-8")
for page in ("agent-setup", "start/first-agent", "help/errors"):
    url = f"https://veryfront.com/docs/{page}.md"
    assert url in skill, f"Missing first-agent route: {url}"

for flag in ("--cloud", "--no-cloud"):
    assert f"`{flag}`" in skill, f"Missing explicit model choice: {flag}"

verification = skill.partition("## Rules")[2]
for marker in ("calculator", "RunFinished", "RunError"):
    assert marker in verification, f"Missing headless verification guidance: {marker}"

version = re.search(r'^  version: "([^"]+)"$', skill, re.MULTILINE)
assert version, "Missing skill version"
for client in ("claude", "codex", "cursor"):
    manifest = root / f".{client}-plugin/plugin.json"
    plugin = json.loads(manifest.read_text(encoding="utf-8"))
    assert plugin["version"] == version[1], f"{client} plugin and skill versions differ"
