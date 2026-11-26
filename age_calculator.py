
import tkinter as tk
from tkinter import messagebox
from datetime import date
import calendar

def calculate_age():
    try:
        dob_text = dob_entry.get()

        # Convert input into date
        dob = date.fromisoformat(dob_text)
        today = date.today()

        # Check future date
        if dob > today:
            messagebox.showerror(
                "Invalid Date",
                "Date of birth cannot be in the future!"
            )
            return

        # Calculate age
        years = today.year - dob.year
        months = today.month - dob.month
        days = today.day - dob.day

        if days < 0:
            months -= 1

            previous_month = today.month - 1
            previous_year = today.year

            if previous_month == 0:
                previous_month = 12
                previous_year -= 1

            days += calendar.monthrange(
                previous_year, previous_month
            )[1]

        if months < 0:
            years -= 1
            months += 12

        result_label.config(
            text=f"Your Age:\n{years} Years, "
                 f"{months} Months, {days} Days"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid date in YYYY-MM-DD format."
        )


# Main window
root = tk.Tk()
root.title("Age Calculator")
root.geometry("450x350")
root.configure(bg="#EAF2F8")
root.resizable(False, False)

# Heading
heading = tk.Label(
    root,
    text="AGE CALCULATOR",
    font=("Arial", 22, "bold"),
    bg="#EAF2F8",
    fg="#1A5276"
)
heading.pack(pady=25)

# Instruction
instruction = tk.Label(
    root,
    text="Enter your Date of Birth (YYYY-MM-DD)",
    font=("Arial", 11),
    bg="#EAF2F8"
)
instruction.pack(pady=10)

# Date input
dob_entry = tk.Entry(
    root,
    font=("Arial", 14),
    justify="center",
    width=20
)
dob_entry.pack(pady=10)

# Calculate button
calculate_button = tk.Button(
    root,
    text="Calculate Age",
    font=("Arial", 12, "bold"),
    bg="#2874A6",
    fg="white",
    command=calculate_age,
    padx=15,
    pady=8
)
calculate_button.pack(pady=20)

# Result
result_label = tk.Label(
    root,
    text="Your age will appear here",
    font=("Arial", 14, "bold"),
    bg="#EAF2F8",
    fg="#1A5276",
    wraplength=400
)
result_label.pack(pady=10)

# Run application
root.mainloop()

