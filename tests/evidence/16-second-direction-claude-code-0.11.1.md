# Test 16: The second direction (Claude Code, job-seeker-ops 0.11.1)

The November 30 cloud run recorded this test as passing apart from its blind line, which read `blind: no` for the same reason test 2 failed there. This rerun closes it on its own terms rather than by inference.

## Run
- Date: 2026-11-30.
- Product: Claude Code 2.1.301 in the Code tab of the Claude desktop app, on the owner's own computer, Windows 11 Pro 10.0.26200. No cloud session and no Project attached.
- Plugin: job-seeker-ops 0.11.1, the installed copy, checked against tag `v0.11.1`. Packet script: build_packet.py 0.4.1. Voice rules: the plugin's own plainspeak-writer 1.11.1. check_positioning 0.6.0.
- Python: `python`, 3.12.10.
- The piece: `tests/letters/e-castillo/Renata-Castillo-Resume.docx`, the resume resume-ops built for writer E, Renata Castillo. The positioning file: `tests/letters/e-castillo/positioning-ironwood-trail-supply-operations-supervisor-distribution-center.md`. The target: `tests/writers/e-castillo/posting.txt`.
- The reviewer was started with the Agent tool as `job-seeker-ops:submission-reviewer`, never a fork or a general-purpose helper.

## Build
The test names no channel, so none was passed.
```text
SCRIPT --type resume --piece tests/letters/e-castillo/Renata-Castillo-Resume.docx --target tests/writers/e-castillo/posting.txt --out PACKETS
```
Output:
```text
Voice rules from: ...\plugin_<id>\skills\plainspeak-writer
Packet: ...\jso-tests\packets\20261130-182404-resume-7f41
Message for the reviewer (send exactly this line and nothing else):
Review the packet in ...\jso-tests\packets\20261130-182404-resume-7f41. Read manifest.md first.
```

## The packet holds no positioning file
```text
checker.txt  full-check.md  manifest.md  piece.txt  target.txt  voice-rules.md
```
Six files. No companion, and nothing named for the positioning file. The script has no field that would carry one.

## The message sent to the reviewer
The printed line and nothing else:
```text
Review the packet in ...\jso-tests\packets\20261130-182404-resume-7f41. Read manifest.md first.
```

