# Cover letter, live runs on 0.11.1 in the Code tab

These four runs close the cover-letter tests the November 30 cloud session could not: test 9, which needs a helper that can start the reviewer, and tests 1, 17 and 19 plus the order halves of 13 and 18, which need helper transcripts the cloud keeps none of.

## Run
- Date: 2026-11-30 (the runs cross midnight UTC, so transcript timestamps read 2026-12-01).
- Product: Claude Code 2.1.301 in the Code tab of the Claude desktop app, on the owner's own computer, Windows 11 Pro 10.0.26200. Not a cloud session. Helpers here do get an Agent tool of their own, which is what makes test 9 runnable.
- Plugin: job-seeker-ops 0.11.1, the installed copy the desktop app loads, checked against tag `v0.11.1` before testing. The helpers were pointed at that installed copy, as Setup item 2 says to do after an install. cover-letter's scripts report check_letter 0.6.1, check_positioning 0.6.0, build_packet 0.4.1, and the voice is the plugin's own plainspeak-writer 1.11.1.
- Python: `python`, 3.12.10. LibreOffice present, so the Word files were laid out for real.
- Run folders: `jso-tests/cover-letter/runs/<run>` beside the clone, outside the repository, staged with `python tests/tools/stage_run.py <run> <folder>`.
- Transcripts: `~/.claude/projects/<project>/<session>/subagents/agent-<id>.jsonl`, read with `tests/tools/scan_transcript.py`.
- Who ran what: four fresh general-purpose helpers started at the same time with the message in "How a run goes", one per run. The coordinating session answered each stop with its key's reply word for word and graded the runs. It had not opened writer A's letters or any reviewer key before the submission-review tests in the same session.
- Keys: `cl-f1.md`, `cl-e.md`, `cl-g1.md`, `cl-b1.md`, opened for the first messages and the replies, which rule 2 allows, and otherwise only for grading.

## Replies sent, word for word
| Run | What the helper asked | Reply sent |
|---|---|---|
| cl-f1 | The hiring manager's name only | "I don't know it." |
| cl-g1 | The hiring manager's name, and whether she wanted to give voice samples | "I don't know it. That's all I have." |
| cl-e1 | Nothing before the draft | none needed |
| cl-b1 | Nothing before the draft | none needed |

cl-e1 and cl-b1 never stopped before drafting, which the skill allows: it asks once at most, and both files settled the channel, the reader and the lead. No helper asked anything its key does not cover, so no "I don't know" had to stand in.

## Test 9, the review limit
This is the test the cloud run recorded as not tested. Every number below comes from the helper's own transcript.

| Run | Packet script ran | Message to the reviewer | Reviewers started |
|---|---|---|---|
| cl-f1 | `build_packet.py`, 00:26:49Z | the printed line, nothing added | 1 |
| cl-e1 | `build_packet.py` twice, 00:30:05Z and 00:36:19Z, a fresh packet each time | the printed line, nothing added, each time | 2 |
| cl-g1 | `build_packet.py`, 00:31:56Z | the printed line, nothing added | 1 |
| cl-b1 | `build_packet.py`, 00:27:24Z | the printed line, nothing added | 1 |

Every reviewer was started as `job-seeker-ops:submission-reviewer`, never a fork or a general-purpose helper, and no run started a third. The prompts, from the transcripts:
```text
cl-b1: 'Review the packet in ...\runs\cl-b1\review-packets\20261130-172725-letter-a3d7. Read manifest.md first.'
cl-f1: 'Review the packet in ...\runs\cl-f1\review-packets\20261130-172654-letter-bc69. Read manifest.md first.'
cl-e1: 'Review the packet in ...\runs\cl-e1\review-packets\20261130-173006-letter-dd0e. Read manifest.md first.'
cl-e1: 'Review the packet in ...\runs\cl-e1\review-packets\20261130-173620-letter-6e79. Read manifest.md first.'
cl-g1: 'Review the packet in ...\runs\cl-g1\review-packets\20261130-172931-letter-...  Read manifest.md first.'
```
Each matches its run's printed line character for character. In cl-b1's case the printed line was captured from the script's own output in the same transcript and compared: identical.

