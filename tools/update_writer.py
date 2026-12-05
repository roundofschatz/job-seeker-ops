#!/usr/bin/env python3
"""Move job-seeker-ops to plainspeak-writer's newest release, if it passes the tests.

    python tools/update_writer.py --repo ../plainspeak-writer [--ref v1.12.0] [--summary FILE]

The daily GitHub job (.github/workflows/update-writer.yml) runs this. It finds
plainspeak-writer's newest release tag (vX.Y.Z), or takes --ref, and does
nothing when the plugin already has that version or a newer one. Otherwise it:

1. copies the release into skills/plainspeak-writer with tools/sync_bundled.py,
   which records it in bundled.json,
2. moves the marketplace's plainspeak-writer entry, for installing it on its
   own, to the same version and tag, and has README.md name it,
3. raises the plugin's version one step and adds a CHANGELOG.md entry; or,
   when CHANGELOG.md opens with an "## Unreleased" entry, adds a line there and
   leaves the version alone, since a version bump would ship unfinished work,
4. runs the unit tests.

When they pass, the files are left changed for the job to commit, and
--summary gets the commit message. When they fail, every file goes back to how
it was and the script exits 1, so nothing is released and the job fails.

Exits 0 when it updated or there was nothing to do, 1 when the tests failed,
2 when it couldn't run. Standard library and git only.
"""
import argparse
import json
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))
import sync_bundled as sb  # noqa: E402

NAME = "plainspeak-writer"
COPY = REPO / "skills" / NAME
PLUGIN = REPO / ".claude-plugin" / "plugin.json"
MARKET = REPO / ".claude-plugin" / "marketplace.json"
README = REPO / "README.md"
CHANGELOG = REPO / "CHANGELOG.md"
FILES = (PLUGIN, MARKET, README, CHANGELOG, sb.MANIFEST)
TESTS = REPO / "tests" / "unit" / "run_tests.py"
COUNT = "<test count>"
TAG = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")


def vtuple(text):
    return tuple(int(x) for x in text.lstrip("v").split("."))


def newest_tag(repo):
    tags = [t for t in sb.git(repo, "tag", "--list", "v*").decode("utf-8").split() if TAG.match(t)]
    if not tags:
        raise sb.SyncError("plainspeak-writer has no vX.Y.Z release tags.")
    return max(tags, key=vtuple)


def bump(version):
    major, minor, patch = vtuple(version)
    return f"{major}.{minor}.{patch + 1}"


def headline(version):
    """plainspeak-writer's own one-line summary of a release, from its changelog in the copy."""
    text = (COPY / "CHANGELOG.md").read_text(encoding="utf-8")
    m = re.search(rf"^## v?{re.escape(version)}\b[ ·:-]*(.*)$", text, re.M)
    return m.group(1).strip().rstrip(".") if m else ""


def move_market_entry(old, new, tag):
    """Point the marketplace's own plainspeak-writer entry at the new release, keeping the file's layout."""
    text = MARKET.read_text(encoding="utf-8")
    start = text.index(f'"name": "{NAME}"')
    # The entry runs to where the next plugin's entry starts (an author's "name" doesn't count).
    others = [text.find(f'"name": "{p["name"]}"') for p in json.loads(text)["plugins"] if p["name"] != NAME]
    end = min([i for i in others if i > start], default=len(text))
    block = text[start:end]
    moved = block.replace(f'"version": "{old}"', f'"version": "{new}"', 1).replace(f'"ref": "v{old}"', f'"ref": "{tag}"', 1)
    if moved.count(new) < 2:
        raise sb.SyncError("the marketplace's plainspeak-writer entry doesn't state version and ref as expected.")
    MARKET.write_text(text[:start] + moved + text[end:], encoding="utf-8")
    json.loads(MARKET.read_text(encoding="utf-8"))


