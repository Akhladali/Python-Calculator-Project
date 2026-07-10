import tkinter as tk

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
        return "Cannot Divide By Zero"
    return a % b

def floor_div(a, b):
    if b == 0:
        return "Cannot Divide By Zero"
    return a // b

def power(a, b):
    return a ** b

def clear(reset_label = True):
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    if reset_label:
        result_label.config(text="Result will appear here")

def add_numbers():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
    except ValueError:
        result_label.config(text="Please enter valid numbers")
        clear(False)
        return 
    
    result = add(num1, num2)
    result_label.config(text=f"Result: {result}")

def sub_numbers():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
    except ValueError:
        result_label.config(text="Please enter valid numbers")
        clear(False)
        return 
    
    result = sub(num1, num2)
    result_label.config(text=f"Result: {result}")

def mul_numbers():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
    except ValueError:
        result_label.config(text="Please enter valid numbers")
        clear(False)
        return 
    
    result = mul(num1, num2)
    result_label.config(text=f"Result: {result}")

def div_numbers():
    try:
        num1 = float(entry1.get())    
        num2 = float(entry2.get())  
    except ValueError:
        result_label.config(text="Please enter valid numbers")
        clear(False)
        return 
     
    result = div(num1, num2)
    result_label.config(text=f"Result: {result}")

def mod_numbers():
    try:    
        num1 = float(entry1.get())
        num2 = float(entry2.get())
    except ValueError:
        result_label.config(text="Please enter valid numbers")
        clear(False)
        return 
    
    result = modulus(num1, num2)
    result_label.config(text=f"Result: {result}")

def floor_division_numbers():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
    except ValueError:
        result_label.config(text="Please enter valid numbers")
        clear(False)
        return 
    
    result = floor_div(num1, num2)
    result_label.config(text=f"Result: {result}")

def power_numbers():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
    except ValueError:
        result_label.config(text="Please enter valid numbers")
        clear(False)
        return 
    
    result = power(num1, num2)
    result_label.config(text=f"Result: {result}")


window = tk.Tk()
window.configure(bg="#F5F5F5")

for i in range(3):
    window.grid_columnconfigure(i, weight=1)

window.title("Python Calculator")
window.geometry("400x500")
window.resizable(False, False)

label = tk.Label(
    window,
    text ="Calculator",
    font=("Segoe UI", 20, "bold"),
    fg="#222222",
    bg="#F5F5F5"
    )
label.grid(row = 0, column = 0, columnspan = 3, pady = 5)

entry1 = tk.Entry(
    window,
    width=25,
    font=("Segoe UI", 14),
    justify="right"
    )
entry1.grid(row = 1, column = 0, columnspan=3, padx=40, pady = 5, sticky="ew")

entry2 = tk.Entry(
    window,
    width=25,
    font=("Segoe UI", 14),
    justify="right"
    )
entry2.grid(row = 2, column = 0, columnspan = 3, padx=40, pady = 5, sticky="ew")

result_label = tk.Label(
    window,
    text="Result will appear here",
    font=("Segoe UI", 12, "bold"),
    fg="#111111",
    bg="#F5F5F5"
    )
result_label.grid(row = 3, column = 0, columnspan = 3, pady = 5)

Add_button = tk.Button(
    window,
    text="Add",
    command=add_numbers,
    width=12,
    pady=5,
    bg="beige",
    fg="#333333",
    relief="solid",
    bd=1,
    font=("Segoe UI", 10),
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
Add_button.grid(row=4, column=0, padx=8, pady = 8, sticky="ew")

Subtract_button = tk.Button(
    window,
    text="Subtract",
    command=sub_numbers,
    width=12,
    pady=5,
    bg="beige",
    fg="#333333",
    relief="solid",
    bd=1,
    font=("Segoe UI", 10),
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
Subtract_button.grid(row=4, column=1, padx=8, pady = 8, sticky="ew")

Multiply_button = tk.Button(
    window,
    text="Multiply",
    command=mul_numbers,
    width=12,
    pady=5,
    bg="beige",
    fg="#333333",
    relief="solid",
    bd=1,
    font=("Segoe UI", 10),
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
Multiply_button.grid(row=4, column=2, padx=8, pady=8, sticky="ew")

Divide_button = tk.Button(
    window,
    text="Divide",
    command=div_numbers,
    width=12,
    pady=5,
    bg="beige",
    fg="#333333",
    relief="solid",
    bd=1,
    font=("Segoe UI", 10),
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
Divide_button.grid(row= 5, column=0, padx=8, pady=8, sticky="ew")

Modulus_button = tk.Button(
    window,
    text="Modulus",
    command=mod_numbers,
    width=12,
    pady=5,
    bg="beige",
    fg="#333333",
    relief="solid",
    bd=1,
    font=("Segoe UI", 10),
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
Modulus_button.grid(row=5, column= 1, padx=8, pady=8, sticky="ew")

Floor_div_button = tk.Button(
    window,
    text="Floor Division",
    command=floor_division_numbers,
    width=12,
    pady=5,
    bg="beige",
    fg="#333333",
    relief="solid",
    bd=1,
    font=("Segoe UI", 10),
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
Floor_div_button.grid(row=5, column=2, padx=8, pady=8, sticky="ew")

Powerbutton = tk.Button(
    window,
    text="Power",
    command=power_numbers,
    width=12,
    pady=5,
    bg="beige",
    fg="#333333",
    relief="solid",
    bd=1,
    font=("Segoe UI", 10),
    activebackground="#E5E5E5",
    cursor="hand2",
    highlightthickness=0
    )
Powerbutton.grid(row=6, column=0, padx=8, pady=8, sticky="ew")

Clear_button = tk.Button(
    window,
    text="Clear",
    command=clear,
    width=12,
    pady=5,
    bg="#E74C3C",
    fg="white",
    activebackground="#C0392B",
    cursor="hand2",
    highlightthickness=0
    )
Clear_button.grid(row=6, column=1, padx=8, pady=8, sticky="ew")

window.mainloop()

