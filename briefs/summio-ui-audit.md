# Mission: UI/UX audit of Summio (book and video summaries app)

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

## Screens to audit (in this order, about 45 actions in total)
1. Feed: scroll several cards, open category pills, open one summary card.
2. Summary detail: header, cover, the three bottom pills (Read / Listen / Discuss), scroll down.
   Open "Listen" only to look at what it shows, then close it without choosing anything.
3. Reader: open "Read", scroll a few pages, open the table of contents, go back.
4. Search: type a well-known book title (e.g. "Atomic Habits"), look at the result cards
   (cover size, one card per book, editions, "ready" label). Do NOT start a generation.
5. Chats: the list, the Chats/Groups pills, the filter and search. Open one existing chat and
   look at it (do not send). Check that the last rows are not hidden under the bottom tab bar.
6. Profile: activity and journal card, tabs, then Settings (look only).
7. Trainer / training entry if present on the tab bar (look at the home of it only).

## What to look for on every screen
- Layout on THIS device: cut or overlapping text, elements under the notch, the home bar or
  the bottom tab bar, horizontal overflow, misaligned icons, empty gaps.
- Jumps: content that moves after it appears, flicker, images that stay blank for seconds
  (note roughly how long), skeletons that never finish.
- Speed: a tap that takes more than about 1 second to change the screen.
- Text: untranslated strings, mixed languages, raw keys (like `feed.title`), truncated words,
  wrong plural forms, especially in the persona's language.
- Large text size and dark mode (if the persona uses them): unreadable contrast, clipped labels.
- Consistency: the same kind of button looking different on different screens.
- Accessibility: controls with no name, tiny touch targets (see AGENT_BRIEF.md).

In the report, name the screen for every issue, and say if it repeats on several screens.
