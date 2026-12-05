# job-seeker-ops: rules for Claude

## Where this repo lives

GitHub is the master copy. Work happens in Claude's cloud sessions, started from Ryan's phone or the desktop app. Ryan's computer only pulls a backup; never work on that copy. If this session is running on Ryan's computer instead of in the cloud, say so before changing anything and offer to move it to the cloud.

## Git

- Commit and push to main when a piece of work is done, with a plain message.
- Push before you stop. Work that isn't pushed is lost when the cloud session ends.
- Big files (video, InDesign, Photoshop, the work corpus, past-job files) live in Google Drive, not git.
- Paths use forward slashes from the repo root. No C:\ paths.
- New repo? Add a line for it to repos.txt in the ops repo, so Ryan's computer backs it up.

## The bundled copies

`skills/plainspeak-writer/` and `skills/resume-ops/` are exact copies of releases from their own repositories. Never edit them here. A daily GitHub job (`.github/workflows/update-writer.yml`) takes each new plainspeak-writer release through `tools/update_writer.py` and pushes to main only when every unit test passes, so pull before you push. When the plugin starts to rely on something new in plainspeak-writer (a step, a file, a checker option), add a test for it to `tests/unit/test_writer_fits.py`, so a release that drops it can't get through.
