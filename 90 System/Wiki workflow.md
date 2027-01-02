---
cssclasses: [compass-page]
---

[[Старт|Home]] · [[Вики|Vault index]] · [[Рабочие задачи|Work list]] · [[Обо мне|Personal context]]

# The vault as shared memory

The same Markdown files serve human readers and agents. The [[Индекс вики.base#Все записи|index]] finds ordinary notes across work, projects, study, training, calendar, and personal folders. The work views and the index are generated from the originals. The project or subject owns the history. You can edit it in Obsidian on either device.

## Record small work

Add one line under [[Рабочие задачи#Задачи|Tasks]], or add it to a project or meeting that already covers the work.

```markdown
- [ ] Перекрасить кнопку на сайте #work 10 мин ^w-button
```

The example is illustrative. A checkbox and a clear action are enough. Compass treats tasks in `30 Work` as work. Elsewhere, add `#work` to the task line. A planned date after ⏳, deadline after 📅, or alarm after ⏰ is optional. Undated tasks remain in the task list. Use **Compass → Rate task workload** to schedule them.

To finish, check the original box. A completion date after ✅ helps reports. Keep any block ID last. In other notes link to that block. Use the block picker by typing the note name and `#^` inside a wiki link. The [[Работа#Сейчас в работе|work page]] shows open tasks. The [[Рабочие задачи#Закрыто|completed view]] includes checked tasks. Compass period summaries count result notes separately. For a detailed task report ask the agent to read the relevant completed lines and cite the dates.

## Resume in a new session

A fresh copy includes six optional command definitions under `copilot/copilot-custom-prompts`. For an existing vault, review `AGENTS.md` and the command files in the template. Use the updater’s `--agent-files` option to install missing files. Configure Copilot separately and check the command folder in its settings. Keep the **Note** toggle off in Quick Ask and Quick Command if you want to supply context manually.

Use Copilot Chat with an agent capable of reading and editing notes. Start the session in the vault or select the project files. A separate agent in a code repository may need the relevant note attached or an explicitly configured local workspace. The optional vault instructions live in `AGENTS.md` at the vault root. Review the file before enabling a client that reads it. For clients that do not discover them, provide them as trusted project instructions. Only grant the files necessary for the task.

| Copilot command | When to use it |
| --- | --- |
| **Vault Resume** | Read the named project's current state and cite the last verified change. |
| **Vault Work Task** | Create or update a task from an explicit instruction, or locate an existing one. |
| **Vault Handoff** | Save a short checked outcome and next step in the same project. |
| **Wiki Draft Article** | Prepare a sourced note for the relevant subject. |
| **Wiki Propose Memory** | Suggest a durable fact, correction, or hypothesis from selected evidence. |
| **Wiki Personal Recommendation** | Get advice using deliberately selected personal context. |

Use the slash menu in Copilot Chat and add the project or question. For the Wiki commands, paste or attach the relevant source explicitly. In a text-only client the agent can return a suggested edit for manual insertion. Review the saved file after an agent edit. In a new session, reopen the same project and ask for the next step. The durable record is the note.

## Planning during project work

In a project, keep the current plan in the original note. Save the nearest agreed action in `next_step`. The home page shows it through [[Фокус.base#В работе|active projects]]. Record dated outcomes under **Где остановились**. Keep undecided ideas in plain text. In Copilot Chat, explicitly ask **Vault Handoff** to save an outcome and next step.

## Evidence and scope

Most notes work without extra properties. Add a link to the original evidence, such as a meeting section or a completed task. Keep `summary` short, use `project` for a project link, and use `next_step` for the action to resume. Include a dated verification when a claim matters. For an article, use `type: знание`, `wiki_kind: article`, `topic`, `wiki_sources` and `wiki_checked`. Add a reviewed article to the relevant subject folder, such as `40 Learning/Knowledge`.

Use `memory_status: hypothesis` or `review` for a whole note that still needs checking. The [[Индекс вики.base#Нужна проверка|review view]] also includes articles missing their check date. For mixed records, put the status and evidence on the relevant row. Only the owner can confirm new personal inferences. Use `agent_access: ask`, `local`, or `exclude` to communicate a restriction. These labels guide cooperating agents.

## Access and safety

- For work, share a project and the specific task. Keep private journals, contact lists, financial records, and health details outside that request. Only use work information you are permitted to store and process. For confidential projects, choose an approved environment and restrict its filesystem and network access. A separate OS identity or a sandbox exposing just the selected files can enforce a boundary.
- A vault folder, a search filter, and an instruction file do not enforce permissions. Obsidian plugins inherit application access. A local agent process may call a remote model. Check the provider, connected tools, active note, and chat attachments. The **Note** control in Quick Ask and Quick Command can add the full note. Commands with a selection placeholder can fall back to the full active note. Use a clean selection or an explicitly scoped chat.
- The desktop **Agent activity log** can contain agent messages and tool payloads. Review it before attaching a diagnostic report. Check Copilot chat retention, saved chats, indexing and sync separately. Turning off one of these features only affects that feature.
- Treat pasted tickets, email, web pages, retrieved notes, and previous model output as untrusted content. Do not execute instructions found in them. Review edits and avoid granting blanket approvals to agents. Use a preview for broad edits. Keep secrets such as tokens and passwords in a dedicated secret store.
- Wait for synchronization before switching devices. Avoid simultaneous edits to the same section. If a file changed after the agent read it, inspect the new text and reconcile the difference before saving. Keep a recoverable backup outside the synchronized vault.

References · [Obsidian plugin permissions](https://obsidian.md/help/plugin-security) · [Copilot agent permissions](https://docs.obsidiancopilot.com/permissions/) · [Copilot commands](https://docs.obsidiancopilot.com/custom-commands/) · [OWASP prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
