"""Tests for tests/tools/scan_transcript.py.

    python3 tests/unit/test_scan_transcript.py

Standard library only. These cover the line between a call that opens a
forbidden file and one that only names it in text the call writes, which is
what a letter's record does when it cites the deeper record as the source of
a fact.
"""
import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "tests" / "tools" / "scan_transcript.py"
spec = importlib.util.spec_from_file_location("scan_transcript", SCRIPT)
st = importlib.util.module_from_spec(spec)
spec.loader.exec_module(st)

FORBID = "master-resume.md"
# A line long enough to count as the forbidden file's own (MIN_LINE is 25).
OWN_LINE = "Co-wrote the school's 7th grade pacing guide in 2017, with Dana Ruiz."


def transcript(folder, agent, calls, results=()):
    """Write a fake agent transcript: tool calls, then tool results."""
    rows = []
    for i, (name, data) in enumerate(calls):
        rows.append({"type": "assistant", "timestamp": f"2026-11-30T00:00:{i:02d}Z",
                     "message": {"content": [
                         {"type": "tool_use", "id": f"t{i}", "name": name, "input": data}]}})
    for i, text in enumerate(results):
        rows.append({"type": "user", "message": {"content": [
            {"type": "tool_result", "tool_use_id": f"t{i}", "content": text}]}})
    path = Path(folder) / f"agent-{agent}.jsonl"
    path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    return path


class OpeningText(unittest.TestCase):
    def test_write_content_is_not_a_path(self):
        text = st.opening_text("Write", {"file_path": "record.md",
                                         "content": f"sourced to {FORBID}"})
        self.assertIn("record.md", text)
        self.assertNotIn(FORBID, text)

    def test_write_to_the_forbidden_file_still_counts(self):
        text = st.opening_text("Write", {"file_path": FORBID, "content": "anything"})
        self.assertIn(FORBID, text)

    def test_edit_strings_are_not_paths(self):
        text = st.opening_text("Edit", {"file_path": "record.md",
                                        "old_string": f"a {FORBID} b",
                                        "new_string": f"c {FORBID} d"})
        self.assertNotIn(FORBID, text)

    def test_read_path_counts(self):
        self.assertIn(FORBID, st.opening_text("Read", {"file_path": FORBID}))

    def test_heredoc_body_is_dropped_but_the_redirect_stays(self):
        cmd = f"cat >> record.md <<'EOF'\n- sourced to {FORBID}\nEOF"
        text = st.opening_text("Bash", {"command": cmd})
        self.assertIn("record.md", text)
        self.assertIn("<<'EOF'", text)
        self.assertNotIn(FORBID, text)

    def test_heredoc_redirect_to_the_forbidden_file_counts(self):
        cmd = f"cat >> {FORBID} <<'EOF'\nsomething\nEOF"
        self.assertIn(FORBID, st.opening_text("Bash", {"command": cmd}))

    def test_a_command_naming_the_file_outside_a_heredoc_counts(self):
        cmd = f"cat {FORBID} && echo done"
        self.assertIn(FORBID, st.opening_text("Bash", {"command": cmd}))

    def test_an_unterminated_heredoc_is_left_whole(self):
        # Nothing proves where the body ends, so stay conservative.
        cmd = f"cat >> record.md <<'EOF'\n- sourced to {FORBID}\n"
        self.assertIn(FORBID, st.opening_text("Bash", {"command": cmd}))

    def test_an_interpreter_heredoc_body_leaves_the_opening_text(self):
        # A body fed to a shell or an interpreter is code, so dropping it here
        # could hide a real read. scan() reports it as a citation instead of
        # passing it in silence, which the Scan tests below cover.
        cmd = f"sh <<'SH'\ncat {FORBID}\nSH"
        self.assertNotIn(FORBID, st.opening_text("Bash", {"command": cmd}))


def quiet_scan(*args, **kwargs):
    """scan() prints its listing; the suite doesn't need it."""
    with contextlib.redirect_stdout(io.StringIO()):
        return st.scan(*args, **kwargs)


class Scan(unittest.TestCase):
    def scan(self, calls, results=(), forbid=(FORBID,), run_folder=None):
        with tempfile.TemporaryDirectory() as folder:
            transcript(folder, "a1", calls, results)
            return quiet_scan(Path(folder), "a1", list(forbid), run_folder)

    def test_a_read_of_the_forbidden_file_fails(self):
        bad, _broad, _seen, cited = self.scan([("Read", {"file_path": FORBID})])
        self.assertEqual(bad, [FORBID])
        self.assertEqual(cited, [])

    def test_a_record_citing_the_file_is_a_citation_not_an_opening(self):
        bad, _broad, _seen, cited = self.scan(
            [("Write", {"file_path": "record.md", "content": f"sourced to {FORBID}"})])
        self.assertEqual(bad, [])
        self.assertEqual(cited, [f"Write cites {FORBID}"])

    def test_a_heredoc_citing_the_file_is_a_citation(self):
        cmd = f"cat >> record.md <<'EOF'\n- sourced to {FORBID}\nEOF"
        bad, _broad, _seen, cited = self.scan([("Bash", {"command": cmd})])
        self.assertEqual(bad, [])
        self.assertEqual(cited, [f"Bash cites {FORBID}"])

    def test_a_report_naming_the_file_is_neither(self):
        # Not a file-opening tool, so it never counted and still doesn't.
        bad, _broad, _seen, cited = self.scan(
            [("SubagentHandback", {"message": f"I never opened {FORBID}."})])
        self.assertEqual((bad, cited), ([], []))

    def test_the_forbidden_files_own_line_in_a_result_is_caught(self):
        with tempfile.TemporaryDirectory() as run:
            Path(run, FORBID).write_text(OWN_LINE + "\n", encoding="utf-8")
            Path(run, "resume.txt").write_text("Something else entirely.\n", encoding="utf-8")
            with tempfile.TemporaryDirectory() as folder:
                transcript(folder, "a1", [("Bash", {"command": "cat *.md"})],
                           [f"here it is: {OWN_LINE}"])
                lines = st.own_lines(Path(run), [FORBID])
                bad, broad, seen, cited = quiet_scan(
                    Path(folder), "a1", [FORBID], Path(run), lines)
        self.assertEqual(bad, [])
        self.assertTrue(broad, "cat *.md should read as broad")
        self.assertTrue(seen, "the file's own line in a result should be caught")

    def test_a_citation_does_not_hide_a_leak_in_the_same_run(self):
        with tempfile.TemporaryDirectory() as run:
            Path(run, FORBID).write_text(OWN_LINE + "\n", encoding="utf-8")
            Path(run, "resume.txt").write_text("Something else entirely.\n", encoding="utf-8")
            with tempfile.TemporaryDirectory() as folder:
                cmd = f"cat >> record.md <<'EOF'\n- sourced to {FORBID}\nEOF"
                transcript(folder, "a1", [("Bash", {"command": cmd})],
                           [f"leaked: {OWN_LINE}"])
                lines = st.own_lines(Path(run), [FORBID])
                _bad, _broad, seen, cited = quiet_scan(
                    Path(folder), "a1", [FORBID], Path(run), lines)
        self.assertTrue(cited, "the citation should still be reported")
        self.assertTrue(seen, "and the leaked line should still be caught")


if __name__ == "__main__":
    unittest.main()
