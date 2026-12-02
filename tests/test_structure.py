"""Validate the installable skill and the inputs for manual evaluation."""

import json
from pathlib import Path
import re
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "humanwrite"
FIXTURES = ROOT / "tests" / "fixtures"
MARKDOWN_LINK = re.compile(r"\[[^\]\n]+\]\(([^\s)]+)\)")


class SkillStructureTests(unittest.TestCase):
    def setUp(self):
        source = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        opening, frontmatter, self.body = source.split("---\n", 2)
        self.assertEqual(opening, "")
        self.metadata = yaml.safe_load(frontmatter)

    def test_metadata(self):
        name = self.metadata["name"]
        self.assertEqual(name, SKILL.name)
        self.assertLessEqual(len(name), 64)
        self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
        description = self.metadata["description"]
        self.assertIsInstance(description, str)
        self.assertTrue(description.strip())
        self.assertLessEqual(len(description), 1024)
        self.assertEqual(self.metadata["license"], "MIT")
        self.assertRegex(self.metadata["metadata"]["version"], r"^\d+\.\d+\.\d+(?:-dev)?$")
        self.assertTrue(self.body.strip())
        self.assertLess(len(self.body.splitlines()), 500)

    def test_runtime_is_self_contained(self):
        references = set((SKILL / "references").glob("*.md"))
        self.assertTrue(references)
        expected_files = references | {SKILL / "SKILL.md", SKILL / "LICENSE"}
        self.assertEqual({path for path in SKILL.rglob("*") if path.is_file()}, expected_files)
        self.assertEqual((SKILL / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())
        for path in SKILL.rglob("*"):
            self.assertFalse(path.is_symlink(), path)
        for document in references | {SKILL / "SKILL.md"}:
            body = document.read_text(encoding="utf-8")
            self.assertTrue(body.strip(), document)
            for target in MARKDOWN_LINK.findall(body):
                destination = (document.parent / target).resolve()
                self.assertTrue(destination.is_relative_to(SKILL), target)
                self.assertTrue(destination.is_file(), target)
        self.assertEqual(
            {(SKILL / target).resolve() for target in MARKDOWN_LINK.findall(self.body)},
            references,
        )


class EvaluationFixtureTests(unittest.TestCase):
    def load_cases(self, filename):
        cases = json.loads((FIXTURES / filename).read_text(encoding="utf-8"))
        self.assertTrue(cases)
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        return cases

    def test_activation_cases(self):
        cases = self.load_cases("activation.json")
        self.assertEqual({case["activate"] for case in cases}, {True, False})
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["prompt"].strip())
                self.assertIsInstance(case["activate"], bool)
                if case["activate"]:
                    self.assertIn(case["mode"], {"auto", "light", "balanced", "deep", "analyze", "verify"})
                    routing = case["references"]
                    self.assertEqual(set(routing), {"required", "optional"})
                    self.assertTrue(all(isinstance(group, list) for group in routing.values()))
                    references = routing["required"] + routing["optional"]
                    self.assertEqual(len(references), len(set(references)))
                    for reference in references:
                        self.assertEqual(reference, Path(reference).name)
                        self.assertTrue((SKILL / "references" / reference).is_file())
                else:
                    self.assertNotIn("mode", case)
                    self.assertNotIn("references", case)
                if "outcome" in case:
                    self.assertTrue(case["outcome"].strip())

    def test_integrity_cases(self):
        cases = self.load_cases("integrity.json")
        self.assertEqual({case["language"] for case in cases}, {"ru", "en", "mixed"})
        self.assertEqual({case["check"] for case in cases}, {"surface", "semantic"})
        for case in cases:
            with self.subTest(case=case["id"]):
                for key in ("original", "candidate", "expected"):
                    self.assertTrue(case[key].strip())


if __name__ == "__main__":
    unittest.main()
