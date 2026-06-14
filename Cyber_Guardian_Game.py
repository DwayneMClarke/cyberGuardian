#!/usr/bin/env python3
"""
Cyber Guardian - Career Day classroom game
Two modes for an elementary audience, designed to be projected:
  1) Password Power  - type a password, watch the "crack time" react live
  2) Phish or Real?  - show a message, class votes, click to reveal + keep score

Runs with only Python's built-in tkinter. No internet, no install needed.
    Run it:   python3 Cyber_Guardian_Game.py     (Windows: python Cyber_Guardian_Game.py)
    Fullscreen: press F11  |  Exit fullscreen: press Esc
"""

import tkinter as tk
from tkinter import font as tkfont
import string

# ---------- look ----------
NAVY   = "#111634"
NAVY2  = "#1B2150"
CYAN   = "#22D3EE"
LIME   = "#A3E635"
YELLOW = "#FACC15"
CORAL  = "#F87171"
GREEN  = "#16A34A"
RED    = "#DC2626"
WHITE  = "#FFFFFF"
MUTED  = "#9AA0C8"


def human_time(seconds):
    """Turn a number of seconds into a kid-friendly phrase."""
    if seconds < 1:
        return "less than 1 second!", CORAL
    units = [
        (60, "seconds"), (60, "minutes"), (24, "hours"),
        (365, "days"), (100, "years"), (10_000, "centuries"),
    ]
    val = seconds
    name = "seconds"
    for factor, nxt_name in units:
        if val < factor:
            break
        val /= factor
        name = nxt_name
    if name in ("years", "centuries") and val > 1000:
        return "millions of years!", GREEN
    return f"about {val:.0f} {name}", (GREEN if name in ("years", "centuries", "days") else CORAL)


import math

# Passwords a bad guy literally tries first — these are cracked instantly
# no matter how "complex" they look.
COMMON = {
    "password", "password1", "123456", "12345678", "qwerty", "abc123",
    "letmein", "iloveyou", "admin", "welcome", "monkey", "dragon",
    "football", "princess", "sunshine",
}


def crack_estimate(pw):
    """Rough, illustrative crack-time estimate (NOT real cryptography).
    Returns (seconds, score 0-100, is_common)."""
    if not pw:
        return 0.0, 0, False
    if pw.lower() in COMMON:
        return 0.0, 2, True
    charset = 0
    if any(c in string.ascii_lowercase for c in pw): charset += 26
    if any(c in string.ascii_uppercase for c in pw): charset += 26
    if any(c.isdigit() for c in pw): charset += 10
    if any(c in string.punctuation + " " for c in pw): charset += 32
    charset = max(charset, 1)
    guesses_per_sec = 1_000_000_000  # a fast computer (illustrative)
    try:
        combos = charset ** len(pw)
    except OverflowError:
        combos = float("inf")
    seconds = (combos / 2) / guesses_per_sec
    # Score is DERIVED from the crack time so the meter and the words always agree.
    if seconds == float("inf"):
        score = 100
    elif seconds < 1:
        score = 5
    else:
        score = max(0, min(100, int(math.log10(seconds) * 8)))
    return seconds, score, False


# ---------- phishing items: (message, is_phish, explanation) ----------
PHISH_ITEMS = [
    ("You WON a free iPad!! Click here RIGHT NOW to claim your prize!!!", True,
     "TRICK! Surprise prizes + lots of !!! + 'right now' are classic bait."),
    ("Hi! Just a reminder your library book is due Friday. Thanks!", False,
     "REAL. Calm and normal. It isn't rushing you or asking for anything."),
    ("Your account is LOCKED! Type your password here to unlock it!", True,
     "TRICK! Real companies never ask you to type your password into a message."),
    ("Mom says dinner is ready, come downstairs :)", False,
     "REAL. A normal everyday message, no links, no pressure."),
    ("FREE V-Bucks!! Just send us your game login and we'll add them!", True,
     "TRICK! Never give away your login. 'Free' game money is a trap."),
    ("Reminder: soccer practice moved to 4pm tomorrow.", False,
     "REAL. Plain info from someone you'd expect to hear from."),
    ("URGENT: a package is stuck! Click this link to pay the fee now.", True,
     "TRICK! Urgent + a link + asking for money = big red flags."),
    ("Happy birthday! Hope you have an awesome day today.", False,
     "REAL. Friendly and normal, with nothing to click or send."),
]


