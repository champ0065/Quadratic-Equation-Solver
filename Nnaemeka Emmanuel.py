from tkinter import *
from tkinter import messagebox
import math

# Create main window
root = Tk()
root.title("Quadratic Equation Solver")
root.geometry("500x400")
root.config(bg="white")

# Function to solve equation
def solve():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        c = float(entry_c.get())

        if a == 0:
            messagebox.showerror("Error", "Coefficient 'a' cannot be zero!")
            return

        # Discriminant
        d = (b ** 2) - (4 * a * c)

        # Roots
        if d > 0:
            root1 = (-b + math.sqrt(d)) / (2 * a)
            root2 = (-b - math.sqrt(d)) / (2 * a)
            result_label.config(
                text=f"Two Real Roots:\nRoot 1 = {root1:.2f}\nRoot 2 = {root2:.2f}"
            )

        elif d == 0:
            root1 = -b / (2 * a)
            result_label.config(
                text=f"One Real Root:\nRoot = {root1:.2f}"
            )

        else:
            real = -b / (2 * a)
            imag = math.sqrt(abs(d)) / (2 * a)

            result_label.config(
                text=f"Complex Roots:\n{real:.2f}+{imag:.2f}i\n{real:.2f}-{imag:.2f}i"
            )

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers!")

# Function to reset fields
def reset():
    entry_a.delete(0, END)
    entry_b.delete(0, END)
    entry_c.delete(0, END)
    result_label.config(text="No computation yet")

# Title
title = Label(
    root,
    text="Quadratic Equation Solver",
    font=("Arial", 20, "bold"),
    bg="white",
    fg="blue"
)
title.pack(pady=10)

equation = Label(
    root,
    text="ax² + bx + c = 0",
    font=("Arial", 16),
    bg="white"
)
equation.pack()

# Input frame
frame = Frame(root, bg="white")
frame.pack(pady=20)

# Coefficient a
Label(frame, text="Coefficient a:", font=("Arial", 12), bg="white").grid(row=0, column=0, pady=10, padx=10)
entry_a = Entry(frame, width=25)
entry_a.grid(row=0, column=1)

# Coefficient b
Label(frame, text="Coefficient b:", font=("Arial", 12), bg="white").grid(row=1, column=0, pady=10, padx=10)
entry_b = Entry(frame, width=25)
entry_b.grid(row=1, column=1)

# Coefficient c
Label(frame, text="Coefficient c:", font=("Arial", 12), bg="white").grid(row=2, column=0, pady=10, padx=10)
entry_c = Entry(frame, width=25)
entry_c.grid(row=2, column=1)

# Buttons
button_frame = Frame(root, bg="white")
button_frame.pack(pady=15)

solve_btn = Button(
    button_frame,
    text="Solve Equation",
    font=("Arial", 12, "bold"),
    bg="blue",
    fg="white",
    command=solve
)
solve_btn.grid(row=0, column=0, padx=10)

reset_btn = Button(
    button_frame,
    text="Reset",
    font=("Arial", 12, "bold"),
    bg="gray",
    fg="white",
    command=reset
)
reset_btn.grid(row=0, column=1, padx=10)

# Result label
result_label = Label(
    root,
    text="No computation yet",
    font=("Arial", 12),
    bg="white",
    fg="green"
)
result_label.pack(pady=20)

# Run program
root.mainloop()
