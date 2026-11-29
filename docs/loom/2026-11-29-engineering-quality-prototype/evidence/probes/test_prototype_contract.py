"""Mechanical prototype checks; host invocation is verified separately."""
# concern: Changed obligations or matching edits to prototype and production standards must not pass as an isolated, byte-identical prototype.

import subprocess
import unittest
from pathlib import Path


EVIDENCE = Path(__file__).resolve().parents[1]
ROOT = EVIDENCE.parents[3]
STANDARDS = ("tests-standard.md", "code-design-standard.md", "docs-standard.md")
PROTOTYPE = EVIDENCE / "prototype" / "engineering-quality"


class PrototypeContract(unittest.TestCase):
    def test_three_identical_rules(self):
        self.assertTrue((PROTOTYPE / "SKILL.md").is_file())
        reference_dir = PROTOTYPE / "references"
        self.assertEqual({p.name for p in reference_dir.iterdir()}, set(STANDARDS))
        for name in STANDARDS:
            with self.subTest(standard=name):
                self.assertEqual(
                    (reference_dir / name).read_bytes(),
                    (ROOT / "loom-code" / "references" / name).read_bytes(),
                )

    def test_isolated_prototype(self):
        plugins = ("loom-code", "loom-design", "loom-workflow")
        base = subprocess.check_output(
            ["git", "merge-base", "HEAD", "main"], cwd=ROOT, text=True
        ).strip()
        for args in (
            ["diff", "--name-only", base, "--", *plugins],
            ["ls-files", "--others", "--exclude-standard", "--", *plugins],
        ):
            self.assertEqual(subprocess.check_output(["git", *args], cwd=ROOT), b"")


if __name__ == "__main__":
    unittest.main()
