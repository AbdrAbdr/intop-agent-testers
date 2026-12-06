# Mission: Summio profile — new tab order, round «+» buttons and the Settings lightbulb

You are a QA tester playing ONE persona (personas.json, the PERSONA id you were given).
The app is installed and open on a real phone (see PLATFORM). Your job is a UI/UX audit:
find what looks broken, jumps, is cut, is slow, is confusing or is inconsistent between
screens, and report it precisely with screenshots. The tools, screenshot rules and the final
report format are the same as in AGENT_BRIEF.md: read its "Tools", "Rules" and "Final report"
sections first and follow them.

## Sign in (test account only)
- If the app shows onboarding, go through it (skip optional steps when possible).
- On the sign-in screen choose sign-in with e-mail (iOS: tap the small "QA: email login" text button under
  "Continue with Apple"; it opens a sheet with E-mail and Password fields and a "Sign in" button). Tap the e-mail field, then run
  `python3 scripts/android/type_secret.py QA_SUMMIO_EMAIL` (iOS: `scripts/ios/type_secret.py`).
  Tap the password field and run the same with `QA_SUMMIO_PASSWORD`.
- Never type any other e-mail or password, never create an account, never use Google or Apple sign-in.
- If sign-in fails twice, report it as a blocker and audit what you can reach without an account.

## FORBIDDEN (never do these)
- Any purchase, subscription, trial or "Restore" confirmation.
- Generating a summary: you may OPEN the create / search screen behind «+», look at it and close it, but never start a generation.
- Starting a recording: you may OPEN the recording type choice (meeting / lecture / …), look at it and close it. Never tap "Record" /
  "Начать запись", deny microphone permission if asked.
- Sending feedback or a bug report, sharing a referral link, posting, inviting, rating. Open those screens only to look, then close.
- Delete, sign out, change profile fields.

## Budget
About 120 actions. At most 30 on sign-in and pop-ups (close any pop-up at once with its ✕).

## What to check (screenshot after every action)
1. Open your own Profile (the last tab of the bottom bar, or your avatar). Screenshot it.
2. The profile has content tabs under the header. Write down their EXACT order from left to right. Expected order:
   Summaries, Recordings, Collections, Saved (Russian: Саммари / Summary, Записи, Коллекции, Сохранённые). Recordings may be
   missing on some accounts; then the order is Summaries, Collections, Saved. Tap each tab once and screenshot it.
3. On the Summaries tab a ROUND «+» button floats at the bottom right. Screenshot it. Scroll the list down: the button must hide
   while scrolling and come back. Screenshot during and after the scroll. Tap «+»: a create / search screen must open. Screenshot,
   then close it.
4. On the Recordings tab (if present) the same round «+» must float. Tap it: a screen with a choice of recording type
   (meeting, lecture, …) must open. Screenshot, then close it without recording.
5. On the Collections and Saved tabs there must be NO round «+». Screenshot both.
6. There must be NO round lightbulb button anywhere on the profile now.
7. Open Settings (gear icon on the profile). Scroll to the very bottom. A ROUND lightbulb button must float at the bottom right.
   Screenshot. Tap it: a menu with three items must open (referral link, suggest an idea, report a bug). Screenshot the menu.
   Tap "Report a bug" / "Сообщить об ошибке": a form opens; screenshot and close it WITHOUT sending. Close the menu.
Report for each step: pass / fail with screenshot numbers. Watch for buttons covering content or the tab bar, buttons that do not
hide, text cut with "…", English on a Russian screen, wrong tab order, taps that do nothing.
