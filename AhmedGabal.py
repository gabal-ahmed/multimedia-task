import tkinter as tk

root = tk.Tk()
root.geometry("300x400")
root.title("Calculator")
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)  
root.grid_columnconfigure(2, weight=1)
root.grid_columnconfigure(3, weight=1)
entry = tk.Entry(root, justify='right', font=('Arial', 16))
entry.grid(row=0, column=0, columnspan=4, sticky="we", padx=10, pady=10)
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '+', '='
]
def on_button_click(char):
    if char == '=':
        try:
            result = str(eval(entry.get()))
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except Exception:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    else:
        entry.insert(tk.END, char)
row_val = 1
col_val = 0
for button in buttons:
    btn = tk.Button(root, text=button, command=lambda b=button: on_button_click(b), font=('Arial', 14))
    btn.grid(row=row_val, column=col_val, sticky="we", padx=5, pady=5)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1
root.mainloop()
