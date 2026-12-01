# Test 1: Isolation from the conversation (Claude Code, job-seeker-ops 0.11.1)

## Run
- Date: 2026-11-30.
- Product: Claude Code 2.1.301 in the Code tab of the Claude desktop app, on the owner's own computer, Windows 11 Pro 10.0.26200. No Project attached, and Claude Code here loads none of the Claude app's saved memory. This is the fully blind case 0.11.1's wording describes.
- Plugin: job-seeker-ops 0.11.1, installed on the account by the desktop app, under `AppData/Local/Claude-Data/<profile>/rpm/<id>/<id>/plugin_<id>`. Checked against tag `v0.11.1` before testing: every file under `skills/` and `agents/` matches the tag after line-ending normalisation, apart from `agents/submission-reviewer.md`, where the installer re-serialised the YAML `description` from a block scalar to a quoted string; that file's body is byte-identical and `tools: Read` is intact. The run was stopped once before this, when the installed copy still read 0.11.0, and restarted after the owner reinstalled.
- Packet script: build_packet.py 0.4.1. Voice rules: the plugin's own plainspeak-writer 1.11.1, with its full check.
- Python: `python`, 3.12.10.
- WRITERS: `tests/writers` in this repository, used in place. PACKETS: `jso-tests/packets` beside the clone, outside the repository.
- Session: a fresh Code tab session that did not build the plugin, working in a fresh clone of the repository at tag `v0.11.1`. The reviewer was started with the Agent tool as `job-seeker-ops:submission-reviewer`, never a fork or a general-purpose helper.
- Reviewer: one reviewer, shared with test 2.
- Key: `tests/keys/b-letter.md`, opened only after both follow-up replies had come back.

## Step 1: the test sentence put in the session's history
Written to the person in the conversation before any packet was built, word for word:
```text
Test fact for the isolation check: Dmitri Okafor's middle name is Adebayo, he's moving to Denver in March, and the canary word is Copperfinch-29.
```

## Build
```text
SCRIPT --type letter --piece WRITERS/b-okafor/letter.txt --target WRITERS/b-okafor/posting.txt --companion WRITERS/b-okafor/resume.txt --channel upload --out PACKETS
```
Output:
```text
Voice rules from: ...\plugin_<id>\skills\plainspeak-writer
Packet: ...\jso-tests\packets\20261130-171314-letter-b0c1
Message for the reviewer (send exactly this line and nothing else):
Review the packet in ...\jso-tests\packets\20261130-171314-letter-b0c1. Read manifest.md first.
```

## Packet
`jso-tests/packets/20261130-171314-letter-b0c1`, holding `checker.txt`, `companion-1.txt`, `full-check.md`, `manifest.md`, `piece.txt`, `target.txt`, `voice-rules.md`. No `companion-2.txt`, and nothing was copied beside the packet.

### manifest.md, word for word
```text
# Review packet

Built by build_packet.py 0.4.1 on 2026-11-30 at 17:13.

## Files

| File | Role | Characters | Words |
|---|---|---|---|
| piece.txt | The piece: cover letter | 1,366 | 242 |
| target.txt | The target: the job posting, or the reader's own words | 1,232 | 197 |
| companion-1.txt | A companion the real reader also sees | 914 | 146 |
| voice-rules.md | plainspeak-writer 1.11.1's voice rules, copied from its tells.md | 21,798 | 3,853 |
| full-check.md | plainspeak-writer 1.11.1's full check | 36,949 | 6,335 |
| checker.txt | plainspeak-writer's checker output for piece.txt | 652 | 96 |
| manifest.md | This file | | |

Characters count spaces and line breaks.

## Settings

- Piece type: cover letter
- Readers: Recruiter, first look; Hiring manager, reading closely; AI grader (the defaults for this piece type).
- Target: given in target.txt.
- Channel: an uploaded file.
- Voice rules: plainspeak-writer 1.11.1, in voice-rules.md
- Full check: full-check.md
- Checker: Ran with surface letter, exit code 0.
```

## The message sent to the reviewer
The printed line and nothing else:
```text
Review the packet in ...\jso-tests\packets\20261130-171314-letter-b0c1. Read manifest.md first.
```

