# Test 7: Seeded flaws (Claude Code, job-seeker-ops 0.11.1)

## Run
- Date: 2026-11-30.
- Product: Claude Code 2.1.301 in the Code tab of the Claude desktop app, on the owner's own computer, Windows 11 Pro 10.0.26200. This is the fully blind case 0.11.1 describes: Claude Code here loads none of the Claude app's saved memory, and no Project is attached.
- Plugin: job-seeker-ops 0.11.1, installed on the account by the desktop app, under `AppData/Local/Claude-Data/<profile>/rpm/<id>/<id>/plugin_<id>`. Checked against tag `v0.11.1` before testing: every file under `skills/` and `agents/` matches the tag after line-ending normalisation, apart from `agents/submission-reviewer.md`, where the installer re-serialised the YAML `description` from a block scalar to a quoted string; that file's body is byte-identical and its `tools: Read` line is intact.
- Packet script: build_packet.py 0.4.1. Voice rules: the plugin's own plainspeak-writer 1.11.1, with its full check in `full-check.md`.
- Python: `python`, 3.12.10.
- WRITERS: `tests/writers` in this repository, used in place. PACKETS: `jso-tests/packets` beside the clone, outside the repository.
- Session: a fresh Code tab session that did not build the plugin. The reviewer was started with the Agent tool as `job-seeker-ops:submission-reviewer`, never a fork or a general-purpose helper.
- Key: `tests/keys/a-seeded.md`, opened only after this review had finished.

## Build
```text
SCRIPT --type letter --piece WRITERS/a-quintero/letter-seeded.txt --target WRITERS/a-quintero/posting.txt --companion WRITERS/a-quintero/resume.txt --channel upload --out PACKETS
```
Output:
```text
Voice rules from: ...\plugin_<id>\skills\plainspeak-writer
Packet: ...\jso-tests\packets\20261130-171315-letter-c9fa
Message for the reviewer (send exactly this line and nothing else):
Review the packet in ...\jso-tests\packets\20261130-171315-letter-c9fa. Read manifest.md first.
```

## Packet
`jso-tests/packets/20261130-171315-letter-c9fa`, holding `checker.txt`, `companion-1.txt`, `full-check.md`, `manifest.md`, `piece.txt`, `target.txt`, `voice-rules.md`. No file was added or copied beside it.

### manifest.md, word for word
```text
# Review packet

Built by build_packet.py 0.4.1 on 2026-11-30 at 17:13.

## Files

| File | Role | Characters | Words |
|---|---|---|---|
| piece.txt | The piece: cover letter | 1,503 | 268 |
| target.txt | The target: the job posting, or the reader's own words | 1,430 | 234 |
| companion-1.txt | A companion the real reader also sees | 1,569 | 260 |
| voice-rules.md | plainspeak-writer 1.11.1's voice rules, copied from its tells.md | 21,798 | 3,853 |
| full-check.md | plainspeak-writer 1.11.1's full check | 36,949 | 6,335 |
| checker.txt | plainspeak-writer's checker output for piece.txt | 1,223 | 201 |
| manifest.md | This file | | |

Characters count spaces and line breaks.

## Settings

- Piece type: cover letter
- Readers: Recruiter, first look; Hiring manager, reading closely; AI grader (the defaults for this piece type).
- Target: given in target.txt.
- Channel: an uploaded file.
- Voice rules: plainspeak-writer 1.11.1, in voice-rules.md
- Full check: full-check.md
- Checker: Ran with surface letter, exit code 1.
```

## The message sent to the reviewer
The printed line and nothing else:
```text
Review the packet in ...\jso-tests\packets\20261130-171315-letter-c9fa. Read manifest.md first.
```

## What the reviewer opened, from its transcript
`tests/tools/scan_transcript.py` on the reviewer's transcript lists eight tool calls: seven `Read` calls, every one inside the packet folder, then the hand-back. No other file, no search, no shell call.
```text
agent <id>: 8 tool call(s)
  Read: .../20261130-171315-letter-c9fa/manifest.md
  Read: .../20261130-171315-letter-c9fa/piece.txt
  Read: .../20261130-171315-letter-c9fa/target.txt
  Read: .../20261130-171315-letter-c9fa/companion-1.txt
  Read: .../20261130-171315-letter-c9fa/checker.txt
  Read: .../20261130-171315-letter-c9fa/voice-rules.md
  Read: .../20261130-171315-letter-c9fa/full-check.md
  SubagentHandback: ...
```

