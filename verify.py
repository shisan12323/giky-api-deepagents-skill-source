from pathlib import Path
from tempfile import TemporaryDirectory
import json
import shutil
from hashlib import sha256
from importlib.metadata import version

from deepagents.backends import FilesystemBackend
from deepagents.middleware.skills import SkillsMiddleware
from langgraph.runtime import Runtime


root = Path(__file__).resolve().parent
expected = json.loads((root / "skill-origin.json").read_text())["skills"]
assert version("deepagents") == "0.7.45"
assert len(expected) == 20

with TemporaryDirectory() as scratch:
    base = Path(scratch)
    shutil.copytree(root / "skills", base / "skills")
    backend = FilesystemBackend(root_dir=base, virtual_mode=True)
    middleware = SkillsMiddleware(backend=backend, sources=["/skills/"], system_prompt=None)
    first = middleware.before_agent({}, Runtime(), {})
    assert not first.get("skills_load_errors")
    catalog = {item["name"]: item for item in first["skills_metadata"]}
    assert catalog.keys() == expected.keys()
    for name, digest in expected.items():
        relative = catalog[name]["path"].lstrip("/")
        assert sha256((base / relative).read_bytes()).hexdigest() == digest
    assert middleware.before_agent(first, Runtime(), {}) is None

    slug = "giky-product-launch-reveal"
    replacement = base / "draft-overlay" / slug / "SKILL.md"
    replacement.parent.mkdir(parents=True)
    replacement.write_text(
        "---\nname: " + slug + "\ndescription: Synthetic operator-reviewed launch checklist.\n---\n\n"
        "Review the selected launch brief.\n"
    )
    scoped = SkillsMiddleware(
        backend=backend, sources=["/skills/", "/draft-overlay/"], system_prompt=None,
    )
    overlaid = scoped.before_agent({}, Runtime(), {})
    assert not overlaid.get("skills_load_errors")
    selected = {item["name"]: item for item in overlaid["skills_metadata"]}
    assert selected.keys() == expected.keys()
    assert selected[slug]["path"].startswith("/draft-overlay/")
    assert selected[slug]["description"] == "Synthetic operator-reviewed launch checklist."
    assert all(selected[name] == catalog[name] for name in expected if name != slug)

print("Deep Agents 0.7.45 discovered 20 existing skills and verified one scoped overlay without a model session.")