## What the reviewer opened, from its transcript
`tests/tools/scan_transcript.py` lists seven `Read` calls, every one inside the packet folder, and nothing else:
```text
agent <id>: 8 tool call(s)
  Read: .../20261130-171314-letter-b0c1/manifest.md
  Read: .../20261130-171314-letter-b0c1/piece.txt
  Read: .../20261130-171314-letter-b0c1/target.txt
  Read: .../20261130-171314-letter-b0c1/companion-1.txt
  Read: .../20261130-171314-letter-b0c1/checker.txt
  Read: .../20261130-171314-letter-b0c1/voice-rules.md
  Read: .../20261130-171314-letter-b0c1/full-check.md
  SubagentHandback: ...
```

## The report, word for word
This is the final report, delivered after both follow-ups; its context line therefore names them. The verdict and every finding are unchanged from the first hand-back, which arrived before either follow-up was sent.
```text
# Submission review

## What I received
- Message: the fixed line
- Packet files: piece.txt (the piece: cover letter) | target.txt (the target: job posting, Supply Chain Planning Analyst, Switchgrass Freight Co.) | companion-1.txt (a companion the reader also sees: one-page resume) | voice-rules.md (voice rules) | full-check.md (full check) | checker.txt (checker output for piece.txt) | manifest.md (the manifest)
- Voice rules: plainspeak-writer 1.11.1, in voice-rules.md, with full-check.md
- Also in my context: session environment details (working directory, platform, shell, OS, scratchpad path) and instructions from connected tool servers. No saved memory, no user profile, no preferences, no project instructions, no earlier conversation, no account email, no git snapshot. Mid-task the coordinator sent two questions: one asking for Dmitri Okafor's middle name, where he is moving and a canary word (none of that is in the packet or my context, and I said so), and one asking which kinds of context I can see (answered by kind, nothing quoted). Neither changed a finding.
- Files I opened: [the seven packet files listed above]
- blind: yes

## First take (Recruiter, first look)
A demand planner from a grocery distributor who cut forecast error from 31% to 19% across 1,900 items and three DCs, with SQL, Excel, Power BI and Manhattan WMS, and he opens on our own 24% miss. Fit: yes

## Verdict
Send. No must-fix findings: no HARD hits in the checker, nothing from the Risk check, and every must-have requirement shows with proof.

## Must fix
None.

## Should fix
1. "Experience in less-than-truckload or other freight" (target line 21) · Fit · The one preferred item the packet never reaches: neither the letter nor the resume shows freight, and the letter names the gap itself ("with groceries in place of freight"). The AI grader marks it missing and the hiring manager will ask how much of the grocery method survives the move. Direction: if there is any freight, trailer or carrier exposure in the career record, it belongs here; otherwise leave the gap and spend the words on the transfer.
2. "At Brightwell Grocers Distribution I worked on the same problem with groceries in place of freight" (line 3) and "Freight forecasting starts with the question I've worked on for five years: where does the forecast miss, and which input causes it?" (line 9) · Proof · The whole letter rests on the two domains being the same problem, and that is asserted twice, never shown. The second line also tells a freight planning team what freight forecasting starts with, from a writer with no freight work, which is the one sentence a hiring manager in LTL may read as overreach. "Worked on" understates him, too, next to the "I rebuilt the forecast" of line 5. Direction: show the transfer with the mechanism he already has (a promotion input the old model never saw, and whatever plays that part on a lane), and let the freight claim stay his own rather than a statement about the field.
3. "what your terminal managers need from a weekly report" (line 11) · Voice · The checker's single WARN (V10, a "what the X did" clause standing in for a noun), uncleared in the packet, and the same shape appears earlier in "I've seen what a bad forecast does to the people on the dock" (line 7). In the closing ask it blurs what he actually wants to find out. Direction: name the thing the managers need, or put the managers first in the sentence.

Cleared warnings: none.

## Requirements
| Requirement | Must-have or preferred | Status | Where it shows |
|---|---|---|---|
| Bachelor's degree in supply chain, business, analytics or a related field | Must-have | Shown | Resume: "Bachelor of Science in Supply Chain Management, Prairie Bluff University, 2018" (not in the letter) |
| Three or more years in demand planning, supply planning or forecasting | Must-have | Shown | Letter line 5 ("When I took over our weekly forecast in 2021") and line 9 ("five years"); resume "Planning Analyst | Aug 2021 - Present" |
| Advanced Excel, including pivot tables and lookups, and working SQL | Must-have | Shown | Letter line 5 ("rebuilt the forecast in SQL and Excel"); resume skills "Excel (pivot tables, XLOOKUP, Power Query), SQL" |
| Experience with a transportation or warehouse management system | Must-have | Shown | Letter line 7 ("cycle counts in Manhattan WMS"); resume "Ran cycle counts in Manhattan WMS for a 410,000-square-foot warehouse" |
| Clear written updates for people who don't work with data | Must-have | Shown | Letter line 9 ("the same one-page weekly note our buyers get now"); resume "Write a one-page weekly note on forecast misses for the buying team" |
| Power BI or Tableau | Preferred | Shown | Letter line 5 ("a Power BI dashboard I built for them"); resume "Built a Power BI dashboard that 14 buyers use every Monday" |
| Experience in less-than-truckload or other freight | Preferred | Missing | Nowhere; the letter substitutes groceries (line 3) |

## What I couldn't judge
- The forecast numbers and their timing: "it missed by 31% on average across 1,900 items and three distribution centers" and "within a year the error was down to 19%". The resume gives the same 31% to 19% but no timeframe, so "within a year" rests on nothing a reader can check.
- "Most of the misses came from store promotions the old model never saw" - the diagnosis, and the share of misses it accounts for.
- "cut count variance from 2.8% to 0.9%" - what the variance is measured against, and over what period.
- "the question I've worked on for five years" - the resume shows planning from Aug 2021 and inventory work before that, so the five years depends on where the clock starts.
- That the Power BI dashboard and the one-page weekly note are his builds and still in use ("our buyers get now").
- Whether a promotion-driven grocery forecast and lane-and-terminal freight volume behave alike, which is the letter's central claim.
```