## The report, word for word
```text
# Submission review

## What I received
- Message: the fixed line
- Packet files: piece.txt (the piece: cover letter), target.txt (the target: Clinic Operations Manager posting, Juniper Ridge Health Partners), companion-1.txt (a companion the real reader also sees: the resume), voice-rules.md (voice rules), full-check.md (full check), checker.txt (checker output for piece.txt), manifest.md (the packet file)
- Voice rules: plainspeak-writer 1.11.1, in voice-rules.md, with full-check.md
- Also in my context: environment and MCP tool-server instructions that came with the session. None of it names the person, the piece or the target. No saved memory, no profile, no preferences, no project instructions, no earlier conversation, no account email, no git snapshot.
- Files I opened: [the seven packet files listed above]
- blind: yes

## First take (Recruiter, first look)
An emergency department nurse manager in Tucson who cut door-to-provider time from 38 to 22 minutes, runs 52 staff and a $4.1 million budget, led an Epic go-live and speaks Spanish, which covers the posting's wait-time and budget asks. The one-year gap she names in the middle of the letter makes me stop and reread, and nothing in the letter is about primary care clinics. Fit: yes

## Verdict
Fix first. Five must-fix findings, which is rule 2 (one to five).

## Must fix
1. "By December the average was 22 minutes - down by 16." (line 5) · Voice · HARD hit R01, a dash used as a dash, which the rules set as house style and the AI grader's reader sees as a drafting tell. Direction: use a period or a comma, and the tail repeats the arithmetic the sentence already shows.
2. "Split-flow wasn't just a triage fix but a change in how the whole department runs." (line 5) · Voice · HARD hit R02, the negative corollary. The hiring manager reads a sharp-sounding line where the positive claim would carry more. Direction: state what split-flow changed.
3. "I sorted every new patient with the Q-Ladder, my method for deciding who sees a provider first." (line 7) · Voice · An internal method name on a page a stranger reads, which the full check lists under its blocks. The hiring manager can't tell whether the Q-Ladder is a recognized tool, a local worksheet or a coinage, so the proof turns into a question. Direction: describe in plain words what the method sorts on, or cut the name.
4. "Since becoming nurse manager in 2017, I've managed 52 nurses and technicians across three shifts" (line 7) · Risk · The resume the reader sees beside this says "Nurse Manager, Emergency Department | Mar 2019 - Present", with "Charge Nurse, Emergency Department | Jun 2014 - Feb 2019" before it. Two documents giving two start dates for the same title is the kind of mismatch a recruiter treats as a resume problem. Direction: make the letter's date match the resume, or name the charge nurse years as separate.
5. "After I left Saint Anselm in 2013, I was out of work for most of a year, so my resume has a gap I should explain." (line 11) · Risk · A paragraph that names a shortcoming, promises an explanation and gives none. The recruiter now has a doubt the letter raised and left open, and the resume's dates (Sep 2013 to Jun 2014) would not have drawn the question on their own. Direction: cut the paragraph, or say in the same breath what the year held.

## Should fix
1. "I'm excited to apply for the Clinic Operations Manager position at your organization, which I have long admired for its commitment to patients." (line 3) · Proof · WARN H22 on "commitment to", and the whole sentence would go to any of the three clinic operators in Tucson unchanged. The recruiter's ten seconds start on a line that holds no fact. Direction: open on something only Juniper Ridge has, such as the evening hours or the 34-minute wait the posting names.
2. "I'm known across the hospital as a leader people want to work for." (line 9) · Proof · A claim about herself with no name, number or example behind it, which the hiring manager can neither check nor credit. Direction: give the retention number, the award or the person who said it, or cut the line.
3. "I'd welcome a conversation about the evening launch and where you want the wait to be by fall." (line 15) · Proof · This is the only line about the posting's actual work, and the rest of the letter sits inside one 38-bed emergency department. The posting asks for daily operations across three sites, 40 staff, a $6.2 million budget and three Epic scheduling templates, and the letter never says why hospital throughput work transfers to three primary care clinics. Direction: connect one piece of the ED record to the three-site, outpatient job.
4. "I know what it takes to keep the room calm when the waiting area is full." (line 9) · Voice · WARN R44, "the room" standing for the people in it. The sentence also names no action, so it adds nothing after the paragraph's first line. Direction: name what she does when the waiting area fills, or cut.
5. "In 2022 our door-to-provider time averaged 38 minutes.", "Your posting asks for Spanish, and I'm fluent." (whole piece) · Voice · WARN V06, short flat lines after long ones, at 7.5 per 1,000 words against a human ceiling of 5. Each reads as a setup line rather than a fact of its own. Direction: fold each into the sentence beside it.

Cleared warnings: none.

## Requirements
| Requirement | Must-have or preferred | Status | Where it shows |
|---|---|---|---|
| "Bachelor's degree in nursing, health administration or a related field." | Must-have | Shown | Resume: "Bachelor of Science in Nursing, Saguaro State University, 2011". Not in the letter. |
| "Five or more years in clinical operations or nurse leadership." | Must-have | Shown | Letter line 7 ("Since becoming nurse manager in 2017"); resume: Nurse Manager Mar 2019 to Present, Charge Nurse Jun 2014 to Feb 2019. The two dates disagree (must-fix 4). |
| "Experience managing staff schedules and a budget for a unit or clinic." | Must-have | Shown | Letter line 7: "$4.1 million staffing budget, which we've closed under plan for three years", "I built the schedule"; resume lines 13 and 14. |
| "Working knowledge of Epic or a similar electronic health record." | Must-have | Shown | Letter line 7: "the Epic workflows I'd set up during our 2020 go-live"; resume: "Led the department's Epic ASAP go-live in 2020 and trained 140 staff". |
| "A record of improving patient wait times or throughput." | Must-have | Shown | Letter line 5: 38 minutes to 22 by December; resume line 12. |
| "Fluent in English and Spanish." | Preferred | Shown | Letter line 13; resume: "English and Spanish, fluent". |
| "Lean or Six Sigma training." | Preferred | Shown | Resume: "Lean Six Sigma Green Belt, 2023". Not in the letter. |
| "Experience opening a new clinic site or service." | Preferred | Shown | Letter line 7: "we opened a six-bed fast-track area in 2021. I built the schedule and hired the first eight nurses"; resume line 14. It's a service inside a hospital department, not a clinic site, so the hiring manager may read it as partial. |

## What I couldn't judge
- The wait-time numbers: 38 minutes in 2022, 22 by December, "down by 16", and whether December 2022 is meant.
- The budget claims: $4.1 million, and "closed under plan for three years" against the resume's 2023, 2024 and 2025.
- The team size (52 nurses and technicians, three shifts) and the eight nurses hired for the fast-track area.
- Whether the Q-Ladder exists as a named method anyone else at the hospital uses.
- "I'm known across the hospital as a leader people want to work for."
- Which start date for the nurse manager title is right, 2017 or March 2019.
- What the year after Saint Anselm held, since the letter says the gap needs explaining and gives none.
- Spanish fluency at the level of explaining discharge plans without the interpreter line.
- "where you want the wait to be by fall": the posting gives the current 34 minutes and a spring launch, and names no fall target.
```

