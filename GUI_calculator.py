import tkinter as tk
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")

entry = tk.Entry(
    root,
    width=16,
    font=('Arial', 24),
    bd=4,
    relief='ridge',
    justify='right'
    )
entry.grid(
    row=0,
    column=0,
    columnspan=4
    )

def button_click(number):
    entry.insert(tk.END, number)

def button_solve(event=None):
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def reset(event=None):
    entry.delete(0, tk.END)

def destroy_window(event=None):
    root.destroy()

buttons = [
    ('9', 1, 0), ('8', 1, 1), ('7', 1, 2), ('+', 1, 3),
    ('6', 2, 0), ('5', 2, 1), ('4', 2, 2), ('-', 2, 3),
    ('3', 3, 0), ('2', 3, 1), ('1', 3, 2), ('*', 3, 3),
    ('0', 4, 0), ('C', 4, 1), ('=', 4, 2), ('/', 4, 3)
]

for text, row, col in buttons:
    if text == 'C':
        action = reset
    elif text == '=':
        action = button_solve
    else:
        action = lambda x=text: button_click(x)
    
    tk.Button(
        root,
        text=text,
        width=3,
        height=2,
        font=('Arial', 18),
        command=action
        ).grid(
        row=row,
        column=col
              )
    
root.bind('<Return>', button_solve)
root.bind('r', reset)
root.bind('<Escape>', destroy_window)
root.mainloop()    