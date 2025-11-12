import tkinter as tk
from tkinter import messagebox

class ZodiacView:
    def __init__(self, controller):
        self.controller = controller
        self.root = tk.Tk()
        self.root.title("Zodiac Finder (MVC)")
        self.root.geometry("400x500")
        self.root.configure(bg="#f2f2f2")

        tk.Label(self.root, text="Day:", font=("Arial", 12), bg="#f2f2f2").pack()
        self.entry_day = tk.Entry(self.root, font=("Arial", 12))
        self.entry_day.pack(pady=5)

        tk.Label(self.root, text="Month:", font=("Arial", 12), bg="#f2f2f2").pack()
        self.entry_month = tk.Entry(self.root, font=("Arial", 12))
        self.entry_month.pack(pady=5)

        tk.Label(self.root, text="Year:", font=("Arial", 12), bg="#f2f2f2").pack()
        self.entry_year = tk.Entry(self.root, font=("Arial", 12))
        self.entry_year.pack(pady=5)

        self.button = tk.Button(self.root, text="Show Zodiac", font=("Arial", 14))
        self.button.pack(pady=20)

        self.img_label = tk.Label(self.root, bg="#f2f2f2")
        self.img_label.pack(pady=20)

    def get_inputs(self):
        return self.entry_day.get(), self.entry_month.get(), self.entry_year.get()

    def show_image(self, sign):
        try:
            img = tk.PhotoImage(file=f"./img/{sign}.png")
            self.img_label.config(image=img)
            self.img_label.image = img
        except Exception as e:
            messagebox.showerror("Error", f"Cannot open image: {e}")

    def show_error(self, message):
        messagebox.showerror("Error", message)

    def run(self):
        self.root.mainloop()

