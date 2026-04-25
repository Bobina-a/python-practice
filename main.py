import tkinter as tk
import random

git_hub = "https://github.com/Bobina-a/python-practice"

facts = [
    "Бананы радиоактивны и излучают небольшое количество гамма-излучения.",
    "Человек может обойтись без пищи до 2 месяцев, а без воды — всего несколько дней.",
    "Голубые киты ежедневно потребляют около 4 тонн пищи.",
    "Пчёлы могут распознавать лица людей.",
    "Существует 6 000 видов бананов, а не только один."
]

def show_fact():
    random_fact = random.choice(facts)
    fact_label.config(text=random_fact)

window = tk.Tk()
window.title("Случайные факты")
window.geometry("500x300")
window.resizable(False, False)

fact_label = tk.Label(window, text="Нажмите кнопку, чтобы узнать факт",
                      wraplength=450, font=("Arial", 12), justify="center")
fact_label.pack(pady=50)

button = tk.Button(window, text="Показать факт", command=show_fact,
                   font=("Arial", 12), bg="lightblue", padx=20, pady=10)
button.pack(pady=20)

window.mainloop()