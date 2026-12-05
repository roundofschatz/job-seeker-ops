"""The plugin's copy of plainspeak-writer still fits what the plugin's own skills
and scripts expect of it.

    python tests/unit/test_writer_fits.py

The daily update job (.github/workflows/update-writer.yml) takes a new
plainspeak-writer release only when every unit test passes, so these tests are
what stops a release that would break the cover letter or the positioning
check. test_check_letter.py and test_check_positioning.py already run the real
checker on their examples. These cover the rest: the steps and files the cover
letter skill names, the checker's options, and the letter floor the script
keeps in step with plainspeak-writer's letter guide.
"""
import re
import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
WRITER = REPO / "skills" / "plainspeak-writer"
COVER = REPO / "skills" / "cover-letter"


class WriterFits(unittest.TestCase):
    def test_the_steps_the_cover_letter_cites_are_there(self):
        cited = set(re.findall(r"its Step (\d+)", (COVER / "SKILL.md").read_text(encoding="utf-8")))
        self.assertTrue(cited, "the cover letter skill cites no plainspeak-writer step")
        writer = (WRITER / "SKILL.md").read_text(encoding="utf-8")
        for n in sorted(cited):
            with self.subTest(step=n):
                self.assertRegex(writer, rf"(?m)^## Step {n}: ")

    def test_the_files_the_plugin_names_are_there(self):
        for rel in ("references/voice.md", "references/formats/letter.md", "references/tells.md",
                    "references/full-check.md", "scripts/check_voice.py"):
            with self.subTest(rel):
                self.assertTrue((WRITER / rel).is_file())

    def test_the_checker_takes_the_options_the_scripts_pass(self):
        proc = subprocess.run([sys.executable, str(WRITER / "scripts" / "check_voice.py"), "--help"],
                              capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        for word in ("--surface", "--keep", "--sample", "letter", "blurb"):
            with self.subTest(word):
                self.assertIn(word, proc.stdout)

    def test_the_letter_floor_matches_the_letter_guide(self):
        guide = (WRITER / "references" / "formats" / "letter.md").read_text(encoding="utf-8")
        floor = re.search(r"one under (\d+) fails", guide)
        self.assertTrue(floor, "letter.md no longer states the floor as 'one under N fails'")
        script = (COVER / "scripts" / "check_letter.py").read_text(encoding="utf-8")
        mine = re.search(r"(?m)^FLOOR = (\d+)", script)
        self.assertEqual(mine.group(1), floor.group(1),
                         "check_letter.py's FLOOR no longer matches plainspeak-writer's letter guide")


if __name__ == "__main__":
    unittest.main()
