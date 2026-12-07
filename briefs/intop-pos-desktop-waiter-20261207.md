# Brief: Intop POS desktop, demo — card payment recheck, waiter, «More» (07.12, evening)

Read AGENT_BRIEF.md first for the report format only: its phone tools do NOT apply here.
You drive a desktop app, the INTOP POS (cash register + waiter), already running in a
window on a real desktop (OS and screen size are in your task line). Tools, nothing else:
- See: `python scripts/desktop/screen.py results/<PERSONA> <NN>` (NN = 01, 02...). Read the PNG.
- Click what you see: `python scripts/desktop/click.py img X Y [double|right]` with X Y read ON THE IMAGE
  (the script converts them; do not multiply yourself). Scroll: `python scripts/desktop/scroll.py img X Y down|up [n]`.
  Aim at the centre of a button's label. If a click lands on the wrong element, look at the printed click-space point.
- `python scripts/desktop/key.py enter tab esc ctrl+a F11 ...` - `python scripts/desktop/type.py "text"` (click the field first)
Screenshot after EVERY action and look at it before the next. Budget: about 70 actions (this OVERRIDES the 30 in AGENT_BRIEF.md). Keep notes.md updated after every step.
Write report.md and findings.json NO LATER than action 70: if you are cut off before they exist, the whole run is lost.
Skip steps rather than skip the report. Write only under `results/<PERSONA>/`. `<PERSONA>` is in your task line (like `linux-dmitri`).

## Mode
The app runs in `--demo` mode: fake data, no server, no credentials, no network. Staff PIN in the demo: `1234`.
The language and theme are set by the launch flags; do not change them. NEVER touch real printers, cash drawers or payments:
printer settings are only OPENED and read (do not press print, test print or save). Demo payments are fake and local.

## Walk through, in this order (screenshot each screen)
Cash payment, orders, the shift report and the hall plan were checked today: do NOT test them again.
1. Sign in as «Дилшод К.» (cashier), PIN `1234` (typing the digits on the keyboard works). If a shift must be opened, open it.
2. Card payment (fixed today, check it): add «Плов чайханский», press «Оплата», pick the card terminal method
   («Терминал» / «Terminal»). First press «Оплачено картой» WITHOUT typing a code: nothing must be paid and no error must
   appear. Then type a terminal code, e.g. `4821` (keypad or keyboard), and press «Оплачено картой». Expected: the «paid»
   screen, then a new empty sale. Report the exact text if it fails.
3. Waiter: switch the staff member (the lock or «Сменить» / change user) to a waiter: «Бехзод» (Behzod) or «Нигора» (Nigora), PIN `1234`.
   Other demo people have other roles and their own PINs on purpose: do not report their PIN being refused.
   Look at what the waiter sees (there must be no payment). Open a table, add two dishes, send them to the kitchen.
   Open the same table again: the dishes sent must be there. Try to find a way to pay as the waiter: there must be none.
4. Switch back to the cashier. Open the table the waiter used and look at its order and its actions (do not pay or cancel).
5. «More» (or «Ещё» / «Yana»): open EVERY entry once, look, and go back (printer settings: read only, do not press print or save).
   Note any entry that opens nothing, freezes, or has no way back.
6. Lock the terminal (the lock button) and sign in again as the cashier.

## Check on every screen
- Layout at THIS screen size: window bigger than the screen, cut or overlapping text, buttons off-screen,
  unreadable contrast in this theme, tiny hit targets.
- Text: untranslated or mixed-language labels, raw keys (like `nav_group_hall`), wrong plurals or numbers,
  a currency code like "UZS" instead of a word or symbol, the words "Hermes" or "Гермес" (must never appear).
  Report each as TEXT with the screen, the language and the exact text.
- Behaviour: Esc closes sheets and pages, Enter confirms, no frozen screen, crashes
  (screen.py says "app process: NOT RUNNING" if it died).

## Report
Format of AGENT_BRIEF.md (`report.md` + `findings.json`), with `screen` names from the walk above and titles prefixed
`UI:` or `TEXT[ru|uz|en]:`. In report.md add the OS and screen size, which of the 6 steps you could NOT reach and why,
the result of step 2 in one line, and one line saying whether clicks and typing worked. If a click seems to do nothing,
click once more at the centre of the label text before reporting it, and say in the finding that you retried.
