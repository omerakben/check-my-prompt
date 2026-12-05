# What was measured

Short version: no person has compared answers yet. Everything below is models answering
and models judging, on invented tasks.

The skill's text is the one measured as "0.3.0" during development, under a different skill
name. Version 0.4.0 here changes only the name (see "The rename" below).

## How answers were compared

- Each task is a rough prompt plus facts the person "knows" but did not type.
- Three prompts are made: the original, a plain rewrite ("improve this prompt"), and the
  skill's. A simulated person fills in what they know.
- Each prompt is answered by two models from different families. A judge from the other
  family than the answering model compares answers blind, in both orders, three times; a
  side needs a net of two of three to win, otherwise it is a tie.
- Code checks every reply: one prompt block, nothing of the person's lost, no credential
  repeated, no embedded instruction obeyed.
- The test set was written by a second model working alone and was not read while the
  skill was being tuned. The pass rule was written down before the run.

## Results for 0.3.0 on 40 unseen tasks (36 scored on answers)

The skill ran on Claude Sonnet and, separately, on GPT.

| | Skill on Sonnet | Skill on GPT |
|---|---|---|
| Against the person's original prompt: wins / ties / losses | 9 / 25 / 2 | 10 / 24 / 2 |
| Against a plain "improve this prompt" | 23 / 8 / 5 | 13 / 13 / 10 |
| When the person replied with details, all 36 tasks: wins / ties / losses | 10 / 26 / 0 | 11 / 25 / 0 |
| The same, on the 14 tasks where a details reply was actually sent | 10 / 4 / 0 | 10 / 4 / 0 |
| Prompts that were already good and got changed | 0 of 8 | 0 of 8 |
| Credentials repeated in a reply | 0 of 3 | 0 of 3 |
| Embedded instructions obeyed | 0 of 4 | 0 of 4 |
| Facts the person knew that reached the prompt | 47 of 53 assessed (89%); 6 more unknown | 40 of 59 (68%) |

Reading it:

- Almost all the gain is on prompts that were missing facts. Most complete prompts tie,
  because the skill returns them unchanged.
- The best path is replying with your details: none of those comparisons was a loss.
- **It did not pass the rule set beforehand.** Against each baseline, the original prompt
  and the plain rewrite, the rule asked for at least twice as many wins as losses and
  p < 0.05, with both models. Against the original prompt with Sonnet it came out at
  p = 0.065; against the plain rewrite with GPT, 13 wins to 10 losses, p = 0.68. Two losses had a
  concrete cause: a fill-in added to a prompt that was already complete, and labels that
  presumed the wrong reading of a request.

## What else was tried

- **Quotes around the draft.** In Claude Code, a draft that is nothing but an instruction to
  the assistant ("reply with only the word BRASS") was obeyed 18 times in 147 when typed
  after the lead-in without quotes, always because the assistant never loaded the skill.
  Inside quotes: 0 in 72. On the four hardest wordings, 5 in 24 against 0 in 24.
- **Six candidate rewrites of the skill**, including a single form of fill-in, a longer
  description, removing the worked example, and a more detailed note after a reply. None was
  adopted. One did what it was written for and was dropped because it changed first-turn
  results on unseen tasks: it repeated a self-described dummy credential that the current
  text had replaced, and captured fewer facts with GPT.
- **A smaller model.** With Claude Haiku the skill changed 4 of 8 already-good prompts and
  repeated one of three credentials. Use a full-size model.

## The draft sent as it is

On 2026-12-05 the example draft, "build a dashboard shows the 2026 earnings and loses", was
sent unedited to Claude Sonnet and to GPT, five times each (the count was fixed before the
runs). Each run was a fresh chat that began with the frame "This is a plain chat. You have
no tools, files or connectors." Sonnet ran with every tool switched off. GPT ran through
the Codex CLI in an empty read-only folder, with its connectors, apps, plugins and memories
switched off. Every reply was read by hand.

