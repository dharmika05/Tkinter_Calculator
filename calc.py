import tkinter as tk
root = tk.Tk()
root.title("Colorful Calculator")
root.geometry("350x500")
root.configure(bg="#1e1e2f")
entry = tk.Entry(root, font=("Arial", 24), bd=10, relief=tk.RIDGE, justify="right",
                 bg="#2d2d44", fg="white", insertbackground="white")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=20)
def click(value):
    entry.insert(tk.END, value)
def clear():
    entry.delete(0, tk.END)
def backspace():
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current[:-1])
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")
frame = tk.Frame(root, bg="#040423")
frame.pack()
button_style = {
    "font": ("Arial", 18),
    "bd": 5,
    "relief": tk.RAISED,
    "width": 5,
    "height": 2
}
buttons = [
    ("7", "green"), ("8","green"), ("9", "green"), ("/", "orange"),
    ("4", "green"), ("5", "green"), ("6", "green"), ("*", "orange"),
    ("1", "green"), ("2", "green"), ("3", "green"), ("-", "orange"),
    ("C", "red"), ("0", "green"), ("⌫", "blue"), ("+", "orange"),
    ("=", "grey")
]

row = 0
col = 0

for (text, color) in buttons:
    if text == "=":
        btn = tk.Button(frame, text=text, bg=color, fg="white",
                        command=calculate, **button_style)
        btn.grid(row=row, column=0, columnspan=4, padx=5, pady=5, sticky="we")
        row += 1
        col = 0
        continue

    elif text == "C":
        cmd = clear
    elif text == "⌫":
        cmd = backspace
    else:
        cmd = lambda t=text: click(t)

    btn = tk.Button(frame, text=text, bg=color, fg="white",
                    command=cmd, **button_style)

    btn.grid(row=row, column=col, padx=5, pady=5)

    col += 1
    if col > 3:
        col = 0
        row += 1

root.mainloop()
