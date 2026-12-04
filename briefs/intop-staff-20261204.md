# Brief: Intop Staff — demo mode, no sign-in (04.12)

Read AGENT_BRIEF.md first: its tools, rules and final report files all apply. Budget: about 40 actions, report-first: draft report.md and findings.json by action 20 and update them at the end. Screenshot after every action.

## Mode and safety
DEBUG build in a local demo (iOS `-uiPreviewWaiter`, Android `--es demo waiter`): a pretend server inside the app, no account, nothing leaves the phone. Writes may be refused locally (an error like «demo_read_only» after a write is expected, not a bug). Never type an e-mail or password; never press «Выйти»/«Sign out» or delete anything; deny camera permission.
Report text bugs as `TEXT[ru|uz|en]:` and layout/behaviour bugs as `UI:`; also hyphen-broken words, money split across lines, «UZS» instead of a word, raw keys, mixed languages, "Hermes"/"Гермес", cut text, controls hidden behind the bottom bar or keyboard, targets below about 44 pt / 48 dp (estimate).

## Path (waiter)
1. If permission/intro steps appear: read each, go through with «Позже»/«Дальше».
2. Tables / hall: open a table, open an order, add an item, change quantity, look at modifiers; send to the kitchen (demo).
3. Orders list: filters, one order card, «Просит счёт» if present; the bill / payment sheet (read; you may complete a demo cash payment).
4. Shift: start/finish dialogs — open and press «Отмена».
5. Profile: notification settings (scroll to the bottom), language, text size.
Android only, other roles (one screen each, read only): `adb shell am force-stop <pkg>; adb shell am start -n <pkg>/uz.intop.staff.MainActivity --es demo cashier` (also `kitchen`, `host`); find `<pkg>` with `adb shell pm list packages | grep intop`.

## Report
AGENT_BRIEF.md format: a section per screen with screenshot ids, then «Issues» most severe first, and NOT REACHED parts with the reason.