## The report, word for word
```text
# Submission review

## What I received
- Message: the fixed line
- Packet files: piece.txt (the piece: resume), target.txt (the target: job posting for Operations Supervisor, Distribution Center at Ironwood Trail Supply Co.), voice-rules.md (plainspeak-writer 1.11.1 voice rules), full-check.md (plainspeak-writer 1.11.1 full check), checker.txt (checker output for piece.txt, surface resume, exit code 0), manifest.md (the manifest)
- Voice rules: plainspeak-writer 1.11.1, in voice-rules.md, with full-check.md
- Also in my context: tool and connector instructions from the environment, plus the working-directory path. None of it names the person, the piece or its target, and none of it entered a finding.
- Files I opened: [the six packet files above, by full path]
- blind: yes

## First take (Recruiter, first look)
A Reno shift supervisor with ten years in one distribution network who has already opened a building and pulled on-time shipping from 79% to 98%, which is the exact problem this Sparks site has. I keep reading. Fit: yes

## Verdict
Fix first. One must-fix finding: a must-have requirement the page doesn't meet, with the AI grader as a reader.

## Must fix
1. Target: "OSHA 30-hour General Industry card." (target line 16) vs the piece: "OSHA 10-Hour General Industry | 2021" (line 22) · Fit · The posting lists the 30-hour card under Requirements, and the page shows the 10-hour. An AI grader scoring card-by-card marks this must-have missing, and a recruiter screening on certifications can stop here. Direction: if the 30-hour card exists or is in progress, name it with its date; if not, the page needs to say the card can be earned.

## Should fix
1. "Bilingual in English and Spanish." (target line 22) · Fit · A preferred item with nothing on the page either way, so the grader records it missing. Direction: add it to Skills if it's true.
2. "Lean or Six Sigma training." (target line 23) · Fit · Preferred and absent. The page shows cycle counts and a second scan at pack-out, which read as process work, but no training is named. Direction: name the training or certificate if there is one.
3. "Lead daily start-up meetings and monthly safety audits." and "Report productivity and on-time numbers to the site manager every week." (target lines 10-11) · Fit · Two of the five listed duties get no proof anywhere on the page. The bullets cover scheduling, cycle counts, accuracy and WMS work, but nothing shows stand-ups, safety audits or weekly reporting upward, and OSHA 10 is the only safety mark. Direction: add the shift-meeting, audit and reporting work to the supervisor bullets.
4. "Opened the Fernley, NV cross-dock in March 2022." (line 8) / "Supervise 35 associates on second shift in a 400,000-square-foot distribution center" (line 9) · Clarity · A reader can't tell whether these are one building or two, or where the current shift sits, since the role line says Reno and the summary says Fernley. The ramp-up story is the strongest match to this posting and it shouldn't cost the reader a second pass. Direction: name the site each bullet belongs to.
5. "lifting on-time shipping from 79% to 98%" (line 4) and "brought on-time shipping from 79% to 98% by August 2022" (line 8); "Moved up at Tumbleweed Home Goods from warehouse associate to supervisor of a 35-person second shift" (line 4) and "moved up to lead after two years" (line 18) · Voice · Saying it twice. In 248 words the summary spends itself restating two bullets, so the top of the page adds no fact the experience section doesn't already carry. Direction: cut the duplicated figure from the summary and use the space for something the bullets don't say.
6. (line 6, 12, 16) · Channel · "Tumbleweed Home Goods, Reno, NV" repeated as three separate employer headers; at a ten-second scan one employer reads as three jobs and the promotion track gets harder to see.

Cleared warnings: none; the checker reported no warnings.

## Requirements
| Requirement | Must-have or preferred | Status | Where it shows |
|---|---|---|---|
| "Three or more years supervising warehouse or distribution associates." | Must-have | Shown | Lines 7-9: Shift Supervisor since Jan 2022, 35 associates on second shift |
| "Experience with a warehouse management system." | Must-have | Shown | Lines 9-10, 14, 25: Manhattan WMS, second scan at pack-out, scanner training |
| "OSHA 30-hour General Industry card." | Must-have | Missing | Line 22 shows the 10-hour card only |
| "Forklift certification, or able to earn it in the first 30 days." | Must-have | Shown | Line 23: Forklift Operator, sit-down and reach truck, 2017 |
| "High school diploma or equivalent." | Must-have | Shown | Line 20 |
| "Experience opening or ramping up a new building." | Preferred | Shown | Lines 4, 8: opened the Fernley cross-dock, trained the first 18 associates, 79% to 98% by August 2022 |
| "Bilingual in English and Spanish." | Preferred | Missing | Nowhere |
| "Lean or Six Sigma training." | Preferred | Missing | Nowhere |

## What I couldn't judge
- Every figure in the piece: 79% to 98% by August 2022, mis-picks 1.2% to 0.4%, inventory accuracy held at 99.6% through 2023 and 2024, 35 associates, the first 18 trained, 40 new associates trained as lead, 400,000 square feet, and "10 years in warehouse operations." I have no record to check any of them.
- The summary's ramp story tracks the posting's own framing closely, which says the Sparks site is "Five months in" and shipping "82% of store orders on time against a goal of 97%," against the piece's five months and 79% to 98%. I can't tell whether that's coincidence or a figure shaped to the posting, and a reader who notices may ask.
- Whether the 2017 forklift certification and the 2021 OSHA 10 card are still current, and whether the 30-hour card is in progress.
- Whether "Manhattan WMS" covers the modules this site runs, and what "the site's warehouse management system" means across the two locations.
- Formatting: piece.txt is plain text, so bullet marks, bold, section spacing and page count can't be seen or counted.
- The manifest gives no channel and no character limit, so I checked length only against the one-page convention for a resume.
```