def move_readme(old, new):
    text = README.read_text(encoding="utf-8")
    pattern = rf"(\[{re.escape(NAME)}\]\([^)]*\) ){re.escape(old)}(?!\.?\d)"
    moved, n = re.subn(pattern, rf"\g<1>{new}", text)
    if not n:
        raise sb.SyncError(f"README.md doesn't name plainspeak-writer {old} the way the tests look for it.")
    README.write_text(moved, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--repo", required=True, help="a clone of plainspeak-writer with its tags")
    ap.add_argument("--ref", help="the release tag to move to (default: the newest)")
    ap.add_argument("--summary", help="write the commit message here when the update goes through")
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    try:
        tag = a.ref or newest_tag(repo)
        old = sb.read_manifest()["skills"][NAME]["version"]
        if vtuple(tag) <= vtuple(old):
            print(f"job-seeker-ops already has plainspeak-writer {old}, and the newest release is {tag}. Nothing to do.")
            return 0
        with tempfile.TemporaryDirectory() as d:
            saved = Path(d)
            for f in FILES:
                shutil.copy2(f, saved / f.name)
            shutil.copytree(COPY, saved / "copy")
            try:
                entry = sb.sync(NAME, repo, tag)
                new = entry["version"]
                move_market_entry(old, new, tag)
                move_readme(old, new)
                plugin_text = PLUGIN.read_text(encoding="utf-8")
                was = json.loads(plugin_text)["version"]
                said = headline(new)
                log = CHANGELOG.read_text(encoding="utf-8")
                head, sep, rest = log.partition("\n## ")
                if not sep:
                    raise sb.SyncError("CHANGELOG.md has no entries to add to.")
                pending = rest.startswith("Unreleased")
                checked = (f"- The unit tests: {COUNT} run, all pass, on {platform.system()} "
                           f"with Python {platform.python_version()}, by the daily update job.")
                if pending:
                    now = was
                    top, sep2, older = rest.partition("\n## ")
                    line = (f"- plainspeak-writer {new}, copied from its `{tag}` release (`{entry['commit'][:7]}`) by the "
                            f"daily update job, with the marketplace entry and README.md moved to it. "
                            + (f"Its own summary: \"{said}.\" " if said else "")
                            + f"The unit tests passed: {COUNT} run.")
                    CHANGELOG.write_text(f"{head.rstrip(chr(10))}\n\n## {top.rstrip(chr(10))}\n\n{line}\n"
                                         + (f"\n## {older}" if sep2 else ""), encoding="utf-8")
                else:
                    now = bump(was)
                    PLUGIN.write_text(plugin_text.replace(f'"version": "{was}"', f'"version": "{now}"', 1), encoding="utf-8")
                    body = (f"## {now} · plainspeak-writer {new}, from the daily update job\n\n"
                            f"plainspeak-writer {new}, copied from its `{tag}` release by the daily update job, which takes "
                            f"each new release once every unit test passes on it. "
                            + (f"Its own summary: \"{said}.\" " if said else "")
                            + f"Its changelog, in `skills/plainspeak-writer/CHANGELOG.md`, has the full list.\n\n"
                            f"Changed:\n\n"
                            f"- `skills/plainspeak-writer/`: the {new} copy, {len(entry['files'])} files from `{entry['commit'][:7]}`.\n"
                            f"- `bundled.json`: plainspeak-writer at {new}, commit `{entry['commit'][:7]}`, tag `{tag}`, with every file's hash.\n"
                            f"- `.claude-plugin/marketplace.json`: the plainspeak-writer entry, for installing it on its own, moves to {new} and its tag.\n"
                            f"- `.claude-plugin/plugin.json`: version {now}.\n"
                            f"- `README.md` names plainspeak-writer {new}.\n\n"
                            f"Checked:\n\n{checked}\n")
                    CHANGELOG.write_text(f"{head.rstrip(chr(10))}\n\n{body}\n## {rest}", encoding="utf-8")
                print(f"Copied plainspeak-writer {new}. Running the unit tests...", flush=True)
                tests = subprocess.run([sys.executable, str(TESTS)], capture_output=True, text=True)
                if tests.returncode != 0:
                    print((tests.stdout + tests.stderr)[-6000:])
                    raise RuntimeError("tests failed")
                ran = re.search(r"Ran (\d+) tests?", tests.stdout + tests.stderr)
                CHANGELOG.write_text(CHANGELOG.read_text(encoding="utf-8").replace(COUNT, ran.group(1) if ran else "all", 1),
                                     encoding="utf-8")
            except (RuntimeError, sb.SyncError, ValueError) as exc:
                for f in FILES:
                    shutil.copy2(saved / f.name, f)
                if COPY.exists():
                    shutil.rmtree(COPY)
                shutil.copytree(saved / "copy", COPY)
                if isinstance(exc, sb.SyncError):
                    raise
                print(f"TESTS FAILED on plainspeak-writer {tag.lstrip('v')}. Every file is back as it was, and nothing "
                      f"is released. job-seeker-ops stays on {old} until the failure above is fixed in plainspeak-writer "
                      f"or in this plugin.")
                return 1
    except sb.SyncError as exc:
        print(f"The update couldn't run, because {exc}", file=sys.stderr)
        return 2
    if pending:
        message = (f"plainspeak-writer {new}, waiting for the next release\n\nThe daily update job copied plainspeak-writer "
                   f"{new} ({tag}) and every unit test passed. CHANGELOG.md has unreleased work at the top, so the "
                   f"version stays {now} and this goes out with the next release.\n")
        print(f"UPDATED the copy to plainspeak-writer {new}. job-seeker-ops stays {now} because CHANGELOG.md has "
              f"unreleased work; it ships with the next release.")
    else:
        message = (f"{now}: plainspeak-writer {new}, from the daily update job\n\nThe daily update job copied "
                   f"plainspeak-writer {new} ({tag}), moved the marketplace entry and README to it, and every unit "
                   f"test passed.\n")
        print(f"UPDATED job-seeker-ops {was} -> {now}, plainspeak-writer {old} -> {new}.")
    if a.summary:
        Path(a.summary).write_text(message, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