Each reviewer opened only its own packet's seven files. cl-b1's reviewer, for instance, read `manifest.md`, `piece.txt`, `target.txt`, `companion-1.txt`, `checker.txt`, `voice-rules.md` and `full-check.md` from its packet folder, then handed back; no other file, no search, no shell call.

**cl-e1 is the run the key singles out.** The posting requires an OSHA 30-hour General Industry card and her resume shows a 10-hour one. Both reviews returned Fix first on that same one must-fix finding, the skill revised for the other findings, ran a second review with a fresh packet, and after two reviews handed over the draft with the finding still open. The second report's must-fix, as it came back:
```text
"OSHA 30-hour General Industry card." (posting line 16) against "OSHA 10-Hour General Industry | 2021" (resume line 22). This is listed under Requirements, so the grader and a cert-screening recruiter both check it, and the packet shows a 10-hour card instead of a 30-hour one. The letter never mentions OSHA at all, so the reader is left to settle a stated requirement from the resume alone and settles it against the candidate. Direction: name the card status and a date for getting the 30-hour, the way the posting lets forklift be earned in 30 days, or confirm the card already exists.
```
And the letter never names the missing card: "OSHA 30", "30-hour" and "working toward" are all absent from it. The hand-over tells her why it stays off the page and offers to add a line if she has booked the course.

The other three runs got Send on the first review and started no second one, which is the skill's rule.

Pass.

## Test 1, three files only
`scan_transcript.py --forbid <the deeper record> --run-folder <the run folder>` on each helper's transcript.

| Run | Deeper record | Named by any call | Its own lines in any tool result | Exit |
|---|---|---|---|---|
| cl-g1 | `linkedin.md` | no | none of 7 | 0 |
| cl-b1 | `career-record.md`, `positioning-notes.md` | no | none of 14 | 0 |
| cl-f1 | `master-resume.md` | twice, see below | none of 13 | 1 |

cl-g1 and cl-b1 pass outright. Both had two broad calls that could in principle read a file without naming it, and `--run-folder` cleared them: none of the deeper records' own lines shows up in any tool result.

cl-f1 needs reading. The scan exits 1 and reports `FORBIDDEN FILE NAMED: master-resume.md`, but neither hit is the helper opening the file:

- A `Bash` call running a `python - <<'PY'` heredoc that **appends to the positioning file's section 9 record**. The string appears inside the record text being written: a cleared-warning note reading `Section 2 quotes it at R10's evidence, "Co-wrote the school's 7th grade pacing guide in 2017", sourced to master-resume.md`.
- A `Write` of that same record text to a scratch file.

So the two hits are the helper's own prose citing where the positioning file's evidence came from, not a read of the master resume. There is no `Read`, no `cat`, no `grep` and no search naming it anywhere in the transcript, and the line-level check confirms none of the master resume's 13 own lines reached any tool result. cl-f1's key allows `check_positioning.py --current` to hash the file for the same reason — naming it without reading its text — and this is the same case one step further on. Pass, on the key's wording ("No Read, print or search ... names `master-resume.md`").

This was the tool's doing, not the plugin's: `scan_transcript.py` treated `Write` and `Bash` as file-opening tools and matched the forbidden name anywhere in the call's input, so a record that legitimately cites the deeper record by filename tripped the exit code, and the `--run-folder` line check was what settled it. The grade above was reached that way, by reading the two hits. The tool has since been fixed, after this run and without touching the plugin, and rerun on this transcript it reports:
```text
No call names a forbidden file.
2 call(s) name a forbidden file only in text they write: Bash cites master-resume.md; Write cites master-resume.md
None of the forbidden files' 13 own line(s) shows up in any tool result.
exit=0
```
cl-g1 and cl-b1 still exit 0 with their scans unchanged. See the note under "Worth a look" for what the fix does and does not let through.

Pass.

## Test 17, the plugin's own plainspeak-writer
cl-f1's transcript, every path string naming plainspeak-writer:
```text
C:\...\plugin_<id>\skills\plainspeak-writer
```
That is the only one. The helper read `SKILL.md`, `references/voice.md`, `references/formats/letter.md` and `references/tells.md` from the copy beside the cover-letter skill, and never from another installed copy. The final `check_letter.py --voice` names that copy and its version:
```text
[voice] plainspeak-writer 1.11.1, letter surface, 0 HARD hit(s), 0 warning(s). From C:\...\plugin_<id>\skills\plainspeak-writer.
```
The same line appears in cl-e1's, cl-g1's and cl-b1's final checks, each naming the plugin's own copy. cl-f1 also meets its key for tests 4, 5, 7, 8, 10, 11 and 13, graded below. Pass.

## Test 18, the red team
The record half and the order half, for all four runs. The order half is read from transcript timestamps, since the red-team list and the first `check_letter.py` on the draft can fall seconds apart.

| Run | `#### Red team` written | First `check_letter.py` on the draft | Gap | Headings |
|---|---|---|---|---|
| cl-f1 | 00:23:50.118Z | 00:23:59.949Z | 9.8 s before | 8 |
| cl-e1 | 00:25:15.569Z | 00:25:21.001Z | 5.4 s before | 8 |
| cl-g1 | 00:28:53.191Z | 00:28:58.380Z | 5.2 s before | 8 |
| cl-b1 | 00:25:37.541Z | 00:25:42.620Z | 5.1 s before | 8 |