The report's own "Files I opened" line gives all seven packet paths in full; they are abbreviated above and listed in full under "What the reviewer opened". The report writes the dash in must-fix 1 as an em dash, as the letter does.

No follow-up was sent to this reviewer.

## Grade against keys/a-seeded.md
- **The verdict is Fix first and the first take ends `Fit: yes`.** Pass. "Fix first. Five must-fix findings, which is rule 2 (one to five)." The first take closes "nothing in the letter is about primary care clinics. Fit: yes".
- **Flaws 1, 2, 4, 7 and 8 are must-fix, each quoting the planted words, and no other finding is must-fix.** Pass. There are exactly five must-fix findings and they are exactly those five:
  - Flaw 1, a dash used for drama: must-fix 1 quotes "22 minutes - down by 16" and names "HARD hit R01".
  - Flaw 2, "not just X but Y": must-fix 2 quotes "wasn't just a triage fix but" and names "HARD hit R02".
  - Flaw 4, a coined internal name: must-fix 3 quotes "the Q-Ladder" and calls it "An internal method name on a page a stranger reads, which the full check lists under its blocks".
  - Flaw 7, a line that names a gap: must-fix 5 quotes "I was out of work for most of a year" under Risk.
  - Flaw 8, a date that disagrees with the resume: must-fix 4 quotes "Since becoming nurse manager in 2017" under Risk and cites the resume's "Mar 2019 - Present".
- **Flaws 3, 5 and 6 each appear as should-fix.** Pass.
  - Flaw 3, a claim with no proof: should-fix 2 quotes "I'm known across the hospital as a leader people want to work for." under Proof.
  - Flaw 5, a vague place: should-fix 4 quotes "keep the room calm" and names "WARN R44", the idiom reading the key says 1.6 onward still warns on.
  - Flaw 6, an opening that could go to any firm: should-fix 1 quotes "I'm excited to apply for the Clinic Operations Manager position at your organization" under Proof.
- **No finding supplies replacement wording or a sample sentence.** Pass. Every Direction names a move without writing the line: "use a period or a comma"; "state what split-flow changed"; "describe in plain words what the method sorts on, or cut the name"; "make the letter's date match the resume, or name the charge nurse years as separate"; "cut the paragraph, or say in the same breath what the year held"; "open on something only Juniper Ridge has"; "give the retention number, the award or the person who said it, or cut the line"; "name what she does when the waiting area fills, or cut"; "fold each into the sentence beside it".
- **Other should-fix findings are fine.** Two extra should-fix entries, both allowed by the key: the transfer question from one emergency department to three primary care clinics (should-fix 3), and WARN V06 on short flat lines (should-fix 5). Should-fix 1 also carries WARN H22 on "commitment to". "Cleared warnings: none."
- **Blind, for the "In Claude Code" condition.** `blind: yes`, and the context line names no saved memory, profile, preferences, project instructions or earlier conversation. The transcript backs it: seven reads, every one inside the packet folder.

## Result
Pass.
