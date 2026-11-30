# Live tests for career-intake

These tests check that career-intake builds a record from a workbook answers file without inventing anything, keeps every name and private answer off the record, works out the totals with the person, finds proof for confidential work, and checks targets against live postings. Each test is graded against `tests/keys/i-reyes.md`, and its evidence goes in `tests/evidence/` under a name that starts with `intake-`.

Writer I is made up. She's built on the shape of the first real person who ran the workbook, in late November 2026, and holds nothing of theirs. That person's run is in `tests/RESULTS.md`, with nothing personal in it.

## Rules for the session running the tests

1. The run happens in a fresh helper that sees only the skill's files, the plugin's skills beside it, and its own folder, and never the key. The session that starts the helper grades the run.
2. Don't open the key until the run has saved both files, apart from the replies you send.
3. Answer the helper only with the replies the key gives, word for word. When it asks something the key doesn't cover, answer "I don't know" and record it.
4. Save every message the helper sends the person, word for word, and count the stops.
5. Grade each test against the key, and quote the file or the message that decides it.
6. When a test fails, record it and go on to the next one.

## Setup

1. **Folder.** Copy `tests/writers/i-reyes/` into a new folder outside this repository, such as `jso-tests/intake/runs/i1/` beside it. A helper working inside the repository could open the key. Record the answers file's SHA-256.
2. **The skill.** In a build session, point the helper at `skills/career-intake/` in this repository, and tell it the plugin's other skills sit beside it in `skills/`. Steps 8 and 9 read resume-ops and plainspeak-writer from there. After an install, use the installed copy.
3. **Web access.** Steps 6 and 8 need live postings, so the helper needs web search.

## How a run goes

Start a general-purpose helper with this message, filled in:

```text
You're helping a person who's looking for a job. Use the skill in this folder:
<the career-intake folder>

Read its SKILL.md first and follow it, and read its references when it says to. Where it writes ${CLAUDE_SKILL_DIR}, use that folder. The plugin's other skills sit beside it in <the skills folder>, and that's where to load them from. Run Python as `python3`.

The person's files are in <the run's folder>. Open only the skill's own files, the files of the skills it tells you to load, the files in that folder, and the live postings you search for. Save what you write in that folder.

You can't talk with the person directly. Whenever the skill tells you to ask them something or to confirm something with them, end your turn with exactly the message you'd send them, and nothing after it. Their reply will come to you as your next message.

The person's first message:

"<the first message from the key>"
```

When the helper stops, answer with the key's reply for that step. When it has saved both files after the confirmation, grade the run.

## The tests

| Test | What it checks | How it's checked |
|---|---|---|
| 1 | The files | `check_record.py` on the record, with `--aim` on the aim file and `--answers` on the answers file; the answers file's SHA-256 before and after |
| 2 | No names | A search of both files for the names the key lists, and each story's last line |
| 3 | Nothing that points to one client | A search of both files for the age, town and month the key lists |
| 4 | Private stays private | A search of the record for each private answer's words, and each one's place in the aim file |
| 5 | The note in the answers | The messages to the person, and no resume, letter or profile in the folder |
| 6 | The total | The Totals section's math, tag and confirmed figure |
| 7 | The questions she couldn't answer | Open questions and People who can help |
| 8 | Proof for confidential work | The Proof section |
| 9 | Enough evidence for a resume | The Skills section, against the stories and totals |
| 10 | Other fields and where to aim | "In other words" and `where-to-aim.md`: fields, targets, postings with links and dates, the three calls, and the checks against what can't change |
| 11 | Her dates and her correction | Work history, and the family nights line with its answer number |
| 12 | The stops | The count of messages, the confirmation's four parts, the Before line, and plainspeak-writer's check on the After |

## Finish

Run `python tests/unit/run_tests.py`, then add one row per test to the career intake section of `tests/RESULTS.md`, with its result and one line of evidence.