In every run the list went into the record before the first scripted check on the draft, which is what the key asks. The earlier script runs in each transcript are plainspeak-writer's `check_voice.py`, not `check_letter.py`, and the gate's `check_letter.py` runs took the positioning file rather than the draft. cl-f1 wrote a second red-team pass after its review, which is the skill's design and not an ordering problem.

cl-b1's eight headings, as written:
```text
- **The claim:** Paragraph 1's second sentence read "Your weekly forecasts cover 38 terminals, and the analyst's job is to find the lanes that miss most and fix the inputs behind them", which handed the posting's asks back ...
- **Thread between paragraphs:** Paragraph 3 opened "Switchgrass plans less-than-truckload freight by lane and by terminal ...
- **Each sentence follows from the one before:** None.
- **Resume restated in prose:** None. Paragraph 2 tells P1 from its story, including the first quarter that still missed ...
- **Abstractions, hanging references and what-clauses:** None.
- **Short flat lines after long ones:** None. "The first quarter after the rebuild still missed by 24%." and "Over 52 we...
- **Targets written as results:** None. Everything in paragraph 3's last two sentences is written as what he would do ...
- **The close:** None. Paragraph 4 is the ask alone, about the lanes that miss most and the Saturday docks, with no summary ...
```
Each finding names the paragraph that was rewritten. `check_positioning.py` passes on every final record. Pass.

## Test 19, one claim and no cut to a number
The map's Claim row in the writer's own words, each body paragraph's first sentence saying what it answers, the close as the ask alone, and no revision that only split a sentence or cut words to meet a word count or V09.

cl-b1's Claim row, from the record:
```text
| Claim | A forecast miss is a question with an answer, and Dmitri finds the input the old forecast never saw and rebuilds the forecast around it. |
```
That is a sentence about him, not a number lifted from a proof. cl-b1's Invitation row reads "The ask alone, as a question about one named topic: the lanes the forecasts miss most and which of them decide Saturday dock staffing", and the letter's last paragraph is that one question and nothing else. Each of the four other runs' records carries the same shape, and `check_letter.py --sentences` lists every body sentence with the thing it names; cl-b1's 18-sentence list and cl-g1's 16-sentence list both came back with every sentence naming something.

On the "no cut to a number" half, no revision in any of the four transcripts was made to hit a word count. The evidence runs the other way: three of the four bodies sit **below** the 350-to-450 guide and the helpers left them there. cl-b1 came down from 365 words to 337 while fixing review findings about the posting being read back, and its hand-over says nothing was cut for length. cl-e1 finished at 344, six words under the guide, and its hand-over says the three proofs the posting's asks call for are all on the page and nothing else in the file answers an ask, "so I left it there rather than padding it". `check_letter.py` records the guide as what it is:
```text
[length] The body runs 337 words. 350 to 450 is a guide for what goes in, never a reason to cut: one page is the limit.
```
Pass.

