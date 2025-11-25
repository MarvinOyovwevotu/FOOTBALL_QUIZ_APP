import tkinter as tk
from tkinter import messagebox
import random
import threading
import time
from quiz_data import quiz


class FootballQuizApp:
    def __init__(self, master):
        self.master = master
        self.master.title("⚽ Football History Quiz")
        self.master.geometry("600x400")

        self.level = tk.StringVar()
        self.score = 0
        self.question_index = 0
        self.timer = 10
        self.timer_running = False

        self.setup_start_screen()

    def setup_start_screen(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        title = tk.Label(self.master, text="⚽ Football History Quiz", font=("Helvetica", 20, "bold"))
        title.pack(pady=20)

        tk.Label(self.master, text="Choose Difficulty Level:", font=("Helvetica", 14)).pack(pady=10)

        for lvl in quiz.keys():
            tk.Radiobutton(self.master, text=lvl, variable=self.level, value=lvl, font=("Helvetica", 12)).pack()

        tk.Button(self.master, text="Start Quiz", font=("Helvetica", 12), command=self.start_quiz).pack(pady=20)

    def start_quiz(self):
        if not self.level.get():
            messagebox.showwarning("Hold up!", "Please select a level first.")
            return

        self.questions = quiz[self.level.get()]
        random.shuffle(self.questions)
        self.score = 0
        self.question_index = 0
        self.show_question()

    def show_question(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        if self.question_index >= len(self.questions):
            self.end_quiz()
            return

        self.timer = 10
        self.timer_running = True
        threading.Thread(target=self.update_timer).start()

        current = self.questions[self.question_index]

        question_label = tk.Label(self.master, text=current["question"], font=("Helvetica", 16), wraplength=500)
        question_label.pack(pady=20)

        self.timer_label = tk.Label(self.master, text="Time left: 10s", font=("Helvetica", 12), fg="red")
        self.timer_label.pack(pady=10)

        for opt in current["options"]:
            btn = tk.Button(self.master, text=opt, font=("Helvetica", 12),
                            command=lambda choice=opt: self.check_answer(choice))
            btn.pack(pady=5)

    def update_timer(self):
        while self.timer > 0 and self.timer_running:
            time.sleep(1)
            self.timer -= 1
            self.timer_label.config(text=f"Time left: {self.timer}s")

        if self.timer == 0 and self.timer_running:
            self.timer_running = False
            answer = self.questions[self.question_index]['answer']
            messagebox.showinfo("⏰ Time's Up!", f"The correct answer was: {answer}")
            self.question_index += 1
            self.show_question()

    def check_answer(self, selected):
        if not self.timer_running:
            return

        self.timer_running = False
        correct = self.questions[self.question_index]["answer"]

        if selected == correct:
            self.score += 1
            messagebox.showinfo("✅ Correct!", "You nailed it!")
        else:
            messagebox.showinfo("❌ Wrong!", f"The correct answer was: {correct}")

        self.question_index += 1
        self.show_question()

    def end_quiz(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        result = f"Quiz complete!\nYou scored {self.score}/{len(self.questions)}"

        tk.Label(self.master, text=result, font=("Helvetica", 16)).pack(pady=30)

        if self.score == len(self.questions):
            feedback = "🎯 GOAT Status!"
        elif self.score >= len(self.questions) // 2:
            feedback = "⚽ Solid Knowledge!"
        else:
            feedback = "📺 You need more match highlights…"

        tk.Label(self.master, text=feedback, font=("Helvetica", 14)).pack(pady=10)

        tk.Button(self.master, text="Play Again", command=self.setup_start_screen).pack(pady=10)
        tk.Button(self.master, text="Exit", command=self.master.quit).pack(pady=5)
