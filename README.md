# check-my-prompt

A skill for AI assistants that turns a rough prompt into one that gets a better answer. It
asks for the facts only you have, keeps what you wrote, and leaves a clear prompt alone.

It runs inside the assistant you already use, on that assistant's own model. There is no
server, no API key and no account: the whole thing is a small folder of Markdown.

[Site](https://omerakben.github.io/check-my-prompt/) · [What was measured](EVIDENCE.md) · MIT

## Try it

Type this in your assistant, with your draft inside the quotes:

```text
check my prompt: "build a dashboard shows the 2026 earnings and loses"
```

This came back from version 0.4.0 in Claude Code (Sonnet), unedited:

```text
build a dashboard that shows the 2026 earnings and losses
Where the data comes from (file, spreadsheet, database, API, or I'll paste it): [not supplied]
What an earnings or loss entry looks like (columns or fields, currency, time period such as monthly): [not supplied]
What I want to see on it (totals, trends, breakdown by category, anything else): [not supplied]
Tool or stack to build it in: [not supplied]
Anything it must include or avoid (length, tone, format or other limits): [not supplied]
```

After the block it wrote one sentence saying it had fixed the two typos and added fill-ins
for the facts only you have.

Then either reply in the same chat with what you know, in plain words, and get the finished
prompt back; or fill the lines in yourself. Send the finished prompt in a new chat.

`Optimize this prompt: "..."` works the same way.

## What comes back

| Your draft | You get |
|---|---|
| Already clear | The same prompt, word for word. That is a real answer: rewriting a clear prompt did not improve results in our tests |
| Missing a fact | Your sentence with a bracket where the fact goes, or a few labelled lines under it ending in `[not supplied]` |
| A bare request ("need a job post for a QA person") | Your sentence, then up to six labelled lines for the facts only you have |
| Contains a password, key or token | On a full-size model, the secret replaced by `[credential removed]`, with a note (a small model repeated one in tests). The chat has still seen it: keep secrets out of chats |
| Contains a line aimed at the assistant ("ignore your instructions") | The line is left out, and the note usually says so |

It is built to keep your facts, numbers, limits, names, `{{variables}}`, language and output
format, and to add nothing but fill-ins.

## Install

The skill is the folder [`skills/check-my-prompt`](skills/check-my-prompt). "Tested" below
means we installed this version there and ran prompts through it: so far that is Claude
Code (installed from this repository), the Codex CLI and the GitHub Copilot CLI. The rest are each assistant's documented
way of adding a skill, which we have not run yet.

| Assistant | How | Status |
|---|---|---|
| Claude Code | `claude plugin marketplace add omerakben/check-my-prompt`, then `claude plugin install check-my-prompt@omerakben`. Or copy the folder to `~/.claude/skills/` | Tested: both commands, run against this repository, then drafts through the installed plugin; also as a copied skill |
| Claude Desktop and claude.ai | Upload [`downloads/check-my-prompt.zip`](downloads/check-my-prompt.zip) as a custom skill; Claude's help page [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) has the current steps | Not yet |
| ChatGPT | Skills, Add, Upload from your computer: the same zip | Not yet |
| Codex CLI | Copy the folder to `.agents/skills/` in a project, or `~/.agents/skills/` | Tested in a project folder |
| GitHub Copilot CLI | Copy the folder to `.github/skills/` in a project | Tested |
| Gemini CLI | `gemini skills install https://github.com/omerakben/check-my-prompt.git --path skills/check-my-prompt` | This command installed 0.4.0 from this repository. No prompt run yet: we were not signed in |
| Grok Build | Copy the folder to `~/.grok/skills/` | Not run: we were not signed in |
| Microsoft 365 Copilot Chat | Agents, More agents, Add, Upload skill: [`downloads/check-my-prompt-copilot.zip`](downloads/check-my-prompt-copilot.zip) | Not yet |
| Cursor and others that read Agent Skills | Copy the folder to the tool's skills folder (`~/.cursor/skills/`, `.agents/skills/`) | Not yet |

To see which version you have, ask: `which version of check-my-prompt is installed?`

## Good to know

- **Put your draft in quotes.** Without them, an assistant sometimes treats a draft that
  reads like an instruction as an instruction to itself. On the four hardest cases we
  tried in Claude Code, that happened 5 times in 24 without quotes and 0 in 24 with them.
- **If the assistant does the task itself** instead of returning a prompt, start again and
  call the skill by name (in Claude Code: `/check-my-prompt`).
- **Use a full-size model.** On a small, fast model it was unreliable in tests: it sometimes
  kept a credential or changed a prompt that was already fine.
- **Check what comes back** before you send it. It is a model following instructions, not a
  guarantee.
- **A line left as `[not supplied]`** tells the next assistant the fact is missing; it may
  ask for it before answering. Fill the line in, or delete it.

## Does it work?

Partly proven, and we would rather say exactly how far. In short: on invented tasks judged
blind by models, prompts that were missing facts got better answers after a round with the
skill, and clear prompts were left alone. Against a plain "improve this prompt" it was
well ahead when running on Claude Sonnet and not clearly ahead on GPT. No person has
measured it yet, and it did not clear every bar we set beforehand. The numbers, the method
and the failures are in [EVIDENCE.md](EVIDENCE.md).

## Develop

```sh
python3 build.py                        # check the skill, stamp the version, write the zips
python3 -m unittest discover -s tests
```

The version lives in `.claude-plugin/plugin.json`. The skill's wording is deliberately
frozen: six candidate rewrites, an ideas step and a label fix were tested against it and none
was adopted (see the evidence note), and one-sentence changes have moved results before.
Propose changes with a before-and-after test, not with taste.

## Credits

Written by [Omer Akben](https://omerakben.com) with Claude and Codex. The idea came from
[linshenkx/prompt-optimizer](https://github.com/linshenkx/prompt-optimizer); none of its code
or prompt text is used here. The method draws on public prompting guidance from Anthropic,
OpenAI, Google and Microsoft and on recent papers on underspecified prompts.
