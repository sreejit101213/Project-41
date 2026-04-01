import tkinter as tk
from tkinter import messagebox

# Functions
def calculate():
    try:
        p = float(entry_principal.get())
        t = float(entry_time.get())
        r = float(entry_rate.get())

        si = (p * t * r) / 100
        ci = p * ((1 + r/100) ** t) - p

        result_si.config(text=f"Simple Interest: {si:.2f}")
        result_ci.config(text=f"Compound Interest: {ci:.2f}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")

def reset():
    entry_principal.delete(0, tk.END)
    entry_time.delete(0, tk.END)
    entry_rate.delete(0, tk.END)
    result_si.config(text="")
    result_ci.config(text="")

# Window
root = tk.Tk()
root.title("Interest Calculator")
root.geometry("400x400")
root.configure(bg="#0f172a")

# Main Frame (centers everything)
frame = tk.Frame(root, bg="#1e293b", padx=20, pady=20)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Title
title = tk.Label(frame, text="Interest Calculator",
                 font=("Courier", 16, "bold"),
                 bg="#1e293b", fg="#38bdf8")
title.grid(row=0, column=0, columnspan=2, pady=10)

# Labels + Entries
labels = ["Principal", "Time (years)", "Rate (%)"]
entries = []

for i, text in enumerate(labels):
    tk.Label(frame, text=text,
             font=("Courier", 10),
             bg="#1e293b", fg="white").grid(row=i+1, column=0, pady=8, sticky="e")

    entry = tk.Entry(frame, font=("Courier", 10), width=15)
    entry.grid(row=i+1, column=1, pady=8)
    entries.append(entry)

entry_principal, entry_time, entry_rate = entries

# Buttons
btn_calc = tk.Button(frame, text="Calculate",
                     command=calculate,
                     bg="#22c55e", fg="white",
                     font=("Courier", 10), width=12)

btn_reset = tk.Button(frame, text="Reset",
                      command=reset,
                      bg="#ef4444", fg="white",
                      font=("Courier", 10), width=12)

btn_calc.grid(row=4, column=0, pady=15)
btn_reset.grid(row=4, column=1, pady=15)

# Results
result_si = tk.Label(frame, text="", font=("Courier", 11),
                     bg="#1e293b", fg="#facc15")
result_ci = tk.Label(frame, text="", font=("Courier", 11),
                     bg="#1e293b", fg="#facc15")

result_si.grid(row=5, column=0, columnspan=2, pady=5)
result_ci.grid(row=6, column=0, columnspan=2, pady=5)

# Run
root.mainloop()