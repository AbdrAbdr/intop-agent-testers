# Mission: targeted check of Summio search result cards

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
1. Open Search (magnifier tab). Type "Supertrainer" or "Супертренажёр" and wait up to 10 seconds for results.
2. Look at the summary cards for books. Each book card should show: a small cover on the left; to its right a small
   label "Book" / "Книга", a bookmark icon and "Open ›" on the same line; under that the author, one line of facts
   (minutes · pages · ≈ hours), and an orange "Time saved …" line. Under the cover: the full title (never cut with "…")
   and a short description of at most two lines. Report anything cut, overlapping, misaligned or in the wrong language.
3. Clear the field and type "NVIDIA". Check a YouTube card the same way: a wide video thumbnail, a small red play mark
   with "YouTube", bookmark and "Open ›", channel/author, minutes, time saved.
4. Scroll the results 2 screens. Note if any card shows two buttons (both "Create" and "Open") for the same book,
   or a cover that does not match the title.
5. Tap "Open ›" on one ready summary card: the summary screen must open (do NOT tap Create / Generate). Go back.
6. Tap the bookmark on one card, check it fills, tap again to undo it.

7. Type "Mysl" slowly so the suggestions list appears under the field. Press the system Back button once
   (keyboard closes). The suggestions list must disappear and the filter chips and results must be fully visible.
8. Search "Atomic habits" and look at book cards WITHOUT a ready summary (section for creating a new summary):
   each must show a cover image or a book icon, never an empty grey tile.

In the report give, for each step: pass / fail, screenshot numbers, and what exactly was wrong.
