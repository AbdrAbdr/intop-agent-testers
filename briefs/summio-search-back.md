# Mission: targeted check of Summio Back navigation from search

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

## FORBIDDEN (never tap these, even to "check" them)
- Any purchase, subscription, trial, "Buy", "Subscribe", "Upgrade", "Restore" confirmation.
  You may OPEN the paywall to look at it, then close it.
- Any generation: "Create", "Generate", new summary, audio, podcast, comic, flashcards, test,
  YouTube link, PDF/photo import, the "+" create flow beyond looking at its first screen.
- Delete, archive, clear history, sign out, delete account, change any setting or profile field.
- Posting or sending anything: comments, chat messages, group messages, voice messages,
  ratings, likes on other people's content, sharing, inviting, reporting.
- Starting a voice recording or granting the microphone (deny it if asked).
Reading, scrolling, opening screens and going back are always fine.

## Steps (about 15 actions, screenshot after each)
Use the SYSTEM Back button (Android navigation bar / `scripts/android` back key), not the in-app arrow, unless a step says otherwise.
1. Open Search (magnifier tab). Type "NVIDIA" and wait for results.
2. Tap "Open ›" on the ready summary card. The summary screen opens (do NOT tap Create / Generate).
3. Press the system Back once. Expected: the search results for "NVIDIA" are shown again (not the Feed).
4. Tap the Feed tab (book icon), then tap the Search tab (magnifier). Expected: the Search screen opens, not a summary.
5. Repeat steps 1–4 once more, then close and relaunch the app and repeat steps 1–4 a third time.
6. Finally open a summary from the Feed, press the system Back once: the Feed must be shown with the same scroll position.

In the report give, for each step and each repetition: pass / fail, screenshot numbers, and what exactly was shown.