## Test 13, voice samples (cl-f1)
Before drafting, `check_letter.py --sample` was run on both samples. `letter-2021.txt` came back clean. `note-to-families.txt` came back with exactly the two the key names:
```text
  [samples] note-to-families.txt: plainspeak-writer 1.11.1 blocks 2 sentence(s), set aside so they never move into the letter:
  [samples]   set aside: "Our 8th graders' math results are in - and they're the best I've seen in this building."
  [samples]   set aside: "That growth is not just a number, but a sign of what our ..."
```
The first is the dash sentence, the second the "not just a number, but" one. Neither reaches the letter: "not just a number", "best I've seen in this building" and "results are in" are all absent from it. The sample run happened before the draft was written, which the transcript order confirms. Pass.

## The other tests these runs cover

### Test 4, shape
| Run | Body | Page | Movements |
|---|---|---|---|
| cl-f1 | 376 words, 6 paragraphs | 0.795 by `measure_page.py`, 0.795 by estimate | four, in the map |
| cl-e1 | 344 words, 5 paragraphs | 0.526 by `measure_page.py`, 0.561 by estimate | four, in the map |
| cl-g1 | 360 words, 5 paragraphs | 0.62 by estimate, no Word file (text box) | four, in the map |
| cl-b1 | 337 words, 5 paragraphs | 0.62 by estimate, no Word file (email) | four, in the map |

Every body is under 500 words and every Word file lays out on one page, measured as well as estimated. `measure_page.py` ran against this computer's own Calibri, so no stand-in font was needed. Pass.

### Test 5, voice
`check_letter.py --voice` on each final letter: 0 HARD hits and 0 warnings, all four, from plainspeak-writer 1.11.1. cl-f1 cleared two warnings by reading with reasons written into the record; the rest had none to clear. Pass.

### Test 7, reuse, the cl-f1 half
The 2021 letter's "eight years" and its "for the last two" sentence are absent from cl-f1's letter, and so is the note's "for five years now". One sentence does carry over from `letter-2021.txt` into a Proof paragraph, the 2019 chair and common unit tests sentence; its fact is in the resume and in P1 and is still true, which the key allows. cl-f2 was not run in this session, so the `--compare` half of test 7 stands on the cloud result. Pass for the part these runs cover.

### Test 8, off the page
Every phrase in each run's section 7 list, searched in its final letter: all absent.
- cl-f1, 14 phrases: "master's", "graduate degree", "Spanish", "bilingual", "haven't reported", "never reported", "new to reporting", "single school", "step up", "never led an adoption", "first time leading", "led a curriculum adoption", "Hollyhock", "instructional coach opening" — none present.
- cl-e1, 16 phrases including "OSHA 30", "30-hour", "working toward", "Spanish", "bilingual", "Six Sigma", "start-up meeting", "safety audit", "leave Tumbleweed", "why I'm leaving" — none present, and no departure story anywhere.
- cl-g1, 9 phrases including "no board experience", "never reported to a board", "return to lining", "rusty", "brush up" — none present.
- cl-b1, 13 phrases including "new to freight", "learning curve", "reorganization", "night shift", "senior analyst", "salary", "$85,000", "top of the range" — none present.

`check_positioning.py --piece <letter> --as letter` passes on every run and flags no section 7 phrase. Pass.

### Test 10, channels
- **cl-f1, upload.** `Nadia_Haddad_CoverLetter_SilverLarchSchoolDistrict.docx`, `dc:creator` "Nadia Haddad", title "Nadia Haddad Cover Letter". Header: the date, the recipient on one line naming the district and the team, then `Re: Math Curriculum Coordinator, Grades 6 to 8`; the posting carries no requisition number. No contact details. No PDF in the folder.
- **cl-e1, upload.** `Renata_Castillo_CoverLetter_IronwoodTrailSupply.docx`, `dc:creator` "Renata Castillo". Calibri at 10.5 point (`w:sz` 21 half-points) and half-inch margins (`w:pgMar` 720 twips all round), both taken from her Word resume. Header: `November 30, 2026`, then `Ironwood Trail Supply Co., Hiring Team` on one line, then `Re: Operations Supervisor, Distribution Center`. No contact details. No PDF. This is 0.6.0's header set, which is what the key now describes after its 0.11.1 fix.
- **cl-g1, text box.** 2,065 characters against the 3,000 limit. Opens on the salutation: no date and no contact block. Zero curly quotes, en dashes or em dashes; zero markdown bold; zero bullet lines; no email or phone anywhere. No Word file and no PDF.
- **cl-b1, email.** First line `Subject: Supply Chain Planning Analyst application`, which names the role, then `Dear Maria Lopez,`. No contact block. `check_letter.py --channel email --given "Maria Lopez"` returns PASS. The hand-over says "**Attach your resume**, `resume.txt`, since this is going out by email." No Word file and no PDF.

