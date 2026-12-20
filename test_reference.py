import hashlib
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import unittest


class Reference(unittest.TestCase):
    def test_workspace(self):
        import tomllib
        self.assertFalse(tomllib.loads(Path("agent.toml").read_text())["template"]["enabled"])
        for entry in ("AGENTS.md", "CLAUDE.md", "KIMI.md"):
            self.assertTrue(Path(entry).is_file(), entry)
            for rule in ("workflow", "kanban", "project"):
                name = f".agents/rules/{rule}.md"
                self.assertIn(name, Path(entry).read_text())
                self.assertTrue(Path(name).read_text().strip())
        for name in ("workflow", "kanban"):
            skill = Path(f".agents/skills/{name}/SKILL.md").read_text()
            self.assertTrue(skill.startswith(f"---\nname: {name}\ndescription: "))
            self.assertIn("\n---\n", skill)

    def test_candidate(self):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "candidate.tar"
            result = subprocess.run([sys.executable, "reference.py", "--package", out])
            self.assertEqual(result.returncode, 0)
            with tarfile.open(out) as archive:
                self.assertCountEqual(archive.getnames(), [
                    "agent.toml", "AGENTS.md", "CLAUDE.md", "KIMI.md",
                    ".agents/rules/workflow.md", ".agents/rules/kanban.md",
                    ".agents/rules/project.md", ".agents/skills/kanban/SKILL.md",
                    ".agents/skills/workflow/SKILL.md",
                ])
                for item in archive:
                    self.assertTrue(item.isfile())
                    self.assertEqual(archive.extractfile(item).read(), Path(item.name).read_bytes())

    def test_release(self):
        from reference import validate
        a, b = [hashlib.sha256(data).hexdigest() for data in (b"mac", b"linux")]
        config = {"workspace": {"version": "0.1.0"}, "engine": {"version": "0.1.0",
                  "sha256_darwin_arm64": a, "sha256_linux_x86_64": b}}
        validate(config, release=True)
        for key in ("sha256_darwin_arm64", "sha256_linux_x86_64"):
            for value in ("UNRELEASED", "x"*64, a[:-1], None):
                engine = dict(config["engine"])
                if value is None:
                    del engine[key]
                else:
                    engine[key] = value
                with self.assertRaises(ValueError):
                    validate(dict(config, engine=engine), release=True)
