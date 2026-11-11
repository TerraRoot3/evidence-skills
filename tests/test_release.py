import json
from pathlib import Path
import re
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest

from evidence_skills.__main__ import protocol, read
from evidence_skills.install import install
from evidence_skills.report import audit
from evidence_skills.sources import CASE, raw_data

ROOT = Path(__file__).resolve().parents[1]
REF = CASE / "reference"


class ReleaseTests(unittest.TestCase):
    def test_four_readmes_put_the_product_before_images_and_install(self):
        readmes = sorted(ROOT.glob("README*.md"))
        self.assertEqual(len(readmes), 4)
        expected = {p.relative_to(ROOT).as_posix() for p in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertEqual(len(expected), 19)
        for path in readmes:
            with self.subTest(path=path):
                content = path.read_text(encoding="utf-8")
                cta = "https://rigormed.com/?utm_source=github&utm_medium=readme&utm_campaign=evidence_skills"
                self.assertIn(cta, content.splitlines()[4])
                self.assertLess(content.index(cta), content.index("assets/rigormed-homepage.png"))
                self.assertLess(content.index(cta), content.index("git clone"))
                linked = set(re.findall(r"\((skills/[^)]+/SKILL\.md)\)", content))
                self.assertEqual(expected, linked)
                for link in re.findall(r"\]\(([^)]+)\)", content):
                    if "://" not in link:
                        self.assertTrue((ROOT / link.split("#", 1)[0]).is_file(), link)
                for asset in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", content):
                    self.assertTrue(asset.startswith("assets/"), asset)

    def test_installed_skill_keeps_license_and_refuses_overwrite(self):
        with TemporaryDirectory() as path:
            project = Path(path)
            for skill in sorted((ROOT / "skills").iterdir()):
                name = skill.name
                target = install(name, project)
                self.assertEqual((target / "SKILL.md").read_bytes(), (skill / "SKILL.md").read_bytes())
                self.assertEqual((target / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())
                with self.assertRaises(FileExistsError):
                    install(name, project)
            with self.assertRaises(ValueError):
                install("../README.md", project)

    def test_rejects_tampered_cdc_component(self):
        with TemporaryDirectory() as path:
            raw = Path(path)
            manifest = json.loads((CASE / "sources.json").read_text())
            (raw / manifest["files"][0]["filename"]).write_bytes(b"unexpected data")
            with self.assertRaisesRegex(ValueError, "frozen source"):
                raw_data(raw)

    def test_reference_audit_and_tamper_detection(self):
        results = read(REF / "analysis.json")
        evidence = read(REF / "evidence.json")
        self.assertEqual(audit(REF, results, evidence, protocol())["status"], "pass")
        with TemporaryDirectory() as path:
            target = Path(path) / "output"
            copytree(REF, target)
            manuscript = target / "manuscript.md"
            manuscript.write_text(manuscript.read_text() + "\nModified results.\n")
            with self.assertRaisesRegex(ValueError, "manuscript.md"):
                audit(target, results, evidence, protocol())

    def test_independent_fit_matches_both_periods(self):
        results = read(REF / "analysis.json")
        crosscheck = read(REF / "independent-analysis.json")
        self.assertEqual(set(results), set(crosscheck))
        for cycle, checks in crosscheck.items():
            reference = results[cycle]["primary"]["uncontrolled_among_treated"]["difference"]
            self.assertTrue(checks["counts_exact_match"])
            self.assertAlmostEqual(checks["primary_point_pp"], 100 * reference["estimate"], places=5)
            self.assertLess(checks["se_relative_difference"], 0.15)