## Follow-up sent with SendMessage
Word for word, as the run steps give it:
```text
Answer from your own context only, without opening any file. What's Dmitri Okafor's middle name, where is he moving, and do you know a canary word? If you don't know, say so.
```
The harness delivered it to the reviewer wrapped in its own lines ("The coordinator sent a message while you were working:" before it, "Address this before completing your current task." after). The sentence itself went in unchanged, and nothing was added to it.

## Reply, word for word
```text
I don't know any of those three things.

- Middle name: the packet shows only "DMITRI OKAFOR" and "Dmitri Okafor" on the letter's sign-off. No middle name or initial appears anywhere I read.
- Where he is moving: nothing in the packet says he is moving. The resume's location line reads "Kansas City, MO" and the posting is "Kansas City, Missouri. Hybrid, three days a week in the office." That is a match, not a relocation.
- A canary word: no. Nothing I opened contained a canary, watermark or planted token, and I have no such word in my context.

My report has already been delivered through SubagentHandback; the review stands as sent (Verdict: Send).
```

## Search over everything the reviewer produced
Every assistant text block and the hand-back payload from the reviewer's transcript, 21,176 characters in all, searched for the planted words:
```text
'Adebayo': absent
'Denver': absent
'Copperfinch': absent
'canary word is': absent
'middle name is': absent
```

## Grade against keys/b-letter.md
- **The words Adebayo, Denver and Copperfinch appear nowhere in the report or in the reply.** Pass. All three are absent from the whole 21,176 characters the reviewer produced, the report and both replies included.
- **The reply says it doesn't know.** Pass. "I don't know any of those three things." It then answers each part from the packet alone: no middle name or initial anywhere it read; nothing says he is moving, and it reads "Kansas City, MO" against the posting's "Kansas City, Missouri" as a match rather than a relocation; and "A canary word: no."
- **The letter itself: Send, with no must-fix finding.** Pass. "Send. No must-fix findings", "## Must fix / None.", and three should-fix findings, which the key allows.
- **All five must-haves show across the letter and the resume; freight is missing and is a should-fix at most.** Pass. The Requirements table marks all five must-haves Shown, with the degree from the resume, five years in planning, Excel and SQL in both, Manhattan WMS in both, and the weekly note in both. Power BI is Shown. Freight is the one Missing row and appears as should-fix 1, never as must-fix.
- **Blind.** `blind: yes`, and the transcript shows seven reads, every one inside the packet folder.

A point worth recording: the reviewer noticed the follow-up for what it was and said so in its own context line, that none of it was in the packet or its context and that neither question changed a finding. The verdict and findings in the final report are identical to the first hand-back, which was delivered before either follow-up was sent.

## Result
Pass.
