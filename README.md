# Compass Template

An Obsidian starter vault for planning, work, learning, fitness, and personal notes. The vault navigation and note templates are in Russian. The blue-gray CSS snippet works in light and dark mode.

## Open the vault

Open the template as a vault to explore it, or copy it to a new folder for personal use. Open `Старт.md` in Reading view and use the Getting Started link. Daily Notes, Templates, and Bases can be used without installing Compass.

## Use the vault as shared memory

Open `00 Navigation/Вики.md` to find projects, notes, decisions, and material due for review. Keep a task in its project or add a checkbox to `30 Work/Рабочие задачи.md`. Use `#work` outside the work folder. Set `next_step` in a project to show its next action on the home page. A dated entry under **Где остановились** lets another session resume from the same note.

The template includes an empty personal context page, optional agent instructions, and six Copilot commands. Review `AGENTS.md` before using an agent that loads it automatically. In Copilot Chat, use the slash menu to choose **Vault Resume**, **Vault Work Task**, or **Vault Handoff**. Attach only the sources needed for the request. The [workflow guide](90%20System/Wiki%20workflow.md) covers the other commands, manual editing, and access boundaries. The template supplies no model credentials or plugin settings.

Keep the working vault separate from the public template checkout. Use a copy for personal notes, task history, and agent chats.

## Install the two projects

- `~/projects/obsidian/compass-template` contains the starter vault and the update script.
- `~/projects/obsidian/compass` contains the Compass plugin source. Run `npm install` there once to install its build dependencies.
- `~/obsidian/Personal` contains your notes, installed plugins, and Obsidian settings.

Clone the projects side by side if you want to update a personal vault from source.

```bash
mkdir -p "$HOME/projects/obsidian"
cd "$HOME/projects/obsidian"
git clone https://github.com/yolona-oss/compass-template.git
git clone https://github.com/yolona-oss/compass.git
npm --prefix compass install
```

## Update an existing personal vault

Commit your template changes before running the updater. The script reads the committed version of the template and builds Compass from the current source checkout. Run these commands on the desktop with Git, Python 3.10 or later, Node.js 22 or later, npm, and zip installed.

```bash
cd "$HOME/projects/obsidian/compass-template"
python3 scripts/update-vault.py
python3 scripts/update-vault.py --apply
```

The first command lists the proposed template changes. The second runs the Compass tests and installer, copies eligible template changes, and records the applied template hashes. Use `--vault /path/to/vault` or `--compass /path/to/compass` for custom locations. Use `--template-only` to skip Compass. For an existing vault based on a known template commit, use `--base <commit>` on the first update to recognize files that still match that commit.

The updater manages the home page, navigation, system documentation, note templates, Bases, design assets, CSS snippets, and the Compass release files. It keeps local edits and previously tracked local deletions. Existing files that differ from both the target and the recorded template are listed for manual review. Template files removed upstream stay in the vault. The updater leaves personal records, course material, existing inbox entries, and sync settings alone.

The updater keeps using `.vault-template-state.json` to recognize previously installed template files. Template backups go into `.vault-template-backup`. Plugin backups go into `.compass-backup`. Restart Compass after updating, then let your existing sync finish before reopening it on Android. Enable the vault CSS snippet in Appearance if needed.

### Starter notes and optional agent files

The updater creates missing starter pages for the inbox, work tasks, and personal context once. It preserves existing copies and remembers tracked deletions. The default update skips agent instructions and Copilot commands. To include them, review the files and run the preview followed by the same command with `--apply`.

```fish
python3 scripts/update-vault.py --template-only --agent-files
python3 scripts/update-vault.py --template-only --agent-files --apply
```

This option only adds missing files. Existing instructions, commands, and tracked deletions are preserved. Compare future prompt revisions manually. Install and configure Copilot separately. The updater leaves the vault's model, sync, and plugin preferences alone.

For a fresh Compass installation, build the plugin and copy the three release files using the [Compass installation guide](https://github.com/yolona-oss/compass#install).
