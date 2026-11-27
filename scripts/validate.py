from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
expected = set(range(10))
folders = sorted(p for p in root.iterdir() if p.is_dir() and re.match(r"^\d\d-", p.name))
assert {int(p.name[:2]) for p in folders} == expected and len(folders) == 10, "Catálogo incompleto"
for folder in folders:
    s = (folder / "SKILL.md").read_text(encoding="utf-8")
    assert s.startswith("---\n") and s.count("---\n") >= 2
    assert f"name: {folder.name}\n" in s
    assert re.fullmatch(r"[a-z0-9-]{1,64}", folder.name)
    assert re.search(r"^description: .+", s, re.M)
    assert re.search(r'^  version: "\d+\.\d+\.\d+"$', s, re.M)
    for rel in ("references/README.md", "examples/acceptance.md"):
        assert (folder / rel).stat().st_size > 80, rel
    assert f"({folder.name}/SKILL.md)" in (root / "README.md").read_text(encoding="utf-8")
print(f"OK: {len(folders)} skills, metadados, referências, exemplos e links do catálogo.")