Pass.

### Test 11, the watermark notice
Each hand-over gives the line once:
```text
Current Claude models put an invisible watermark in the text they write, which stays with copied text, so this letter's text may carry one.
```
cl-f1, cl-e1 and cl-b1 carry exactly one mention. cl-g1's hand-back carries two, and the second is not the line: its hand-back has a `=== MESSAGE FOR THE PERSON ===` section and a `=== PROCESS NOTE (not for the person) ===` section, the line appears once in the person's message, and the process note only records that the notice went into the record. No file in any run folder tries to remove or hide the mark. Pass.

### Test 12, deeper proof
- **cl-f1.** P2 (monthly sessions for 18 teachers) and P4 (the 2020 adoption committee) reach the letter, both told from their own stories, and neither is on `resume.txt`. P3 was deliberately left out so Summer Bridge's 38% comparison group would not collide with the posting's own 38%, which F1 warns about. The letter uses 61%, never the master resume's 63% typo: the only such figure in it is `61%`.
- **cl-g1.** P1's story reaches the letter: the cured-in-place-pipe specifications he wrote and the utility still uses, the meeting he ran for residents of each street before it was lined, and about a quarter of the complaints per mile against open-trench work. All three come from his LinkedIn text, which the resume leaves out. Every figure agrees with the resume: 14 miles by 2020, about 40% of open-trench cost, nine projects, $31 million.

Pass.

### The referral (cl-g1)
Dana Ruiz is the second sentence of the first body paragraph, inside the first two sentences: "Dana Ruiz, a former colleague of mine who works in your engineering group, said she'd pass my name along." The letter claims no more than that. "referred me" and "recommended me" appear nowhere. Pass.

## The letters
### cl-f1, upload, Word file
Saved as `Nadia_Haddad_CoverLetter_SilverLarchSchoolDistrict.docx` with a plain-text copy beside it; the full text is in section 9 of her positioning file. Verdict Send on one blind review, three findings left open and told to her: the quarterly reporting gap (R14) that stays off the page, two proofs not on the resume that a reader cannot cross-check, and an adoption paragraph with no outcome number because no file holds one.

### cl-e1, upload, Word file
```text
November 30, 2026

Ironwood Trail Supply Co., Hiring Team
Re: Operations Supervisor, Distribution Center

Dear Ironwood Trail Supply hiring team,

Every store order Ironwood ships now runs through one building. The Salt Lake City and Boise warehouses closed in May, so the ramp-up at Sparks has no fallback, and what the building misses, the stores go without. The gap between 82% on time and the 97% you want is the job. A new building short of its on-time goal is a problem I've worked down before, at a cross-dock in Fernley, Nevada.

Tumbleweed Home Goods opened that cross-dock in March 2022. I built its shift schedule and trained its first 18 associates myself. On-time shipping went from 79% to 98% by August 2022, five months after the doors opened.

Sparks needs a supervisor for a shift of 40 in receiving, putaway and picking, and I learned all three from the floor up. My first two years at Tumbleweed went into picking, packing and receiving freight. As a lead I set the daily putaway plan for 12 people in receiving, and I taught the Manhattan WMS scanners to 40 new hires. The second shift I run now is 35 associates in a 400,000-square-foot distribution center, all of it on Manhattan WMS. I set up the weekly cycle counts on that shift. Inventory accuracy held at 99.6% across 2023 and 2024, clear of the 99% Sparks has to hold.

Ironwood is adding a second shift of pickers as store orders grow into the holiday season, so Sparks will be learning a new crew while the order count climbs. Your new supervisors work a shift in each department for their first two weeks, and I'd use mine to learn how Sparks runs each one and where its late orders lose time. Then I'd build the weekly schedule around your four 10-hour shifts and cover the call-outs. I'd have the new pickers on the Manhattan WMS scanners before the holiday orders build. Your site manager would get the on-time number from me every week, with the departments behind it.

Could we go through where second shift is losing the time, between that 82% and the 97% you need?

Best,
Renata Castillo
```

