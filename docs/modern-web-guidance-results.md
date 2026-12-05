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