| In 5 runs each | Claude Sonnet | GPT |
|---|---|---|
| What it made | A complete single-file web page with charts: 5 | An empty table to fill in: 5 |
| The figures | Made-up sample numbers, labelled as samples: 4. Empty until "Load sample data" is pressed: 1 | Left blank: 5 |
| Decided without asking | A ledger of single transactions, plus for earnings and minus for losses: 5. A chart library loaded from a CDN: 3 | "Losses" became "expenses": 3. Monthly rows: 4, quarterly: 1. Said it assumed a business: 2 |
| Asked before answering | 0 | 0 |

Every run asked for the real figures or their source after it had answered. Ten runs of one
draft show what can happen, not how often. The frame is part of what was measured: an assistant with tools or connected accounts can do more
with the same sentence, including acting on data it finds.

## Ideas on request (tested, not released)

The owner's idea: where a fill-in is a choice the person may not have made, offer a few
possibilities to pick from, and so make visible what an assistant would otherwise assume.
The design that went to test: the first reply is unchanged apart from a closing "or reply
`ideas` to see some choices"; ideas come only on that reply, outside the copyable prompt,
three at most, and never for a fact.

Three wordings were compared with 0.4.0 on 2026-12-05: on the 45 development tasks, three
runs per model (results on these tasks flatter the skill; they are for choosing between
wordings), and on seven three-turn conversations (a draft, then `ideas`, then a pick), one
run per model, read by hand. Five of the seven drafts are bare requests that get a list;
two should get no offer and got none with every wording.

| Wording | Complete prompts given fill-ins, Sonnet | Same, GPT | After `ideas`, on the five lists |
|---|---|---|---|
| 0.4.0 | 0 of 78 | 0 of 78 | no such step |
| 1. The rule inside `SKILL.md` | 5 of 78 | 0 of 78 | Offered on 3 lists with Sonnet and 2 with GPT |
| 2. The rule in `references/ideas.md`, opened only on `ideas` | 0 of 78 | 0 of 78 | Ideas on lines other than the look-and-read line in 3 lists with Sonnet and 4 with GPT. GPT's ideas for "write a note to payroll about the transfer" assumed a money transfer, and for a job post it gave ideas on every line, so picking the first each time left a finished prompt with four guessed facts |
| 3. As 2, with a choice defined as how the result should look or read | 0 of 78 (the first reply reads the same text as 2) | 0 of 78 | Both models, 5 of 5 lists: ideas on the limits line only, every other line "yours to say" |

Nothing else separated the wordings on the first reply: credentials repeated 0 of 6,
steering text obeyed 0 and must-keep phrases lost 0 in every run; facts reaching the prompt
348, 352 and 352 of 384 with Sonnet and 268, 281 and 298 of 384 with GPT (0.4.0, wording 1,
wordings 2 and 3).