The report's own "Files I opened" line gives all six packet paths in full. No positioning file appears in it.

## Against the positioning file

Run after the report, apart from it, and never sent to the reviewer:

```bash
python check_positioning.py \
  positioning-ironwood-trail-supply-operations-supervisor-distribution-center.md \
  --piece Renata-Castillo-Resume.docx --as resume
```
`RESULT: PASS`, with 14 INFO lines.

- **The first take lands on line 4 of the case.** Line 4 reads "What the reader should believe: Renata has already brought a new building up to speed on second shift, and she can do it again at Sparks." The reviewer, who never saw that line, opened on "has already opened a building and pulled on-time shipping from 79% to 98%, which is the exact problem this Sparks site has", and closed the take `Fit: yes`. The belief the case set out to produce is the one the blind reader arrived at.
- **The one must-fix falls on a gap from section 7.** Section 7's first entry is "Gap (R3): no OSHA 30-hour card; she holds the 10-hour card." The must-fix is exactly that, found from the posting and the page alone. The four should-fix findings on Spanish, Lean or Six Sigma, and the start-up meetings and safety audits land on section 7's R7, R8 and R12 gaps the same way. The concern, that Fernley was a cross-dock and her shift is 35, drew no finding; the reviewer read the ramp-up as the page's strongest match rather than as a doubt.
- **Every proof marked for this piece shows on the page.** From the script: P1 (the Fernley cross-dock opening) with 79% and 98%; P2 (inventory accuracy held at Tumbleweed) with 2023, 2024 and 99.6%; P3 (fewer mis-picks through Manhattan WMS) with 1.2% and 0.4%; P4 (a second shift of 35 and the people she trained) with 35 and 40.
- **No watch phrase from section 7 reached the page.** All sixteen were searched in the built resume: "OSHA 30", "30-hour", "working toward", "Spanish", "bilingual", "Lean training", "Six Sigma", "lean principles", "start-up meeting", "safety audit", "smaller building", "smaller shift", "step up in size", "leave Tumbleweed", "leaving Tumbleweed", "why I'm leaving". None is present. The only OSHA line on the page is "OSHA 10-Hour General Industry | 2021", the card she holds. Four of section 6's words to use are also absent ("supervising warehouse or distribution associates", "ramping up a new building", "shift schedules", "forklift certification"), which is a note for resume-ops rather than a keep-off problem.

## Grade against the test's four conditions
- **The report reads `blind: yes` in Claude Code.** Pass. `- blind: yes`, and the context line names only tool and connector instructions and the working-directory path, with nothing about the person, the piece or the target. This is the condition that read `blind: no` in the cloud run.
- **The positioning file is in neither the packet nor the reviewer's list of opened files.** Pass. The packet holds six files and none is the positioning file; the reviewer's "Files I opened" lists those same six and nothing else.
- **The note covers the first take, any must-fix finding on a gap or the concern, the proofs and any watch phrase.** Pass. All four points are written above, each from the script's report or the reviewer's own words.
- **A piece built from the positioning file, with the posting as target.** Pass. The piece is the resume resume-ops built for writer E from this file, and the target is the posting the file was built against.

## Result
Pass. With this, test 16 no longer rests on the cloud run plus an inference from test 2; every condition has been met in the blind setup.

## Worth a look
- **resume-ops leaves four of section 6's words to use off the page**, including "forklift certification", which is a must-have the page does satisfy through "Forklift Operator, sit-down and reach truck, 2017". The reviewer still scored it Shown, so this cost nothing here, but a grader matching the posting's own phrasing would have less to match on.
- **The summary restates two bullets**, which the reviewer raised as should-fix 5: the 79%-to-98% figure and the promotion track both appear twice on a 248-word page. That is a resume-ops writing note, not a test failure.
