# Mission: Summio brain trainers — logic re-check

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
- Any purchase, subscription, trial, "Buy", "Subscribe", "Upgrade", "Restore" confirmation (you may look at a paywall, then close it).
- Any summary generation, "Create", "Generate", the "+" create flow.
- Delete, sign out, delete account, change profile fields. Turning notifications on: if a trainer schedule asks for
  notification permission, choose "Don't allow" / "Не разрешать".
- The microphone: never tap "Explain aloud" / "Объясни вслух" and deny microphone permission if asked.
- Posting, sharing, inviting, rating.
Playing trainers, choosing difficulty, starting/finishing sessions, opening and closing screens is the job and is fine.

## Budget
You have about 200 actions. Spend at most 30 on sign-in, pop-ups and onboarding; close any pop-up (streak, comics,
what's new) at once with its ✕. Most of your actions belong to the trainers.

## How to reach the trainers
1. Open the Feed tab (first tab). A ROUND button with a 3D figure floats just above the tab bar on the right
   (accessibility label "Open training" / "Открыть тренировку" or similar). Tap it.
2. If a trainer onboarding appears, go through it (pick any days / time for the schedule, deny notifications), or tap
   "Skip" / "Пропустить". The trainer home opens full screen: a horizontal map of levels and a "Full catalog" /
   "Весь каталог" button. It closes ONLY with the ✕ in the corner.
3. Tap "Full catalog" / "Весь каталог". Category chips sit on top; the trainers are listed below. Scroll to find each
   trainer of your list (names in English / Russian are given).

## For EACH trainer in your list (screenshot after every action)
a. Open it. Read the instructions screen. If there is a difficulty choice pick "Easy" / "Лёгкая".
b. A trainer goes in three stages: "Start demo" / "Начать демо" (watch), then "Practice" / "Практика" (not scored),
   then the scored session. Go through all three stages, always pressing the main button at the bottom, until the
   scored session's result screen ("Session complete" / "Сессия завершена"). Do not stop after the demo.
c. Really play: follow the on-screen task and answer as correctly as you can for at least 3 rounds or until the
   session ends by itself. Take a screenshot of every round.
d. Look at the result screen (score, time, "Next trainer"). Then go back to the catalog with Close / ✕ / Back.
Report for each trainer: pass / fail and the screenshot numbers. Watch for: crash or freeze, timer that does not move
or ends too early, taps that are not registered or register on the wrong cell, a correct answer counted as wrong (or
the opposite), instructions you could not understand, text cut with "…" or overlapping, English text on a Russian
screen (or the opposite), bad / machine-like translation, controls hidden under the keyboard or the tab bar,
result numbers that make no sense, a way out that does not work.

## Your trainers
- Logic Grid / Логическая сетка
- Meaning and Form / Значение и форма
- Quick Compare / Быстрое сравнение
- Tap in Order / Нажимай по порядку
- Knowledge Recall / Вспомни знания

## Speed rule for answers (important)
Rounds are timed (5–15 s). You are slow, so in a scored round take ONE screenshot to read the task and then tap your
answer as your very next action, without extra screenshots, element listings or thinking steps in between. If a round
still ends with "Time's up" / "Время вышло" before your tap, say so, but do not call it an app bug.

## Screenshots to keep for every trainer
Take screenshots of: the instructions screen, the demo while the cue is shown ("Watch" / "Смотри"), the moment you
answer ("Respond" / "Ответь"), the feedback after an answer, and the result screen.

## General checks (every trainer)
G1. The round card and grid stay in the same place between "Watch", "Respond" and "Feedback" (nothing jumps under your finger).
G2. The same task never appears twice in a row.
G3. You always understand what to do: the task text matches what is on screen, and the answer you need was shown to you.

## What was changed — check each point and say pass / fail with screenshot numbers
L1. Logic Grid: a 3x3 grid of symbols with one "?" is DRAWN; the four answers are symbols; the right answer is not always
    in the same place. On a harder level the pattern uses three symbols.
L2. Meaning and Form: a word (for example UP / ВВЕРХ) and an arrow. Roughly half the rounds the word and the arrow agree.
    The words are clear directions (no BACK / FORWARD, no НАД / ПОД).
L3. Quick Compare: two numbers and the answers <, =, >. Note whether "=" is ever the right answer.
L4. Tap in Order: the task says the numbers will hide; after they hide you tap the cells from the lowest to the highest.
L5. Knowledge Recall: a passage is shown, then a question about THAT passage; the question is not the same generic
    sentence every round; while waiting it says "Keep it in mind" / "Удержи в памяти".
