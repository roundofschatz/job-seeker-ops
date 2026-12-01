# Test 15: the plugin's own files

Run on October 01, 2026 in the build session, with plainspeak-writer's checker 3.0 from the repository copy (1.3.1).

## Checker results

| File | Surface | HARD hits | Reason they stay |
|---|---|---|---|
| `CHANGELOG.md` | general | None | |
| `README.md` | general | None | |
| `agents/submission-reviewer.md` | general | L61: [P05 conference-speak] "world-class" | Quoted example of a label a reader can't check |
| `skills/submission-review/SKILL.md` | general | None | |
| `tests/RUN-TESTS.md` | general | None | |
| `tests/keys/a-clean.md` | general | None | |
| `tests/keys/a-seeded.md` | general | L7: [R01 em dash] "—"; L8: [R02 negative corollary] "Not just X but Y / " | Quoted examples: the key quotes the planted flaws |
| `tests/keys/b-letter.md` | general | None | |
| `tests/keys/c-letter.md` | general | None | |
| `tests/keys/d-outreach.md` | general | None | |
| `tests/writers/README.md` | general | None | |
| `tests/writers/a-quintero/letter-clean.txt` | letter | None | |
| `tests/writers/a-quintero/letter-seeded.txt` | letter | L5: [R01 em dash] "—"; L5: [R02 negative corollary] "wasn't just" | Planted flaws: this test piece exists to hold them |
| `tests/writers/a-quintero/posting.txt` | general | None | |
| `tests/writers/a-quintero/resume.txt` | general | None | |
| `tests/writers/b-okafor/career-record.md` | general | None | |
| `tests/writers/b-okafor/letter.txt` | letter | None | |
| `tests/writers/b-okafor/positioning-notes.md` | general | None | |
| `tests/writers/b-okafor/posting.txt` | general | None | |
| `tests/writers/b-okafor/resume.txt` | general | None | |
| `tests/writers/c-abernathy/letter.txt` | letter | None | |
| `tests/writers/d-ferreira/outreach-note.txt` | letter | None | |

Posting and resume test pieces were checked on the general surface. They hold the made-up writers' own words and aren't held to the voice rules.

## Nothing personal

A search of every file for the owner's name, employers, clients, private system names and terms found nothing. The only account name is the GitHub handle in `plugin.json`, as the author and the repository address.

## Changes logged

`CHANGELOG.md` lists every file added in 0.1.0 and each departure from the spec with its reason.

## Result

Pass.

## Re-run for 0.1.1 with plainspeak-writer 1.4

- Date: 2026-10-01. Checker: plainspeak-writer 1.4, `--surface general`, run on README.md, CHANGELOG.md, the reviewer, the skill, RUN-TESTS.md, every key, the writers' README and the evidence files written by the build.
- No HARD hits anywhere. 1.4 skips words in quotation marks, so the quoted examples that tripped 1.3.1 no longer count. One key's flaw label went into quotation marks for the same reason.
- The warnings left are list-of-three rate warnings and short-sentence warnings on lists, tables and changelog lines. Each list names specific things, so they're cleared.

**Result: Pass**

## Re-run for 0.11.1 with plainspeak-writer 1.11.1

- Date: 2026-11-30. Product: Claude Code 2.1.301 in the Code tab, on the owner's own computer. Checker: the plugin's own plainspeak-writer 1.11.1, run from `skills/plainspeak-writer/scripts/check_voice.py`.
- Scope: every tracked file except the two bundled skills, `tests/evidence/`, `LICENSE`, and the `.docx`, `.html` and `.json` files. 102 files. The bundled copies of plainspeak-writer and resume-ops keep their own changelogs and their own tests in their own repositories, as `bundled.json` says, so they are checked there.
- Surface: `letter` for the letter and note pieces, `general` for everything else, as in the first run.
- This is the first re-run since 1.11.0 added 14 blocks and 15 warnings, so some older lines meet rules that didn't exist when they were written.

### Files with HARD hits

