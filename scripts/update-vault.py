#!/usr/bin/env python3
"""Preview or apply changes from Compass Template and the Compass plugin."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


STARTER_NOTES = {"01 Inbox/Входящие.md", "30 Work/Рабочие задачи.md", "60 Personal/About Me/Обо мне.md"}
AGENT_FILES = {"AGENTS.md"} | {
    f"copilot/copilot-custom-prompts/{command}.md"
    for command in (
        "Vault Resume", "Vault Work Task", "Vault Handoff",
        "Wiki Draft Article", "Wiki Propose Memory", "Wiki Personal Recommendation",
    )
}


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def managed(path):
    if path == "Старт.md":
        return True
    suffixes = {
        "00 Navigation/": {".md"},
        "90 System/": {".md"},
        "90 System/Templates/": {".md"},
        "90 System/Bases/": {".base"},
        "90 System/Design/": {".svg"},
        ".obsidian/snippets/": {".css"},
    }
    file = Path(path)
    return file.parent.as_posix() + "/" in suffixes and file.suffix in suffixes[file.parent.as_posix() + "/"]


def blobs(repo, ref, agent_files):
    for entry in git(repo, "ls-tree", "-r", "-z", ref).split(b"\0"):
        if not entry:
            continue
        metadata, raw_path = entry.split(b"\t", 1)
        mode, _, oid = metadata.split()
        path = raw_path.decode()
        include = managed(path) or path in STARTER_NOTES or (agent_files and path in AGENT_FILES)
        if mode in (b"100644", b"100755") and include:
            yield path, git(repo, "cat-file", "blob", oid.decode())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise SystemExit(f"Expected a regular file: {path}")
    return path.read_bytes() if path.exists() else None


def target(vault, relative):
    file = vault / relative
    if not file.resolve().is_relative_to(vault):
        raise SystemExit(f"Path resolves outside the vault: {file}")
    return file


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as file:
        temporary = Path(file.name)
        try:
            file.write(data)
            file.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=Path.home() / "obsidian/Personal")
    parser.add_argument("--compass", type=Path, default=Path(__file__).resolve().parents[2] / "compass")
    parser.add_argument("--base", help="Optional template Git ref known to match the vault before this update")
    parser.add_argument("--template-only", action="store_true")
    parser.add_argument("--agent-files", action="store_true",
                        help="Install missing AGENTS.md and Copilot commands once")
    parser.add_argument("--apply", action="store_true", help="Build Compass and apply the current update plan")
    args = parser.parse_args()
    template = Path(__file__).resolve().parents[1]
    vault = args.vault.expanduser().resolve()
    if vault == template or not (vault / ".obsidian").is_dir():
        parser.error(f"Expected a separate Obsidian vault: {vault}")

    state = target(vault, ".vault-template-state.json")
    saved = read(state)
    known = json.loads(saved) if saved is not None else {}
    if args.base:
        for path, content in blobs(template, args.base, args.agent_files):
            known.setdefault(path, digest(content))

    changes = []
    skipped = 0
    revision = git(template, "rev-parse", "HEAD").decode().strip()
    for path, content in blobs(template, revision, args.agent_files):
        file = target(vault, path)
        current = read(file)
        if current == content:
            known[path] = digest(content)
            continue
        if current is None and path in known:
            print(f"Keep local deletion: {path}")
            skipped += 1
        elif current is not None and (path in STARTER_NOTES or path in AGENT_FILES):
            # Remember that this user-owned file existed, even if it is later deleted.
            known.setdefault(path, digest(content))
            print(f"Keep existing file: {path}")
            skipped += 1
        elif current is None or known.get(path) == digest(current):
            print(f"{'Add' if current is None else 'Update'}: {path}")
            changes.append((path, current, content))
        else:
            print(f"Keep local edit: {path}")
            skipped += 1
    print(f"Compass Template {revision[:10]}: {len(changes)} changes, {skipped} local differences kept")

    compass = args.compass.expanduser().resolve()
    if not args.template_only:
        manifest_path = compass / "manifest.json"
        if not manifest_path.is_file():
            parser.error(f"Compass source is missing at {compass}. Use --compass or --template-only.")
        manifest = json.loads(manifest_path.read_text())
        if manifest.get("id") != "personal-compass":
            parser.error(f"Expected the Compass source repository: {compass}")
        print(f"Compass {manifest['version']}: test, build and deploy from {compass}")
    if not args.apply:
        print("Preview only. Use --apply to write changes.")
        return
    if not args.template_only:
        subprocess.run(["npm", "run", "deploy", "--", str(vault)], cwd=compass, check=True)

    backup_root = target(vault, ".vault-template-backup")
    backup = None
    if changes:
        backup_root.mkdir(exist_ok=True)
        backup = Path(tempfile.mkdtemp(prefix="update-", dir=backup_root))
    for path, before, content in changes:
        file = target(vault, path)
        if read(file) != before:
            print(f"Keep file changed during update: {path}")
            continue
        if before is not None:
            copy = backup / path
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(file, copy)
            atomic_write(file, content)
        else:
            file.parent.mkdir(parents=True, exist_ok=True)
            try:
                with file.open("xb") as new_file:
                    new_file.write(content)
            except FileExistsError:
                print(f"Keep file created during update: {path}")
                continue
        known[path] = digest(content)
    atomic_write(state, (json.dumps(known, ensure_ascii=False, indent=2) + "\n").encode())
    if backup is not None:
        print(f"Compass Template backup: {backup}")


if __name__ == "__main__":
    main()
