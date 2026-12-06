# Mission: Summio brain trainers — re-check of fixed trainers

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

## Your trainers (re-check after fixes)
- Number Field / Числовое поле
- Route / Маршрут
- Center Focus / Центр внимания
- Next Step / Следующий шаг
- Knowledge Recall / Вспомни знания
- Addition Sprint / Сложение

## Speed rule for answers (important)
Rounds are timed (5–12 s). You are slow, so in a scored round take ONE screenshot to read the task and then tap your
answer as your very next action, without extra screenshots, element listings or thinking steps in between. If a round
still ends with "Time's up" / "Время вышло" before your tap, say so, but do not call it an app bug.

## What was fixed — check each point and say pass / fail with screenshot numbers
1. Time to answer. In the practice and the scored session you should now have enough time to read and answer
   (at least about 5 seconds per answer, practice much longer). Say if any round still ended before you could answer.
2. Practice. If you answer the practice wrong twice, the main button must let you go on to the scored session
   ("Start session" / "Начать сессию") instead of repeating the practice forever.
3. After an answer, the correct option is marked green with a tick and a wrong choice red with a cross.
   A wrong answer must NEVER show a green tick on your choice (Next Step was wrong here).
4. Number Field: the number to find is shown ONCE above the field; the field itself is shown once (not twice).
5. Route: only the cells of the route carry numbers 1, 2, 3…; no number appears twice on the field.
6. Center Focus: a row of five cells with an arrow in the middle one; the answer buttons are visible without scrolling.
7. Russian persona: the texts of the exercises (Knowledge Recall questions and passages) must be in Russian, not English.
8. Result screen: difficulty is shown as "N/10". On "Easy" it must stay between 1 and 4.
9. Catalog header: the count reads naturally (e.g. "Тренажёров: 31" / "Trainers: 31"), not "1 trainers".
10. On the trainer home map, every node shows its caption "Level N" / "Уровень N" fully, nothing cut at the bottom.

In the report give a short table: point / trainer | pass/fail | screenshots | what was wrong.

11. Feedback wording: a timeout shows "Time's up" / "Время вышло" and never says the answer was counted; a wrong answer
    shows "Incorrect" / "Неверно". The last round's button reads "See results" / "Смотреть итоги" and opens the results.
12. Grid trainers (Number Field, Route): after an answer the verdict strip and the main button are visible without scrolling.
13. Settings: close the trainers, open the profile, tap the gear. Open every settings group one by one (account, reading,
    notifications, privacy & security, app), screenshot each, go back. The app must not crash. Change nothing.
