# Cyber Guardian — Classroom Cybersecurity Games

A small set of browser-based games built for an elementary-school career day
talk on what an Information Security engineer actually does. Designed to be
projected in a classroom: big fonts, bright colors, audience votes out loud,
teacher clicks to reveal.

**Audience:** roughly grades 2–5 (ages 7–11).
**No install. No internet. No accounts.** Just open the HTML file in a browser.

---

## Quick start (the easy way)

1. Download `Cyber_Guardian_Game.html`.
2. Double-click it. It opens in your default browser.
3. Project your browser. Press **F11** for fullscreen.

That's it.

---

## What's inside

| # | Game | What it teaches | How a class plays it |
|---|---|---|---|
| 1 | **Password Power** | Why long, silly passwords beat short "clever" ones | Type a password, watch the live crack-time meter |
| 2 | **Phish or Real?** | Spotting trick messages (urgency, prizes, password requests) | Read the bubble, class votes Phish/Real, click to reveal |
| 3 | **Sneaky Questions** | Why pets', schools', and parents' info are *password reset* answers | Read the question, class votes Share/Don't Share |
| 4 | **Spot the Odd One** | Anomaly detection — the actual day-job of a detection engineer | 5 tiles, find the one that doesn't fit the pattern |

Each game has a built-in scoring screen at the end and a "Play Again" button.

---

## Files in this repo

- **`Cyber_Guardian_Game.html`** — the main thing. All 4 games, one file, no dependencies.
- **`Cyber_Guardian_Game.py`** — an older Python/tkinter version. Only has games 1 and 2.
  Useful if you want a no-browser option, but the HTML is the full set.
- **`Cyber_Guardian_Career_Day.pptx`** — an **example deck**, used as the source talk.
  It includes two "MY STORY" slides that are personal anecdotes; you'll want to
  replace those with your own story before presenting. Treat the deck as a
  template / reference, not something to use verbatim.

---

## Running tips for the classroom

- **15 minutes is tight for all 4 games.** Pick 2–3. Suggested combos:
  - *Younger classes:* Password Power + Phish or Real (the visuals carry it).
  - *Older classes / more discussion:* Password Power + Sneaky Questions.
  - *"What does a cyber person actually do all day?":* Phish or Real + Spot the Odd One.
- **Vote first, click second.** The teaching moment is the class committing to an
  answer before the reveal — don't let the loudest kid call it.
- **Read the feedback line aloud after each reveal.** That's where the lesson is.
- **Password Power chips.** The preset password buttons (`cat`, `password`,
  `Spot2024`, `MyDog8AteThePizza!`) build the strong-vs-weak narrative — start
  with `cat`, end with the long silly one.

---

## License

Released under **Creative Commons Attribution 4.0 (CC BY 4.0)**. See `LICENSE`.

Short version: use it, modify it, share it, even commercially — just credit the
original. Perfect for teachers swapping the slides for their own stories.
