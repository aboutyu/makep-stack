#!/usr/bin/env python3
"""Validate the shared plugin package without installing or calling a model."""

import json
import re
from pathlib import Path


def validate(root):
    plugin = root / "plugins/makep"
    manifests = [
        json.loads((plugin / path).read_text(encoding="utf-8"))
        for path in ("plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json")
    ]
    identity = (manifests[0]["name"], manifests[0]["version"])
    assert identity[0] == "makep"
    assert re.fullmatch(r"\d+\.\d+\.\d+", identity[1]), identity
    assert all((m["name"], m["version"]) == identity for m in manifests)
    assert manifests[2]["skills"] == "./skills/"

    for file in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
        catalog = json.loads((root / file).read_text(encoding="utf-8"))
        assert catalog["name"] == "makep-stack"
        entry, = catalog["plugins"]
        assert entry["name"] == identity[0]
        source = entry["source"]
        path = source if isinstance(source, str) else source["path"]
        assert path.startswith("./") and (root / path).resolve() == plugin.resolve()
        if "version" in entry:
            assert entry["version"] == identity[1]
        if "metadata" in catalog:
            assert catalog["metadata"]["version"] == identity[1]
        if isinstance(source, dict):
            assert source["source"] == "local"
            assert entry["policy"]["installation"] == "AVAILABLE"
            assert entry["policy"]["authentication"] == "ON_INSTALL"
            assert entry["category"] == "Productivity"

    skills = list((plugin / "skills").glob("*/SKILL.md"))
    assert {"run", "investigate", "bugfix", "feature", "refactor", "perf", "evals"} <= {
        skill.parent.name for skill in skills
    }
    for skill in skills:
        content = skill.read_text(encoding="utf-8")
        frontmatter = re.match(r"\A---\n(.*?)\n---\n", content, re.S)
        assert frontmatter, skill
        fields = dict(re.findall(r"^(\w+):\s*(.+)$", frontmatter[1], re.M))
        assert fields["name"] == skill.parent.name, skill
        assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", fields["name"]), skill
        assert fields.get("description") and fields.get("license") == "MIT", skill

    for file in plugin.rglob("*"):
        assert not file.is_symlink(), file
        if file.suffix != ".md":
            continue
        text = file.read_text(encoding="utf-8")
        assert "/Users/" not in text and "ai_paper_work/" not in text, file
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if "://" in link or link.startswith("#"):
                continue
            target = (file.parent / link.split("#", 1)[0]).resolve()
            assert target.is_relative_to(plugin.resolve()), (file, link)
            assert target.is_file(), (file, link)
    assert (root / "LICENSE").read_bytes() == (plugin / "LICENSE").read_bytes()
    assert "Lauren Tan" in (plugin / "LICENSE.pstack").read_text(encoding="utf-8")
    print(f"PASS: makep {identity[1]}, {len(skills)} skills, manifests, catalogs, links and licenses")


if __name__ == "__main__":
    validate(Path(__file__).resolve().parents[1])
