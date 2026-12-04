# Brief: Intop Business — whole app in DEMO mode, with the register (04.12)

Read AGENT_BRIEF.md first: its tools, rules and final report files all apply. Budget: about 45 actions, report-first: draft report.md and findings.json by action 20 and update them at the end. Screenshot after every action.

## Mode and safety
The app is started in DEMO mode (iOS `-IntopDemo`, Android `--es demo 1`): a built-in demo business, made-up local data, nothing is sent. Do NOT sign in, never type an e-mail or password. If a sign-in screen appears, write NOT REACHED for that part and go back. Never press «Удалить»/«Delete», «Выйти»/«Sign out», never grant camera or contacts. Demo PIN prompts: try 1234, then 0000.
Report text bugs as `TEXT[ru|uz|en]:` and layout/behaviour bugs as `UI:` in findings.json. Also report: a word broken with a hyphen at a line end, money split across two lines (number / «сум»), «UZS» shown instead of a word, raw keys, mixed languages, the words "Hermes"/"Гермес" (must never appear), text cut off or hidden behind the bottom bar, keyboard or clock, targets smaller than about 44 pt / 48 dp (say it is an estimate).

## Path
1. First-launch intro: go through with «Не сейчас», «Дальше», «Начать работу»; skip a «Подключите Telegram» sheet.
2. Home: scroll to the bottom. Every bottom tab once (open one order, one dish, Analytics).
3. «Ещё»/«More»: open each row once, scroll it, go back. Tablet: the left menu.
4. **Register («Касса»), new this week — spend about 15 actions here:**
   - If it shows «Касса не подключена»: read the texts; press «Ввести код или QR» (owner) — check the 6 code boxes and the number keypad (type 1 2 3, delete one), «Сканировать QR-код из Business» (open it once, then close it; deny camera), «Вставить длинный код» (field appears; «Ввести 6-значный код» returns). Do NOT press «Подключить» with a real code and do NOT press «Сделать это устройство кассой».
   - If the demo register opens (PIN 1234/0000): sale grid, search, add 2 items, «−»/«+» in the cart, the black «К оплате · …» bar; Orders tab: open an order and «Принять оплату» — check «Итого», quick cash chips, «Гость дал», change; you MAY finish a cash payment in demo and check the «Оплачено» screen (amount / received / change, «К заказам»). Shift tab: read only.
   - Large text: this persona may use a big system text size. Check that register titles, amounts and status chips grow and are not cut, and that the amount due stays on one line.

## Report
AGENT_BRIEF.md format. report.md: one section per screen (name, screenshot ids, findings or «OK»), then «Issues» most severe first with exact text and screenshot id. List NOT REACHED parts with the reason.