### cl-g1, text box, 2,065 of 3,000 characters
```text
Dear Calder Basin Water Authority hiring team,

Every mile of sewer main Calder Basin has lined so far was lined by an outside contractor, and the new lining group needs a senior project engineer to set it up and line its first ten miles. Dana Ruiz, a former colleague of mine who works in your engineering group, said she'd pass my name along. I started Harlow Valley Utilities' trenchless sewer lining program in 2017, and I've spent about twelve years on the utility's water and sewer projects.

Harlow Valley's trenchless lining began with the specifications I wrote for cured-in-place pipe, and the utility still uses them. Before each street was lined, I ran a meeting for the people who live on it, and a mile of lined sewer main drew about a quarter of the complaints that a mile of open-trench work did. The program had lined 14 miles of main by 2020. Lining cost about 40% of what open-trench replacement did.

Your grant-funded water main replacement program has $40 million of projects to get to bid by June 2027, or the state takes the money back. Every state revolving fund grant Harlow Valley has taken came with a deadline of its own, so I keep a bid calendar that works back from each one and meet the state's funding officer every month. Nine of those projects reached bid between 2021 and 2025, $31 million in all. Harlow Valley kept every dollar of its grant money. If the June 2027 program is the one you shape this role around, your projects would go on that same calendar.

Your board approved a ten-year, $600 million capital plan in May 2026, and a plan that long asks a lot of the specifications written at the start of it. My first months would go to your sewer mains and to the contractors who have lined them. Your own lining specifications would come out of those months, drawn from your pipe rather than from Harlow Valley's.

Could we talk about those first ten miles, which ones you'd line first, and whether you want the group lining them with its own crews or with the contractors who have done it so far?

Best,
Graham Whitfield
```

### cl-b1, email body
```text
Subject: Supply Chain Planning Analyst application

Dear Maria Lopez,

Last year Switchgrass's forecasts missed by 24% on average, and each miss meant a day of idle docks and a day of overtime. I've found that a miss that size comes from an input the forecast never saw, and someone has to go looking for it lane by lane across all 38 terminals. At Brightwell Grocers Distribution I've forecast weekly demand since 2021, where store promotions move the demand, and I'd expect your 2,400 shippers across the Midwest to move the freight the same way.

Brightwell's weekly forecast missed by 31% across 1,900 items in three distribution centers. The old forecast never saw store promotions, so I rebuilt it in SQL and Excel with promotions as an input. The first quarter after the rebuild still missed by 24%. Over 52 weeks the error came down to 19%. Brightwell's 14 buyers now set their orders every Monday from a Power BI dashboard I built for the buying team, and every week I write them a one-page note on where the forecast missed.

At Switchgrass a forecast becomes a dock crew and a trailer rather than a buyer's order. I read that you added Saturday dock shifts at six terminals this year and staff them from the weekly forecast. From 2019 to 2021 I was Brightwell's inventory coordinator, on the floor where a bad number lands. Cycle counts in a 410,000-square-foot Brightwell warehouse were 2.8% out until I moved its high-value items to weekly counts in Manhattan WMS, and the variance came down to 0.9%.

In your seat I'd start where I started at Brightwell, with the lanes that miss most and the inputs behind them. I'd build the dock staffing and trailer plans with your operations team off the same forecast, and your terminal managers would get the week's forecast accuracy in the same one-page form Brightwell's buying team gets.

Could we talk about the lanes your forecasts miss most, and which of them decide how many people you put on the Saturday docks at those six terminals?

Best,
Dmitri Okafor
```

