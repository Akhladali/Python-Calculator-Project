import tkinter as tk
from tkinter import messagebox
import math

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def modulus(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a % b

def floor_div(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a // b

def power(a, b):
    return a ** b

def square_root(a):
    if a < 0:
        return "Cannot calculate square root of a negative number"
    return math.sqrt(a)

def square(number):
    return number ** 2

def reciprocal(number):
    if number == 0:
        return "Cannot divide by zero"
    return 1 / number

def insert_number(number):
    if number == "." and "." in display.get():
        return
    display.insert(tk.END, number)

def clear():
    global first_number, operation
    display.delete(0, tk.END)
    first_number = None
    operation = None
    operation_label.config(text="")

def backspace():
    current_text = display.get()

    if current_text:
        display.delete(0, tk.END)
        display.insert(0, current_text[:-1])

def allow_keys(event):
    allowed_keys = [
        ".", "+", "-", "*", "/", "%", "^", "(", ")",
        "BackSpace", "Delete",
        "Left", "Right",
        "Return", "Escape", "Tab"
    ]

    if event.keysym not in allowed_keys and len(event.char) > 0:
        return "break"

def set_operation(op):
    try:
        global first_number, operation

        first_number = float(display.get())
        operation = op
        operation_label.config(text=f"{first_number} {operation}")
        display.delete(0, tk.END)
    except ValueError:
        messagebox.showerror("Error", "Please enter a number first.")
        return

def calculate():
    global first_number, operation

    expression = display.get()

    # Expression evaluation (e.g. 5+6*2)
    if any(op in expression for op in "+-*/%^"):
        try:
            expression = expression.replace("^", "**")

            result = eval(expression, {"__builtins__": None}, {})

            if isinstance(result, float):
                result = round(result, 8)

                if result.is_integer():
                    result = int(result)

            display.delete(0, tk.END)
            display.insert(0, result)

            history.append(f"{expression} = {result}")

            operation_label.config(text="")
            first_number = result
            operation = None
            return

        except:
            pass

    # Normal calculator mode
    try:
        second_number = float(display.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")
        return

    if operation is None or first_number is None:
        messagebox.showwarning("Warning", "Please select an operation.")
        return

    if operation == "+":
        result = add(first_number, second_number)

    elif operation == "-":
        result = sub(first_number, second_number)

    elif operation == "*":
        result = mul(first_number, second_number)

    elif operation == "/":
        result = div(first_number, second_number)

    elif operation == "%":
        result = modulus(first_number, second_number)

    elif operation == "//":
        result = floor_div(first_number, second_number)

    elif operation == "^":
        result = power(first_number, second_number)

    else:
        return

    if isinstance(result, str):
        messagebox.showerror("Math Error", result)
        clear()
        return

    if isinstance(result, float):
        result = round(result, 8)

        if result.is_integer():
            result = int(result)

    display.delete(0, tk.END)
    display.insert(0, result)

    history.append(f"{first_number} {operation} {second_number} = {result}")

    first_number = result
    operation = None
    operation_label.config(text="")

def calculate_square_root():
    try:
        number = float(display.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")
        return

    result = square_root(number)

    if isinstance(result, str):
        messagebox.showerror("Math Error", result)
        clear()
        return

    if result.is_integer():
        result = int(result)
    else:
        result = round(result, 8)

    display.delete(0, tk.END)
    display.insert(0, result)

    history.append(f"√{number} = {result}")

def calculate_square():
    try:
        number = float(display.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")
        return

    result = square(number)

    if isinstance(result, float):
        result = round(result, 8)

        if result.is_integer():
            result = int(result)

    display.delete(0, tk.END)
    display.insert(0, result)

    history.append(f"{number}² = {result}")

def calculate_reciprocal():
    try:
        number = float(display.get())
    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter a valid number."
        )
        return

    result = reciprocal(number)

    if isinstance(result, str):
        messagebox.showerror(
            "Math Error",
            result
        )
        clear()
        return

    result = round(result, 8)

    if result.is_integer():
        result = int(result)

    display.delete(0, tk.END)
    display.insert(0, result)

    history.append(f"1/{number} = {result}")

def show_history():
    if history:
        messagebox.showinfo(
            "History",
            "\n".join(history)
        )
    else:
        messagebox.showinfo(
            "History",
            "No calculations yet."
        )
def clear_history():
    history.clear()
    messagebox.showinfo(
        "History",
        "History cleared successfully."
    )
def copy_result():
    result = display.get()

    if result:
        window.clipboard_clear()
        window.clipboard_append(result)
        messagebox.showinfo(
            "Copied",
            "Result copied to clipboard."
        )

def memory_clear():
    global memory
    memory = 0


def memory_recall():
    display.delete(0, tk.END)
    display.insert(0, memory)


def memory_add():
    global memory

    try:
        memory += float(display.get())
    except ValueError:
        messagebox.showerror(
            "Error",
            "No valid number to store."
        )


def memory_subtract():
    global memory

    try:
        memory -= float(display.get())
    except ValueError:
        messagebox.showerror(
            "Error",
            "No valid number to store."
        )

def key_press(event):
    if event.keysym == "Return":
        calculate()
        return "break"

    elif event.keysym == "Escape":
        clear()
        return "break"

    elif event.keysym == "BackSpace":
        backspace()
        return "break"

    elif event.char == "+":
        set_operation("+")
        return "break"

    elif event.char == "-":
        set_operation("-")
        return "break"

    elif event.char == "*":
        set_operation("*")
        return "break"

    elif event.char == "/":
        set_operation("/")
        return "break"

    elif event.char == "%":
        set_operation("%")
        return "break"

    elif event.char == "^":
        set_operation("^")
        return "break"

first_number = None
operation = None

history = []
memory = 0    

window = tk.Tk()

#window.iconbitmap("icon.ico")

menu_bar = tk.Menu(window)

history_menu = tk.Menu(menu_bar, tearoff=0)

history_menu.add_command(
    label="View History",
    command=show_history
)
history_menu.add_separator()

history_menu.add_command(
    label="Clear History",
    command=clear_history
)

edit_menu = tk.Menu(menu_bar, tearoff=0)

edit_menu.add_command(
    label="Copy Result",
    command=copy_result
)

menu_bar.add_cascade(
    label="Edit",
    menu=edit_menu
)

menu_bar.add_cascade(
    label="History",
    menu=history_menu
)

help_menu = tk.Menu(menu_bar, tearoff=0)

help_menu.add_command(
    label="About",
    command=lambda: messagebox.showinfo(
        "About",
        "Python Scientific Calculator\nVersion 1.0\nDeveloped by Akaza"
    )
)

menu_bar.add_cascade(label="Help", menu=help_menu)

window.config(menu=menu_bar)

window.configure(bg="#F5F5F5")

for i in range(4):
    window.grid_columnconfigure(i, weight=1)

window.title("Calculator v1.0")
window.geometry("420x720")
window.resizable(False, False)

label = tk.Label(
    window,
    text ="Calculator",
    font=("Segoe UI", 20, "bold"),
    fg="#222222",
    bg="#F5F5F5"
    )
label.grid(row = 0, column = 0, columnspan = 4, pady = (15,10))

operation_label = tk.Label(
    window,
    text="",
    font=("Segoe UI", 11),
    bg="#F5F5F5",
    fg="gray"
)

operation_label.grid(
    row=1,
    column=0,
    columnspan=4,
    sticky="e",
    padx=20
)

display = tk.Entry(
    window,
    width=18,
    font=("Segoe UI", 22),
    justify="right",
    bd = 2
    )
display.grid(row=3, column=0, columnspan=4, padx=20, pady=10, sticky="ew")
display.bind("<Key>", allow_keys)
display.bind("<Key>", key_press)
display.focus()

button7 = tk.Button(
    window,
    text = "7",
    command=lambda: insert_number("7"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#F5F1D5",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
button7.grid(row=5, column=0, padx=8, pady=8)

button8 = tk.Button(
    window,
    text = "8",
    command=lambda: insert_number("8"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#F5F1D5",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
button8.grid(row=5, column=1, padx=8, pady=8)

button9 = tk.Button(
    window,
    text = "9",
    command=lambda: insert_number("9"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#F5F1D5",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
button9.grid(row=5, column=2, padx=8, pady=8)

button4 = tk.Button(
    window,
    text = "4",
    command=lambda: insert_number("4"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#F5F1D5",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
button4.grid(row=6, column=0, padx=8, pady=8)

button5 = tk.Button(
    window,
    text = "5",
    command=lambda: insert_number("5"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#F5F1D5",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
button5.grid(row=6, column=1, padx=8, pady=8)

button6 = tk.Button(
    window,
    text = "6",
    command=lambda: insert_number("6"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#F5F1D5",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
button6.grid(row=6, column=2, padx=8, pady=8)

button1 = tk.Button(
    window,
    text = "1",
    command=lambda: insert_number("1"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#F5F1D5",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
button1.grid(row=7, column=0, padx=8, pady=8)

button2 = tk.Button(
    window,
    text = "2",
    command=lambda: insert_number("2"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#F5F1D5",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
button2.grid(row=7, column=1, padx=8, pady=8)

button3 = tk.Button(
    window,
    text = "3",
    command=lambda: insert_number("3"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#F5F1D5",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
button3.grid(row=7, column=2, padx=8, pady=8)

button_dot = tk.Button(
    window,
    text = ".",
    command=lambda: insert_number("."),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#F5F1D5",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
button_dot.grid(row=8, column=0, padx=8, pady=8)

button0 = tk.Button(
    window,
    text = "0",
    command=lambda: insert_number("0"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#F5F1D5",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
button0.grid(row=8, column=1, padx=8, pady=8)

button_add = tk.Button(
    window,
    text="+",
    command=lambda: set_operation("+"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#FFD580",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
)
button_add.grid(row=5, column=3, padx=8, pady=8)

button_subtract = tk.Button(
    window,
    text="-",
    command=lambda: set_operation("-"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#FFD580",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
)
button_subtract.grid(row=6, column=3, padx=8, pady=8)

button_mul = tk.Button(
    window,
    text="×",
    command=lambda: set_operation("*"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#FFD580",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
)
button_mul.grid(row=7, column=3, padx=8, pady=8)

button_div = tk.Button(
    window,
    text="÷",
    command=lambda: set_operation("/"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#FFD580",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
)
button_div.grid(row=8, column=3, padx=8, pady=8)

button_modulus = tk.Button(
    window,
    text="%",
    command=lambda: set_operation("%"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#FFD580",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
)
button_modulus.grid(row=9, column=0, padx=8, pady=8)

button_floor_divison = tk.Button(
    window,
    text="//",
    command=lambda: set_operation("//"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#FFD580",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
)
button_floor_divison.grid(row=9, column=1, padx=8, pady=8)

button_power = tk.Button(
    window,
    text="^",
    command=lambda: set_operation("^"),
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#FFD580",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
)
button_power.grid(row=8, column=2, padx=8, pady=8)

calculate_button = tk.Button(
    window,
    text="=",
    command=calculate,
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#7CFC00",
    fg="black",
    activebackground="#72E056",
    cursor="hand2",
    highlightthickness=0
    )
calculate_button.grid(row=9, column=2, padx=8, pady=8)

clear_button = tk.Button(
    window,
    text="C",
    command=clear,
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#FF6B6B",
    fg="black",
    activebackground="#C0392B",
    cursor="hand2",
    highlightthickness=0
)
clear_button.grid(row=9, column=3, padx=8, pady=8)

backspace_button = tk.Button(
    window,
    text="⌫",
    command=backspace,
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#FFA500",
    fg="black",
    activebackground="#E67E22",
    cursor="hand2",
    highlightthickness=0
)
backspace_button.grid(row=2, column=3)

button_sqrt = tk.Button(
    window,
    text="√",
    command=calculate_square_root,
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#FFD580",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
)
button_sqrt.grid(row=10, column=0, padx=8, pady=8)

button_square = tk.Button(
    window,
    text="x²",
    command=calculate_square,
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#FFD580",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
)
button_square.grid(row=10, column=1, padx=8, pady=8)

button_reciprocal = tk.Button(
    window,
    text="1/x",
    command=calculate_reciprocal,
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#FFD580",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
)
button_reciprocal.grid(row=10, column=2, padx=8, pady=8)

button_mc = tk.Button(
    window,
    text="MC",
    command=memory_clear,
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#87CEEB",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#ADD8E6",
    cursor="hand2",
    highlightthickness=0
)
button_mc.grid(row=2, column=0, padx=8, pady=5)

button_mr = tk.Button(
    window,
    text="MR",
    command=memory_recall,
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#87CEEB",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#ADD8E6",
    cursor="hand2",
    highlightthickness=0
)
button_mr.grid(row=2, column=1, padx=8, pady=5)

button_mplus = tk.Button(
    window,
    text="M+",
    command=memory_add,
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#87CEEB",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#ADD8E6",
    cursor="hand2",
    highlightthickness=0
)
button_mplus.grid(row=2, column=2, padx=8, pady=5)

button_mminus = tk.Button(
    window,
    text="M-",
    command=memory_subtract,
    width=8,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#87CEEB",
    fg="#333333",
    relief="solid",
    bd=1,
    activebackground="#ADD8E6",
    cursor="hand2",
    highlightthickness=0
)
button_mminus.grid(row=10, column=3, padx=8, pady=8)

window.mainloop()