class Game(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Cyber Guardian")
        self.configure(bg=NAVY)
        self.geometry("1100x720")
        self.minsize(900, 620)

        self.f_title = tkfont.Font(family="Arial Black", size=40, weight="bold")
        self.f_h     = tkfont.Font(family="Arial", size=30, weight="bold")
        self.f_big   = tkfont.Font(family="Consolas", size=40, weight="bold")
        self.f_body  = tkfont.Font(family="Arial", size=22)
        self.f_btn   = tkfont.Font(family="Arial", size=24, weight="bold")
        self.f_small = tkfont.Font(family="Arial", size=16)

        self.bind("<F11>", lambda e: self.attributes("-fullscreen",
                                                       not self.attributes("-fullscreen")))
        self.bind("<Escape>", lambda e: self.attributes("-fullscreen", False))

        self._build_nav()
        self.body = tk.Frame(self, bg=NAVY)
        self.body.pack(fill="both", expand=True)
        self.show_menu()

    # ---------- navigation bar ----------
    def _build_nav(self):
        bar = tk.Frame(self, bg=NAVY2, height=70)
        bar.pack(fill="x")
        tk.Label(bar, text="🛡  CYBER GUARDIAN", bg=NAVY2, fg=CYAN,
                 font=tkfont.Font(family="Arial", size=20, weight="bold")
                 ).pack(side="left", padx=20, pady=12)
        for label, cmd in (("Password Power", self.show_password),
                           ("Phish or Real?", self.show_phish),
                           ("Menu", self.show_menu)):
            tk.Button(bar, text=label, command=cmd, font=self.f_small,
                      bg=NAVY2, fg=WHITE, activebackground=CYAN, activeforeground=NAVY,
                      relief="flat", bd=0, padx=14, pady=8, cursor="hand2"
                      ).pack(side="right", padx=6, pady=10)

    def _clear(self):
        for w in self.body.winfo_children():
            w.destroy()

    # ---------- menu ----------
    def show_menu(self):
        self._clear()
        tk.Label(self.body, text="Pick a game!", bg=NAVY, fg=WHITE,
                 font=self.f_title).pack(pady=(70, 10))
        tk.Label(self.body, text="Tap a button up top, or one of these:",
                 bg=NAVY, fg=MUTED, font=self.f_body).pack(pady=(0, 40))
        wrap = tk.Frame(self.body, bg=NAVY)
        wrap.pack()
        self._menu_card(wrap, "🔒", "Password Power",
                        "How strong is your password?", CYAN, self.show_password)
        self._menu_card(wrap, "🎣", "Phish or Real?",
                        "Spot the trick messages!", LIME, self.show_phish)

    def _menu_card(self, parent, emoji, title, sub, color, cmd):
        card = tk.Frame(parent, bg=NAVY2, cursor="hand2")
        card.pack(side="left", padx=24)
        for w in (card,):
            w.bind("<Button-1>", lambda e: cmd())
        lbls = [
            tk.Label(card, text=emoji, bg=NAVY2, fg=color,
                     font=tkfont.Font(size=56)),
            tk.Label(card, text=title, bg=NAVY2, fg=WHITE, font=self.f_h),
            tk.Label(card, text=sub, bg=NAVY2, fg=MUTED, font=self.f_small),
        ]
        for l in lbls:
            l.pack(padx=40, pady=(20 if l is lbls[0] else 4,
                                   20 if l is lbls[-1] else 4))
            l.bind("<Button-1>", lambda e: cmd())

    # ---------- password mode ----------
    def show_password(self):
        self._clear()
        tk.Label(self.body, text="Password Power!", bg=NAVY, fg=WHITE,
                 font=self.f_title).pack(pady=(40, 4))
        tk.Label(self.body, text="Type a password and watch how long it would take to crack.",
                 bg=NAVY, fg=MUTED, font=self.f_body).pack(pady=(0, 30))

        self.pw_var = tk.StringVar()
        self.pw_var.trace_add("write", lambda *a: self._update_pw())
        entry = tk.Entry(self.body, textvariable=self.pw_var, font=self.f_big,
                         width=22, justify="center", bg=WHITE, fg=NAVY,
                         insertbackground=NAVY, relief="flat", bd=8)
        entry.pack(pady=10, ipady=10)
        entry.focus_set()

        # strength meter
        self.meter = tk.Canvas(self.body, width=640, height=34, bg=NAVY2,
                               highlightthickness=0)
        self.meter.pack(pady=20)
        self.meter_bar = self.meter.create_rectangle(0, 0, 0, 34, fill=CORAL, width=0)

        self.pw_result = tk.Label(self.body, text="Start typing!", bg=NAVY,
                                  fg=CYAN, font=self.f_h)
        self.pw_result.pack(pady=4)
        self.pw_time = tk.Label(self.body, text="", bg=NAVY, fg=WHITE, font=self.f_body)
        self.pw_time.pack(pady=2)

        tips = tk.Frame(self.body, bg=NAVY)
        tips.pack(pady=24)
        tk.Label(tips, text="💡  Try these in front of the class:", bg=NAVY,
                 fg=YELLOW, font=self.f_small).pack(anchor="w")
        for t in ('cat', 'password', 'Spot2024', 'MyDog8AteThePizza!'):
            row = tk.Frame(tips, bg=NAVY); row.pack(anchor="w", pady=2)
            tk.Button(row, text=t, font=self.f_small, bg=NAVY2, fg=WHITE,
                      relief="flat", padx=10, pady=2, cursor="hand2",
                      activebackground=CYAN, activeforeground=NAVY,
                      command=lambda v=t: self.pw_var.set(v)).pack(side="left")

    def _update_pw(self):
        pw = self.pw_var.get()
        seconds, score, is_common = crack_estimate(pw)
        # meter
        w = int(640 * (score / 100))
        color = RED if score < 40 else (YELLOW if score < 70 else GREEN)
        self.meter.coords(self.meter_bar, 0, 0, w, 34)
        self.meter.itemconfig(self.meter_bar, fill=color)
        if not pw:
            self.pw_result.config(text="Start typing!", fg=CYAN)
            self.pw_time.config(text="")
            return
        if is_common:
            self.pw_result.config(text="WEAK 😬", fg=RED)
            self.pw_time.config(text="Bad guys try this one FIRST — cracked instantly!",
                                fg=RED)
            return
        phrase, tcolor = human_time(seconds)
        if score < 40:
            verdict, vcolor = "WEAK 😬", RED
        elif score < 70:
            verdict, vcolor = "OKAY 🙂", "#CA8A04"
        else:
            verdict, vcolor = "STRONG! 💪", GREEN
        self.pw_result.config(text=verdict, fg=vcolor)
        self.pw_time.config(text=f"A computer would need {phrase}", fg=tcolor)

    # ---------- phish mode ----------
    def show_phish(self):
        self._clear()
        self.p_index = 0
        self.p_score = 0
        self.p_answered = False

        top = tk.Frame(self.body, bg=NAVY); top.pack(fill="x", pady=(30, 0))
        tk.Label(top, text="Phish or Real?", bg=NAVY, fg=WHITE,
                 font=self.f_title).pack()
        self.p_score_lbl = tk.Label(top, text="Score: 0 / 0", bg=NAVY, fg=YELLOW,
                                    font=self.f_body)
        self.p_score_lbl.pack(pady=(2, 16))

        self.p_bubble = tk.Label(self.body, text="", bg=NAVY2, fg=WHITE,
                                 font=self.f_body, wraplength=820, justify="center",
                                 padx=40, pady=40)
        self.p_bubble.pack(padx=40, pady=10, fill="x")

        btns = tk.Frame(self.body, bg=NAVY); btns.pack(pady=20)
        self.btn_phish = tk.Button(btns, text="🎣  PHISH (trick!)", font=self.f_btn,
                                   bg=CORAL, fg=WHITE, relief="flat", padx=30, pady=18,
                                   cursor="hand2", activebackground=RED, activeforeground=WHITE,
                                   command=lambda: self._answer(True))
        self.btn_phish.pack(side="left", padx=18)
        self.btn_real = tk.Button(btns, text="✅  REAL (safe)", font=self.f_btn,
                                  bg=LIME, fg=NAVY, relief="flat", padx=30, pady=18,
                                  cursor="hand2", activebackground=GREEN, activeforeground=WHITE,
                                  command=lambda: self._answer(False))
        self.btn_real.pack(side="left", padx=18)

        self.p_feedback = tk.Label(self.body, text="", bg=NAVY, fg=WHITE,
                                   font=self.f_body, wraplength=900, justify="center")
        self.p_feedback.pack(pady=14)
        self.btn_next = tk.Button(self.body, text="Next  ▶", font=self.f_btn,
                                  bg=CYAN, fg=NAVY, relief="flat", padx=26, pady=12,
                                  cursor="hand2", command=self._next_phish)
        self._load_phish()

    def _load_phish(self):
        self.p_answered = False
        msg, *_ = PHISH_ITEMS[self.p_index]
        self.p_bubble.config(text=f'"{msg}"', fg=WHITE)
        self.p_feedback.config(text="What do you think? Everyone vote!", fg=MUTED)
        self.btn_phish.config(state="normal")
        self.btn_real.config(state="normal")
        self.btn_next.pack_forget()

    def _answer(self, guess_phish):
        if self.p_answered:
            return
        self.p_answered = True
        _, is_phish, why = PHISH_ITEMS[self.p_index]
        correct = (guess_phish == is_phish)
        if correct:
            self.p_score += 1
            self.p_feedback.config(text="✔  Correct!  " + why, fg=GREEN)
        else:
            self.p_feedback.config(text="✘  Good try!  " + why, fg=CORAL)
        self.p_score_lbl.config(text=f"Score: {self.p_score} / {self.p_index + 1}")
        self.btn_phish.config(state="disabled")
        self.btn_real.config(state="disabled")
        if self.p_index < len(PHISH_ITEMS) - 1:
            self.btn_next.config(text="Next  ▶", command=self._next_phish)
        else:
            self.btn_next.config(text="See results  ▶", command=self._finish_phish)
        self.btn_next.pack(pady=14)

    def _next_phish(self):
        self.p_index += 1
        self._load_phish()

    def _finish_phish(self):
        self._clear()
        total = len(PHISH_ITEMS)
        tk.Label(self.body, text="🏆", bg=NAVY, fg=YELLOW,
                 font=tkfont.Font(size=80)).pack(pady=(70, 0))
        tk.Label(self.body, text=f"You scored {self.p_score} out of {total}!",
                 bg=NAVY, fg=WHITE, font=self.f_title).pack(pady=10)
        tk.Label(self.body,
                 text="Remember: prizes, urgency, and 'click right now' are red flags.",
                 bg=NAVY, fg=CYAN, font=self.f_body, wraplength=820,
                 justify="center").pack(pady=10)
        tk.Button(self.body, text="Play again  ▶", font=self.f_btn, bg=LIME, fg=NAVY,
                  relief="flat", padx=26, pady=12, cursor="hand2",
                  command=self.show_phish).pack(pady=20)


if __name__ == "__main__":
    Game().mainloop()
