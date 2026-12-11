"""Publish the tracked lecture sources from GitHub to the existing Overleaf project."""
import argparse
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "urca-lecture1.tex",
    "urca-lecture2.tex",
    "urca-preamble.tex",
    "urca-appendix.tex",
    "lecture_notes.tex",
    "saturation-pgf.tex",
    "figures/contact-ladder.pdf",
    "figures/du-mismatch.pdf",
    "figures/interference.pdf",
    "figures/landau-masses.pdf",
    "figures/propagator-enhancement.pdf",
    "figures/spectra.pdf",
)
# Files that GitHub no longer has and that the sync deletes from Overleaf.
REMOVED = (
    "urca-talk.tex",
)


def git(directory, *args):
    environment = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    return subprocess.check_output(["git", "-C", directory, *args], env=environment)


def setting(name):
    try:
        return git(ROOT, "config", "--local", "--get", f"overleaf.{name}").decode().strip()
    except subprocess.CalledProcessError:
        raise SystemExit(f"Missing local Git setting overleaf.{name}.") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Publish the displayed changes")
    args = parser.parse_args()
    remote = setting("remote")
    baseline = setting("baseline")
    git(ROOT, "fetch", "--quiet", "origin", "main")
    source = git(ROOT, "rev-parse", "FETCH_HEAD").decode().strip()

    with TemporaryDirectory(prefix="urca-overleaf-") as directory:
        target = Path(directory)
        git(target, "clone", "--quiet", "--", remote, ".")
        head = git(target, "rev-parse", "HEAD").decode().strip()
        tracked = set(git(target, "ls-files", "-z").decode().strip("\0").split("\0"))
        payload = {name: git(ROOT, "show", f"{source}:lectures/talk/{name}") for name in FILES}
        changed = [name for name, content in payload.items()
                   if name not in tracked or (target / name).read_bytes() != content]
        removed = [name for name in REMOVED if name in tracked]
        try:
            edited = set(git(target, "diff", "--name-only", "-z", baseline, head, "--", *FILES, *REMOVED)
                         .decode().strip("\0").split("\0"))
        except subprocess.CalledProcessError:
            raise SystemExit("Overleaf baseline is absent from the project's history. Review it before syncing.") from None
        conflicts = [name for name in changed + removed if name in edited]
        if conflicts:
            raise SystemExit("Review these Overleaf edits before syncing: " + ", ".join(conflicts))

        print(f"GitHub source: {source[:8]}")
        if changed:
            print("Files to publish:")
            for name in changed:
                print(f"  {name}" + ("" if name in tracked else " (new)"))
        if removed:
            print("Files to delete from Overleaf:")
            for name in removed:
                print(f"  {name}")
        if not changed and not removed:
            print("Overleaf already matches the GitHub lecture files.")
        if not args.apply:
            return

        if changed or removed:
            for name in changed:
                (target / name).parent.mkdir(parents=True, exist_ok=True)
                (target / name).write_bytes(payload[name])
            if changed:
                git(target, "add", "--", *changed)
            if removed:
                git(target, "rm", "--quiet", "--", *removed)
            git(target, "commit", "--quiet", "-m", f"Sync lecture sources from urca-research {source[:8]}")
            git(target, "push", "--quiet", "origin", "HEAD")
            head = git(target, "rev-parse", "HEAD").decode().strip()
            remote_head = git(target, "ls-remote", "origin", "HEAD").decode().split()[0]
            if remote_head != head:
                raise SystemExit("Overleaf HEAD changed during verification; rerun the preview.")
            print(f"Verified Overleaf commit: {head[:8]}")
        git(ROOT, "config", "--local", "overleaf.baseline", head)


if __name__ == "__main__":
    main()
