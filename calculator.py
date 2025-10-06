import tkinter as tk
import tkinter.font as tkFont
import re

window = tk.Tk()
window.geometry("400x500")
window.title("Calculator")
window.configure(bg='light blue')

font = tkFont.Font(family="Arial", size=25)
text_box = tk.Text(window, height=5, width=50, font=font, bg="turquoise", fg="green")
text_box.pack(pady=20)

buttons = [
    ['7', '8', '9', '+'],
    ['4', '5', '6', '-'],
    ['1', '2', '3', '*'],
    ['0', '.', 'C', '/'],
    ['=']
]

frame = tk.Frame(window)
frame.pack()

def handle_button_press(value):
    if value == "=":
        calculate()
    elif value == "C":
        text_box.config(state="normal")
        text_box.delete("1.0", tk.END)
        text_box.config(state="disabled")
    else:
        show_text(value)

def show_text(val):
    text_box.config(state="normal")
    content = text_box.get("1.0", tk.END)
    text_box.delete("1.0", tk.END)
    text_box.insert(tk.END, content.strip() + str(val))
    text_box.config(state="disabled")


def calculate():
    text_box.config(state="normal")
    expression = text_box.get("1.0", tk.END).strip()
    if re.fullmatch(r"[0-9+\-*/. ]+", expression):
        result = eval(expression)
        text_box.delete("1.0", tk.END)
        text_box.insert(tk.END, str(result))
    else:
        text_box.delete("1.0", tk.END)
        text_box.insert(tk.END, "Error")
    text_box.config(state="disabled")


for row_index, row in enumerate(buttons):
    for col_index, val in enumerate(row):
        button = tk.Button(frame, text=val , command=lambda i=val: handle_button_press(i), height=2, width=5, fg="red")
        button.grid(row=row_index, column=col_index, padx=5, pady=5)

window.mainloop()
