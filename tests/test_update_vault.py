"""Run the committed-file updater against small, disposable vaults."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORK = "30 Work/Рабочие задачи.md"
PROFILE = "60 Personal/About Me/Обо мне.md"
INBOX = "01 Inbox/Входящие.md"
POLICY = "AGENTS.md"
COMMANDS = "copilot/copilot-custom-prompts"
PROMPT = f"{COMMANDS}/Vault Resume.md"
HOME = "Старт.md"


class UpdateVault(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.repo = Path(temporary.name) / "template"
        self.vault = Path(temporary.name) / "vault"
        (self.vault / ".obsidian").mkdir(parents=True)
        self.script = self.repo / "scripts/update-vault.py"
        self.script.parent.mkdir(parents=True)
        shutil.copyfile(ROOT / "scripts/update-vault.py", self.script)
        for name in (WORK, PROFILE, INBOX, POLICY, HOME):
            (self.repo / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, self.repo / name)
        shutil.copytree(ROOT / COMMANDS, self.repo / COMMANDS)
        (self.repo / COMMANDS / "Unlisted.md").write_text("private command")
        (self.repo / "30 Work/Private.md").write_text("private record")
        self.git("init", "--quiet")
        self.commit()

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
                        "-c", "commit.gpgsign=false", *args], cwd=self.repo, check=True)

    def commit(self):
        self.git("add", ".")
        self.git("commit", "--quiet", "-m", "Update fixture")

    def update(self, *options):
        return subprocess.check_output(
            [sys.executable, self.script, "--vault", self.vault, "--template-only", *options],
            text=True,
        )

    def test_preview_and_opt_in(self):
        preview = self.update()
        self.assertIn(WORK, preview)
        self.assertNotIn(POLICY, preview)
        self.assertEqual(list(self.vault.iterdir()), [self.vault / ".obsidian"])
        self.update("--apply")
        for name in (INBOX, WORK, PROFILE, HOME):
            self.assertEqual((self.repo / name).read_bytes(), (self.vault / name).read_bytes())
        for name in (POLICY, COMMANDS, "30 Work/Private.md"):
            self.assertFalse((self.vault / name).exists())
        self.update("--agent-files", "--apply")
        self.assertTrue((self.vault / POLICY).exists())
        self.assertTrue((self.vault / PROMPT).exists())
        self.assertEqual(len(list((self.vault / COMMANDS).glob("*.md"))), 6)
        self.assertFalse((self.vault / COMMANDS / "Unlisted.md").exists())
        self.assertIn("0 changes", self.update("--agent-files"))

    def test_keep_existing_notes_instructions_and_deletions(self):
        for name in (WORK, PROFILE, POLICY, PROMPT, HOME):
            path = self.vault / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("owner edits")
        self.update("--agent-files", "--apply")
        for name in (WORK, PROFILE, POLICY, PROMPT, HOME):
            self.assertEqual((self.vault / name).read_text(), "owner edits")
        for name in (PROFILE, PROMPT):
            (self.vault / name).unlink()
        self.update("--agent-files", "--apply")
        for name in (PROFILE, PROMPT):
            self.assertFalse((self.vault / name).exists())

    def test_upstream_change_only_updates_managed_files(self):
        self.update("--agent-files", "--apply")
        for name in (WORK, PROFILE, POLICY, PROMPT, HOME):
            (self.repo / name).write_text("new version")
        self.commit()
        self.update("--agent-files", "--apply")
        for name in (WORK, PROFILE, POLICY, PROMPT):
            self.assertEqual((self.vault / name).read_bytes(), (ROOT / name).read_bytes())
        self.assertEqual((self.vault / HOME).read_text(), "new version")
        backups = list((self.vault / ".vault-template-backup").glob("*/" + HOME))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_bytes(), (ROOT / HOME).read_bytes())


if __name__ == "__main__":
    unittest.main()