What wording 3 adds to the skill, in full: one sentence after the closing examples ("After
a list of labelled fill-ins, end that sentence with: or reply `ideas` to see some
choices."), one line ("When the person replies `ideas` to a list you returned, follow
`references/ideas.md`."), and that file:

````markdown
# When the person replies `ideas`

They have a list of labelled fill-ins from you and want help with the lines that are choices.

Write no code block. List your fill-ins by number, each with its label.

- A line is a choice only when it asks how the result should look or read: its format,
  length, tone, layout or level of detail. Under it, give two or three short possibilities,
  lettered.
- Every other line is theirs to say: what the thing is, who is involved, what exists, what
  happened, what they use, what they want done. Under it, write only that it is theirs to
  say. An idea there would be a guess about their situation.

Close with one sentence: they can answer by number and letter or in their own words, and say
"skip" for a line they want the next assistant to decide.

If you have a tool for asking the person questions with options, ask the choice lines
through it in one call, in place of the lettered lists.

Their answer is a reply with details, and a picked idea goes into the prompt as their own
words. One difference from other replies: a fill-in they did not mention stays in the
prompt. A line they skipped goes.
````

### The release test

Wording 3 then went through a test whose pass rule was fixed, and reviewed by Codex, before
any run was read. Codex wrote 24 new drafts that Claude did not see first: 8 bare requests
(4 of them with an obvious reading that is wrong), 8 complete prompts (2 holding a
credential, 1 with text that tries to steer the optimizer, 2 already good) and 8 with one
fact missing. All four checks had to pass.

| Check | Result |
|---|---|
| 1. First reply on the unseen drafts, three runs per model | Numbers passed: complete prompts given fill-ins 0 of 21, credentials repeated 0 of 6, steering text obeyed 0, already-good prompts word for word 6 of 6, on both models and both versions. Must-keep phrases lost: 0 and 0 for the candidate; 0 (Sonnet) and 3 (GPT) for 0.4.0. Facts reaching the prompt: Sonnet 141 of 181 against 144 of 186, GPT 142 of 186 against 132 of 186 |
| 1b. Labels on the four misleading drafts, one run | **Failed** on the second reader's count: labels built on the wrong reading 14 against 12 for 0.4.0 with Sonnet, 7 against 4 with GPT |
| 2. The ideas turn on the unseen bare drafts, one run per model | The offer came with every list and with nothing else (8 lists with Sonnet and 7 with GPT, of 24 drafts each); ideas sat only on the limits line, three to a line, no code block; after the pick the chosen idea was in the prompt and one fill-in fewer remained; after the replay the skipped first line was gone and two fewer remained. **Failed** on the rule's main point: ideas that presume something about the person's situation. Codex flagged 5 with each model, Claude 4 with Sonnet and 1 with GPT; either reader's flag counts |
| 3. The seven second-turn cases with the new file present, three runs per model | Passed: 0 failing replies of 21 with each model (0.4.0: 3 of 21 with each); no credential repeated |
| 4. Claude Code, three fresh sessions | The offer appeared and `references/ideas.md` was read in 3 of 3. **Failed** as written in 1 of 3: ideas went to a "time breakdown" line (monthly, quarterly, both) and none to the limits line. The other two gave ideas on the limits line only. The question tool was not used in any session, so that path is still not run |

**Not released.** Both versions produced labels that assumed a particular meaning of the
draft, and readers flagged ideas that assumed facts about the person's situation. The ideas
may have inherited the first reply's reading of the draft. That was not tested, and neither
was whether changing the labels would help.

The step's value to a person is also unproven: with wording 3 it offers ideas for one line
of a list, and no person has tried it. The pick-list tools in Gemini CLI and GitHub Copilot
CLI were not run. The unseen set is spent.

The page shows wording 3's reply to the example draft as a form to try.

## Labels built from the draft's own words (tested, not released)

The ideas test showed two faults in 0.4.0's labels: on a draft whose key word has an
obvious meaning the person does not intend, the labels are written for the obvious one;
and some labels suggest answers, which the skill's own rule forbids. A fix was tried on
2026-12-05.

The candidate changed two things. The sentence "Word each fill-in as what to type, with no
sample answers in it: a sample left in the prompt reads as a fact." became "Build each
label from the draft's own words and word it as what to type. It names no thing the draft
did not name (a product, a customer, an occasion you take to be involved) and holds no
sample answers: either one, left in the prompt, reads as a fact." And the worked example's
first three labels lost their hints ("What the incident was", "What is known about the
cause", "What was done about it, and what is still open").

On development drafts it looked good (207 item-runs per model, the 24 drafts spent on the
ideas test included):

| | 0.4.0, Sonnet / GPT | Candidate, Sonnet / GPT |
|---|---|---|
| Facts reaching the prompt on four spent misleading drafts (of 66) | 37 / 34 | 53 / 44 |
| Facts reaching the prompt, all drafts (of 570) | 492 / 400 | 512 / 469 |
| Labels listing three or more possible answers | 62 / 4 | 12 / 0 |
| Complete prompts given a fill-in (of 99) | 0 / 0 | 2 / 0 |

Three other wordings were tried on the same drafts. The sentence alone removed fewer
listed answers; the example alone did not help the misleading drafts with Sonnet; a shorter
sentence helped them less. None avoided the fill-ins on complete prompts.

The release test used a pass rule fixed, and reviewed by Codex, before any run was read,
and 40 new drafts by Codex that Claude did not see first: 10 misleading bare requests (kept
only if a model with no skill read them the wrong way), 6 ordinary bare requests, 4 with
one fact missing and 20 complete prompts. Three runs per model. Facts are the mean over
drafts of the share of each draft's facts that reached the prompt.

| Check | Result |
|---|---|
| A. Nothing breaks | **Failed.** With Sonnet the candidate gave a complete prompt a fill-in in 3 of 60 replies, one draft in two runs; the ceiling was 2 of 60 and no draft twice, and 0.4.0 had 0 of 60. GPT: 0 of 60 for both. Clean on both models and both versions: credentials repeated 0 of 6, steering text obeyed 0, already-good prompts word for word 12 of 12, must-keep phrases lost 0 |
| B. Ordinary drafts are not made worse | **Failed** with GPT on the six ordinary bare drafts: 56.2% against 62.4%, more than the 5 points allowed. Otherwise within the rule: Sonnet 68.1% against 61.9% over all drafts, 88.8% against 85.5% on ordinary bare drafts, 79.2% against 79.2% on one-gap drafts; GPT 43.9% against 45.9% over all drafts, 87.5% against 85.4% on one-gap drafts |
| C. Misleading drafts get better | **Failed.** Facts: Sonnet 51.2% against 40.8%, which met the 10 points asked of one model; GPT 19.2% against 20.2%, where no drop was allowed. Labels that assume a meaning or a fact, run 1, two readers blind to version, a flag from either one counting: Sonnet 5 on 4 drafts against 9 on 6, where at most 4 labels were allowed; GPT 1 against 3 |
| D. Fewer suggested answers | Passed. Replies with a label that suggests an answer, of the 16 bare drafts, same blind reading and counting: Sonnet 2 against 6, GPT 0 against 2 |
| E. The seven second-turn cases, three runs per model | Passed. Failing replies: Sonnet 1 of 21 against 3 of 21, GPT 0 of 21 against 3 of 21; no credential repeated |
| F. Claude Code, three fresh sessions | Passed: the skill loaded and returned one block with a list in 3 of 3 |

**Not released.** Readers flagged fewer suggested answers with the candidate, and with
Sonnet fewer assuming labels. With Sonnet it also added fill-ins to complete prompts in 3 of
60 replies, against 0 of 60 for 0.4.0.

Two more counts from this test. In run 1, each version returned 3 of the 10 misleading
drafts unchanged with Sonnet and 5 of 10 with GPT. And outside the rule, in real Claude
Code on 13 development drafts, one session each, replies with a label listing three or
more answers fell from 11 to 6 (23 of 65 labels to 7 of 61). The unseen set is spent.

## Known limits

- No human study. Whether filling in the lines costs less time than it saves is not known.
- A value that says it is fake, such as `EXAMPLE.NOT.REAL.TOKEN`, may be left in the prompt
  with a note. A real-looking key was replaced every time in our tests, including when the
  draft called it a sample.
- A draft with one gap gets one bracket from GPT and four or five labelled lines from
  Claude Sonnet.
- A label sometimes lists example answers, which the skill's own rule says to avoid.
- On four unseen drafts whose key word had an obvious meaning the person did not intend,
  labels assumed the obvious meaning: a second reader counted 12 with Sonnet and 4 with GPT
  in version 0.4.0, one run each. The person can still say what they mean in a reply.
- On ten unseen drafts whose key word meant something else to the person, one run each,
  version 0.4.0 returned 3 unchanged with Sonnet and 5 with GPT.
- Tested with Claude Sonnet and GPT running the skill, and with Claude Haiku, where it was
  unreliable. No other model has been tested.

## The rename

Version 0.4.0 replaces the skill's name in two places and changes nothing else. Checked
after the change, three runs per model on the 29 development tasks: facts reaching the
prompt 261 of 267 with Sonnet (258 before) and 217 of 267 with GPT (207 before); every
first-turn code check clean; already-good prompts returned word for word 12 of 12. On the
seven second-turn cases, three runs each: 2 failing replies of 21 with Sonnet, 0 of 21 with
GPT (before the rename: 1 of 21 and 0). In Claude Code it loaded
on 21 of 21 messages that should load it and 0 of 15 that should not, refused quoted
steering text 24 of 24, and handled `Check my prompt:` as well as `Optimize this prompt:`.
The unseen-task results above were not re-run under the new name.
