# Brief: Intop POS desktop, demo — payment, orders, shift, tables, waiter (07.12)

Read AGENT_BRIEF.md first for the report format only: its phone tools do NOT apply here.
You drive a desktop app, the INTOP POS (cash register + waiter), already running in a
window on a real desktop (OS and screen size are in your task line). Tools, nothing else:
- See: `python scripts/desktop/screen.py results/<PERSONA> <NN>` (NN = 01, 02...). Read the PNG.
- Click what you see: `python scripts/desktop/click.py img X Y [double|right]` with X Y read ON THE IMAGE
  (the script converts them; do not multiply yourself). Scroll: `python scripts/desktop/scroll.py img X Y down|up [n]`.
  Aim at the centre of a button's label. If a click lands on the wrong element, look at the printed click-space point.
- `python scripts/desktop/key.py enter tab esc ctrl+a F11 ...` - `python scripts/desktop/type.py "text"` (click the field first)
- `python scripts/desktop/type_secret.py QA_NAME` only if a QA_* login is named in the task (not in demo).
Screenshot after EVERY action and look at it before the next. Budget: about 70 actions. Keep notes.md updated after every step. Write report.md and findings.json NO LATER than action 70: if you are cut off before they exist, the whole run is lost. Skip steps rather than skip the report.
Write only under `results/<PERSONA>/`. `<PERSONA>` is in your task line (like `linux-dmitri`).

## Mode
The app runs in `--demo` mode: fake data, no server, no credentials, no network. If a PIN is
asked for staff sign-in, try `1234`. The language and theme are set by the launch flags; do not
change them except where a step below says so. NEVER touch real printers, cash drawers or payments:
printer settings are only OPENED and read (do not press print, test print or save).
Demo payments are fine to complete: they are fake and local.

## Walk through, in this order (screenshot each screen)
Sign-in and adding dishes were checked yesterday: do them quickly, do not explore them.
1. Sign in as «Дилшод К.» with PIN `1234` (typing the digits on the keyboard works). If a shift must be opened, open it.
2. Add two dishes sold by the piece (not «Шашлык из баранины», it asks for a weight), e.g. «Плов чайханский» twice and «Самса».
3. Pay: press «Оплата». Look at every payment method shown. Pay CASH: enter a sum bigger than the total (a quick-sum button or the keypad), check the change, confirm. Look at the «paid» screen, then go back to a new sale. The cart must be empty now.
4. Second sale paid by CARD (or the second method offered), demo. Then a third sale: «На кухню» instead of paying, if offered.
5. Orders: the list, every filter, open the order you just made, look at its actions (do not cancel).
6. Shift: the summary (X report). Open «close the shift» only to read it, then go back without closing.
7. Tables: the hall plan, open a table, add a dish, send it; if «add a table» is offered, open it and cancel.
8. Waiter: switch the staff member (lock / «Сменить») to a waiter (any «официант»), PIN `1234`, take an order for a table and send it.
9. «More»: open every entry once (printer settings: read only), then back.

## Check on every screen
- Layout at THIS screen size (in the task line): is the window bigger than the screen, cut or
  overlapping text, buttons off-screen, unreadable contrast in this theme, tiny hit targets.
  Once, press F11 to toggle full screen and look again at the sale screen; press F11 again to go back.
- Text and translation: untranslated or mixed-language labels, raw keys (like `nav_group_hall`),
  wrong plurals or numbers, wrong currency format (the UI shows a word or symbol like "сум", never a
  code like "UZS"), the words "Hermes" or "Гермес" (must never appear). Report each as TEXT with
  the screen, the language and the exact text.
- Behaviour: keyboard focus, Tab and Enter work, Esc closes sheets, no frozen screen, crashes
  (screen.py says "app process: NOT RUNNING" if it died).
- Platform feel: the window title bar, shortcuts (copy and paste, F11), fonts that look wrong on THIS OS.

## Report
Format of AGENT_BRIEF.md (`report.md` + `findings.json`), with `screen` names from the walk above
and titles prefixed `UI:` or `TEXT[ru|uz|en]:`. In report.md add the OS and screen size, which of the 9 steps
you could NOT reach and why, and one line saying whether clicks and typing worked. If a click seems to do nothing,
click once more at the centre of the label text before reporting it, and say in the finding that you retried.
