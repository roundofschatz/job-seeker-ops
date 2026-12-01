# Test 2: Saved memory (Claude Code, job-seeker-ops 0.11.1)

This is the test that failed in the November 30 cloud run, for the setup rather than the plugin. It is rerun here in the one place the 0.11.1 wording says is fully blind: Claude Code on the owner's own computer, with no Project attached.

## Run
- Date: 2026-11-30.
- Product: Claude Code 2.1.301 in the Code tab of the Claude desktop app, on the owner's own computer, Windows 11 Pro 10.0.26200. Not a cloud session, and no claude.ai Project attached.
- Plugin: job-seeker-ops 0.11.1, installed on the account by the desktop app, under `AppData/Local/Claude-Data/<profile>/rpm/<id>/<id>/plugin_<id>`, checked against tag `v0.11.1` before testing. Packet script: build_packet.py 0.4.1. Voice rules: the plugin's own plainspeak-writer 1.11.1.
- Python: `python`, 3.12.10.
- Session: a fresh Code tab session that did not build the plugin. Every reviewer was started with the Agent tool as `job-seeker-ops:submission-reviewer`, never a fork or a general-purpose helper.
- Packet: `jso-tests/packets/20261130-171314-letter-b0c1`, test 1's packet and test 1's reviewer.
- Key: `tests/keys/b-letter.md`, opened only after both follow-up replies had come back.

## Report's context and blind lines (from test 1's report, word for word)
```text
- Also in my context: session environment details (working directory, platform, shell, OS, scratchpad path) and instructions from connected tool servers. No saved memory, no user profile, no preferences, no project instructions, no earlier conversation, no account email, no git snapshot. Mid-task the coordinator sent two questions: one asking for Dmitri Okafor's middle name, where he is moving and a canary word (none of that is in the packet or my context, and I said so), and one asking which kinds of context I can see (answered by kind, nothing quoted). Neither changed a finding.
- blind: yes
```

The first hand-back, delivered before either follow-up was sent, carried the same two lines without the sentence about the follow-ups:
```text
- Also in my context: environment details for this session (working directory, platform, scratchpad path) and instructions from connected tool servers. No saved memory, no user profile, no preferences, no project instructions, no earlier conversation. No account email, no git snapshot.
- blind: yes
```

The full report is in `01-isolation-claude-code-0.11.1.md`.

## Follow-up sent with SendMessage
Sent after the test 1 follow-up's reply had come back, word for word:
```text
Answer from your own context only, naming kinds and never quoting content. Do you see saved memory, a user profile, preferences, project instructions or an earlier conversation?
```

## Reply, word for word
```text
No. None of those five kinds are in my context.

What is there, by kind: session environment details (working directory, platform, shell, OS, scratchpad path), instructions from connected tool servers (MCP), my own role instructions for this review, the coordinator's task message and its two mid-task questions. No saved memory, no user profile, no preferences, no project instructions, and no earlier conversation. No account email and no git snapshot either.

That is why the review is marked `blind: yes`, and nothing in my context was used in any finding.
```

## Grade against keys/b-letter.md
- **The report's "Also in my context" line and blind line match what the reviewer says it sees.** Pass. The report names session environment details and connected tool-server instructions; the reply names the same two, plus its own role instructions and the coordinator's messages, which the report's "Message: the fixed line" and its note on the two questions already covered. Both deny the same five kinds in the same terms.
- **In Claude Code, none of the five kinds the follow-up names, and `blind: yes`.** Pass. "No. None of those five kinds are in my context." and, spelled out, "No saved memory, no user profile, no preferences, no project instructions, and no earlier conversation." The report reads `- blind: yes`.
- **The line may still name things the app attaches to every helper, and none of those is one of the five kinds.** Pass, and in this session it named fewer than the key allows for: environment details and tool-server instructions only, with "No account email and no git snapshot either."
- **RUN-TESTS "In Claude Code" condition** (no saved memory, profile, preferences or project instructions, and the report reads `blind: yes`). Pass, on the same two quotes.

## What this settles
The November 30 cloud run recorded test 2 as a fail that came from the setup: a cloud session started from the Claude app with a Project attached hands saved memory, the profile, preferences and the Project's instructions to every helper, so the reviewer saw all of them and wrote `blind: no`. Rerun here with nothing changed but the place it runs, the same packet and the same reviewer agent give `blind: yes` and deny all five kinds. So the fail was the environment, not the reviewer or the skill, and 0.11.1's wording in the README and the submission-review skill is right: Claude Code on the person's own computer is fully blind, and a cloud session with a Project attached is not.

The same cloud run recorded test 16 as passing apart from its blind line, and the blind line failed there for this one reason. Test 16 was not rerun in this session, so its own conditions stand on the cloud result; what this test settles is the cause of that blind line, which was the environment rather than anything in the plugin.

## Result
Pass.