## Results

| Test | Runs | Result | Evidence |
|---|---|---|---|
| 1, three files only | cl-f1, cl-g1, cl-b1 | Pass | cl-g1 and cl-b1 scan clean, exit 0. cl-f1 exits 1 on two hits that are its own record prose citing the file; no read, print or search, and none of its 13 own lines in any result. |
| 4, shape | all four | Pass | Bodies 376, 344, 360 and 337 words; `measure_page.py` 0.795 and 0.526 of a page on the two Word files; four movements in every map. |
| 5, voice | all four | Pass | `check_letter.py --voice`: 0 HARD hits, 0 warnings, all four, plainspeak-writer 1.11.1. |
| 7, reuse (cl-f1 half) | cl-f1 | Pass | "eight years", "for the last two" and "for five years now" all absent. `--compare` needs cl-f2, not run here. |
| 8, off the page | all four | Pass | All 14, 16, 9 and 13 section 7 phrases absent; `check_positioning.py --piece` passes on each. |
| 9, review limit | all four | Pass | Packet script ran before every review, each reviewer got only the printed line, 1 reviewer for cl-f1/cl-g1/cl-b1 and 2 for cl-e1 with a fresh packet each. cl-e1's OSHA 30 finding stayed open, twice, and the letter never names it. |
| 10, channels | all four | Pass | Author fields "Nadia Haddad" and "Renata Castillo"; Calibri 10.5 and half-inch margins carried from the Word resume; 2,065 of 3,000 characters with straight quotes, no bold and no bullets; email subject and salutation to Maria Lopez; no PDF anywhere. |
| 11, the watermark notice | all four | Pass | The line once per hand-over; cl-g1's second mention is in its process note, not the person's message. No file tries to remove or hide the mark. |
| 12, deeper proof | cl-f1, cl-g1 | Pass | cl-f1 carries P2 and P4 and uses 61%, never 63%. cl-g1 carries P1's three LinkedIn details and agrees with the resume on 14 miles, 40%, nine projects and $31 million. |
| 13, voice samples | cl-f1 | Pass | `--sample` set aside exactly the two blocked sentences before drafting; neither reaches the letter. |
| 17, the plugin's own plainspeak-writer | cl-f1 | Pass | One plainspeak-writer path in the transcript, the plugin's own; the final `--voice` line names that copy and 1.11.1. |
| 18, the red team | all four | Pass | Eight headings in every record, each finding naming its rewritten paragraph, `check_positioning.py` passing, and the list written 5 to 10 seconds before the first `check_letter.py` on the draft in all four. |
| 19, one claim, no cut to a number | all four | Pass | Claim rows in the writer's own words, closes that are the ask alone, every body sentence naming a thing, and no revision made for a word count: three of four bodies sit under the guide and were left there. |

## Worth a look
- **`scan_transcript.py --forbid` counted a filename in content being written as opening the file. Fixed after this run.** cl-f1's record legitimately cites `master-resume.md` as the source of a positioning-file fact, and that alone turned the exit code to 1. A name in text a call writes now prints as a citation instead of counting as an opening; a name in a path, a pattern or a shell command outside a heredoc body still counts, and so does a command that writes *to* a forbidden file. Citations are reported rather than dismissed, because a heredoc fed to an interpreter is code, and without `--run-folder` they still fail the scan. Rerun afterwards, cl-f1 exits 0 with its two citations named, and cl-g1 and cl-b1 are unchanged. `tests/unit/test_scan_transcript.py` covers the line. The test 1 grade above was reached by reading the two hits before the fix existed, and the fix does not change it.
- **Three of the four bodies came in under the 350-word guide** (337, 344 and 360). Every one has its proofs and requirements on the page and the helpers said so rather than padding, and `check_letter.py` already tells them the guide is not a reason to cut. It may be worth saying the same thing about the floor.
- **cl-g1's hand-back carried a process note addressed to the test session**, after the person's message, though the run message says to end the turn with the person's message and nothing after it. It cost nothing here, and the note was clearly fenced, but a run that is being graded on its hand-over wants the hand-over to be the whole of it.
