# Mission: targeted check of Summio reader, tablet chat panel and feed pill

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

## Steps (about 30 actions, screenshot after each)
1. Cold open: right after sign-in and again after relaunching the app, look at the top of the feed
   for a small pill "Updating feed" / "Обновляем ленту" (or "New posts" / "Новые посты"). Note if the screen stays
   white or empty for more than 2 seconds before cards appear.
2. Open the book "Супертренажёр для мозга" (Charles Phillips). Use Search: type "Супертренажёр" and open
   the ready summary card (do NOT tap Create / Generate). On the summary screen tap Read / Continue / Читать / Продолжить.
3. Reader: wait up to 20 seconds. Report exactly what you see: text, a spinner, or a black/white empty screen,
   and how long it took. Scroll 3 pages. Look for raw markers such as "SUMMIO-ANSWER", "<details>", "[!", "{{" in the text.
4. Open the table of contents (menu or contents button). Check that every chapter title is shown in full
   (no "…", no cut words, no cut last row), then pick a chapter.
5. Tablet only (iPad or unfolded/large Android screen): on the right edge of the reader, under the notes tab,
   there is a round chat button ("Show chat" / "Показать чат"). Tap it. A chat panel for this book should open on
   the right while the text stays on the left. Check: panel width, nothing cut, text still readable, the close (X) works,
   reopening keeps the chat. Do NOT type or send anything in the chat. If there is no such button, say so.
6. Phone only: confirm the same chat button is NOT shown (the reader keeps its normal layout).

In the report give, for each step: pass / fail, screenshot numbers, and what exactly was wrong.
