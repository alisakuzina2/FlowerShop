import tkinter as tk

window = tk.Tk()

window.title("Цветочный магазин")
window.geometry("600x400")

label = tk.Label(
    window,
    text="🌷 Цветочный магазин 🌷",
    font=("Arial", 24)
)

label.pack(pady=100)

button = tk.Button(
    window,
    text="Добро пожаловать!",
    font=("Arial", 14)
)

button.pack()

window.mainloop()
