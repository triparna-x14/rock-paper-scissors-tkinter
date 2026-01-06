from tkinter import *
from tkinter import ttk
import random

# ---------------- WINDOW ----------------
root = Tk()
root.geometry("450x520")
root.title("Rock Paper Scissors")
root.resizable(False, False)
root.configure(bg="#f3e9e3")

# ---------------- STYLE ----------------
style = ttk.Style()
style.theme_use("clam")

style.configure("Title.TLabel",
                font=("Arial", 22, "bold"),
                background="#f3e9e3",
                foreground="#4b2e2e")

style.configure("Info.TLabel",
                font=("Arial", 12),
                background="#f3e9e3")

style.configure("Result.TLabel",
                font=("Arial", 14, "bold"),
                background="#f3e9e3")

style.configure("TButton",
                font=("Arial", 12, "bold"),
                padding=10,
                background="#8b5e3c",
                foreground="white")

style.map("TButton",
          background=[("active", "#6f4e37")])

# ---------------- VARIABLES ----------------
user_score = IntVar(value=0)
comp_score = IntVar(value=0)
result_text = StringVar(value="Make your move!")
comp_choice_text = StringVar(value="Computer: ?")

# ---------------- LOGIC ----------------
def play(user_choice):
    comp_choice = random.choice(["Rock", "Paper", "Scissors"])
    comp_choice_text.set(f"Computer chose: {comp_choice}")

    if user_choice == comp_choice:
        result_text.set("It's a Tie!")
    elif (user_choice == "Rock" and comp_choice == "Scissors") or \
         (user_choice == "Paper" and comp_choice == "Rock") or \
         (user_choice == "Scissors" and comp_choice == "Paper"):
        result_text.set("🎉 You Win!")
        user_score.set(user_score.get() + 1)
    else:
        result_text.set("😢 Computer Wins!")
        comp_score.set(comp_score.get() + 1)

def reset_game():
    user_score.set(0)
    comp_score.set(0)
    result_text.set("Make your move!")
    comp_choice_text.set("Computer: ?")

def exit_game():
    root.destroy()

# ---------------- UI ----------------
ttk.Label(root, text="Rock • Paper • Scissors",
          style="Title.TLabel").pack(pady=15)

# Scoreboard
score_frame = Frame(root, bg="#f3e9e3")
score_frame.pack(pady=10)

ttk.Label(score_frame, text="You", style="Info.TLabel").grid(row=0, column=0, padx=30)
ttk.Label(score_frame, text="Computer", style="Info.TLabel").grid(row=0, column=1, padx=30)

ttk.Label(score_frame, textvariable=user_score,
          font=("Arial", 18, "bold"),
          background="#f3e9e3").grid(row=1, column=0)

ttk.Label(score_frame, textvariable=comp_score,
          font=("Arial", 18, "bold"),
          background="#f3e9e3").grid(row=1, column=1)

# Buttons
btn_frame = Frame(root, bg="#f3e9e3")
btn_frame.pack(pady=25)

ttk.Button(btn_frame, text="🪨 Rock",
           command=lambda: play("Rock")).grid(row=0, column=0, padx=10)

ttk.Button(btn_frame, text="📄 Paper",
           command=lambda: play("Paper")).grid(row=0, column=1, padx=10)

ttk.Button(btn_frame, text="✂ Scissors",
           command=lambda: play("Scissors")).grid(row=0, column=2, padx=10)

# Result
ttk.Label(root, textvariable=comp_choice_text,
          style="Info.TLabel").pack(pady=10)

ttk.Label(root, textvariable=result_text,
          style="Result.TLabel").pack(pady=10)

# Reset Button
ttk.Button(root, text="RESET GAME",
           command=reset_game).pack(pady=20)

ttk.Button(root, text="EXIT",
           command=exit_game).pack(pady=5)

root.mainloop()