| File | Hits | Reason they stay, or don't |
|---|---|---|
| `tests/writers/a-quintero/letter-seeded.txt` | L5 R01 em dash, L5 R02 "wasn't just" | Planted flaws. This piece exists to hold them, and `tests/keys/a-seeded.md` grades test 7 on the reviewer finding them. |
| `tests/letters/f-haddad/note-to-families.txt` | L5 R01 em dash, L7 R02 "is not just" | Planted. These are the two sentences test 13 requires `check_letter.py --sample` to set aside, and the cl-f1 run set aside exactly these. |
| `tests/writers/i-reyes/career-intake-answers-danielle-reyes.md` | 56 R01 hits, all `--` | Not prose. Every hit is the `--` inside an HTML comment marker, `<!-- id: ... -->`, which is the intake workbook's own structure for naming a question. |
| `tests/intake/answers-okoye.md` | 12 R01 hits, all `--` | The same workbook markers. |
| `skills/career-intake/scripts/check_record.py` | L94, L116, L170 R01 | Not prose. Python code: a subtraction (`words[i - 1]`), a subtraction (`len(...) - len(...)`), and the `--` inside the HTML comment pattern the script matches on. Scripts were not in the first run's scope, and the checker reads their operators as dashes. |
| `CHANGELOG.md` | S04 colon reveal, three times. **Rewritten since; see below.** | **Not excused.** Three changelog bullets used a colon to announce a count or a result. S04 is one of the blocks 1.11.0 added, so these older lines were written before the rule existed. They are the plugin's own prose, not quoted material. They sat at L183, L193 and L346 as of the run that found them; the run reported L177, L187 and L340, before this session's own changelog entry was added above them. |

Everything else is clean: no HARD hits in `README.md`, `CLAUDE.md`, `agents/submission-reviewer.md`, any `SKILL.md` or reference under `skills/candidate-positioning/`, `skills/career-intake/`, `skills/cover-letter/` or `skills/submission-review/`, any `tests/RUN-TESTS*.md`, `tests/RESULTS.md`, any key, any other writer or letter piece, `tests/tools/*.py` or `tests/unit/*.py`.

The warnings left across the set are the same kinds the earlier runs cleared: list-of-three rates, short lines in tables and changelog entries, and headings that hold job titles. Each list names specific things.

### The three changelog lines, rewritten

The owner read the finding and asked for the rewrite, so these lines are no longer left as they were. Each one keeps every fact it carried and drops the colon that announced it.

Before:

```text
- `tests/unit/test_career_intake.py` and the made-up candidate in `tests/intake/`: 17 tests.
- plainspeak-writer's check on every new file and the README: no hard fails. The warnings left are lists of sections in the format page and one-line questions, which is the questions' shape.
- The workflow file with actionlint 1.7.12: no errors.
```

After:

```text
- `tests/unit/test_career_intake.py` and the made-up candidate in `tests/intake/`. The file runs 17 tests against that candidate.
- plainspeak-writer's check ran on every new file and the README, with no hard fails. The warnings left are lists of sections in the format page and one-line questions, which is the questions' shape.
- actionlint 1.7.12 read the workflow file and found no errors.
```

The 17 tests, the clean voice check and the clean actionlint run all stay, so the entries for 0.7.0 and 0.4.9 record what they recorded before. `CHANGELOG.md` now reads `RESULT: PASS` on plainspeak-writer 1.11.1, with the same 16 warnings the run had already cleared.

A fourth S04 line stays, and belongs. L179's "`skills/career-intake/`: the sixth skill." is the one reveal S04 allows a piece, so the checker reports it as a warning rather than a block. The three rewritten lines were the second, third and fourth reveals in the same file, which is why they blocked and it didn't.

### Nothing personal

A search of every tracked file for the owner's name, employers, clients and private system names found only what the first run found, and in the same places: "Schatzman" in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `LICENSE`, `README.md` and the bundled plainspeak-writer's own `LICENSE`, `README.md` and `CHANGELOG.md`, as author and copyright, plus the owner's LinkedIn address in the two READMEs. Those are authorship, not leakage.

The computer's own user name appears in no tracked file. The four `-0.11.1.md` evidence files written in this session were checked for it and for the home-folder path, and hold neither; their paths are masked or shortened.

### Changes logged

`CHANGELOG.md` has an entry for every version, and the 0.11.1 entry lists each changed file with its reason, including the test files and run steps. The test tooling changed in this session is logged there too.

### Result

Pass. The run itself found three real HARD hits, all in `CHANGELOG.md`, under a rule added in plainspeak-writer 1.11.0. Everything else the checker named is quoted material, workbook markers or Python operators. Rewriting entries for released versions was the owner's call, and he asked for it, so all three now say the same facts as plain sentences and the file passes on its own.
