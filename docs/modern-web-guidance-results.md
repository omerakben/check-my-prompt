# Web work log

## 2026-12-05: first version of the site page (`docs/index.html`)

New page, so there is no "before". One static HTML file, inline CSS, about 40 lines of
script for the copy buttons, no dependencies, no network requests.

Guides consulted (modern-web-guidance, skill version 2026_11_09-5bcc021b): `dark-mode`,
`copy-button`.

Checked in the Claude desktop app's built-in browser (Chromium), page served from
`python3 -m http.server` on localhost:

| Check | Result |
|---|---|
| Console errors on load | none |
| Horizontal page scroll at 938 px and at 375 px | none; code blocks scroll inside their own box |
| Light and dark, following the system setting | both render; text and link colours change with it |
| Copy buttons | four, each 56 x 29 px, each with its own accessible name ("Copy the example draft", ...) |
| Copy, failure path | shown as "Copy failed" beside the button, focus stays on the button, button not disabled |
| Copy, success path | NOT verified: the test pane refuses clipboard writes started by script |
| Keyboard | code blocks and table regions are focusable so they can be scrolled; not walked through by hand |

Not measured: LCP, CLS, interaction latency (a 14 KB static page; no traces taken), screen
readers, Safari, Firefox, a real phone.

## 2026-12-05: phone layout, a measured record and a try-it form

Reported from a real phone (iPhone, Chrome): the two example blocks showed half lines,
because long lines scrolled sideways inside their box.

Guides consulted (modern-web-guidance, skill version 2026_11_09-5bcc021b; a newer skill
file exists and was not installed): `forms`, `form-factor-adaptation`.

What changed:

- Code blocks wrap (`white-space: pre-wrap; overflow-wrap: anywhere`) and are no longer tab
  stops, since they no longer scroll. Copy still copies the original text.
- New table "What happens if you send the draft as it is".
- New form "Being tested": four text fields, and one line with three ideas behind a native
  `<details>`. Radios, not a drop-down, because the guide says to show two to five exclusive
  options as radio buttons. Text controls are at least 1rem so iOS does not zoom, and
  controls are 44 px tall on touch screens.

Checked in the Claude desktop app's built-in browser (Chromium), page served from
`python3 -m http.server` on localhost:

| Check | Before | After |
|---|---|---|
| Example blocks wider than their box at 375 px | at least 2 of 4 (the two in the phone screenshot; not re-measured in the pane) | 0 of 5 |
| Page scrolls sideways at 375 px | no | no |
| Console errors on load | none | none |
| Text field height and font size at 375 px with a touch pointer | no form | 44 px, 17 px |
| Typing a line, picking an idea, typing over a pick, "let the next assistant decide" | no form | each updates the prompt as expected; the status line counts the open lines |
| "Let the next assistant decide" on a line (a checkbox on every line, after Codex's review) | no form | the line leaves the prompt and the count of open lines drops |
| Markup typed into a field (`<b>x</b>`) | no form | shown as text; no element created |
| Light and dark | both render | both render, form included |

Not measured: a real phone after the change, Safari, Firefox, screen readers, keyboard
walk-through by hand, the Copy success path (the pane refuses clipboard writes), LCP, CLS,
interaction latency.
