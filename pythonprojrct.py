import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt

# Create main window
root = tk.Tk()
root.title("Employee Performance Analyzer")
root.geometry("420x480")
root.config(bg="#f5f5f5")

# Skill categories
skills = ["Teamwork", "Communication", "Punctuality", "Problem Solving", "Productivity"]
entries = {}

# Heading
tk.Label(root, text="Employee Performance Analyzer", font=("Arial", 16, "bold"), bg="#f5f5f5", fg="#333").pack(pady=10)
tk.Label(root, text="Enter Employee Name:", font=("Arial", 12), bg="#f5f5f5").pack(pady=5)
name_entry = tk.Entry(root, width=30)
name_entry.pack()

# Skill rating entries
tk.Label(root, text="Enter Ratings (0 - 10):", font=("Arial", 12, "italic"), bg="#f5f5f5").pack(pady=5)

for skill in skills:
    frame = tk.Frame(root, bg="#f5f5f5")
    frame.pack(pady=3)
    tk.Label(frame, text=f"{skill}:", font=("Arial", 12), bg="#f5f5f5", width=15, anchor="w").pack(side="left")
    e = tk.Entry(frame, width=10)
    e.pack(side="left")
    entries[skill] = e

# Function to calculate performance
def analyze_performance():
    try:
        name = name_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Please enter employee name.")
            return

        ratings = np.array([float(entries[skill].get()) for skill in skills])

        # Validate ratings
        if any(r < 0 or r > 10 for r in ratings):
            messagebox.showerror("Invalid Input", "Ratings must be between 0 and 10.")
            return

        total = np.sum(ratings)
        avg = np.mean(ratings)

        # Grade calculation
        if avg >= 9:
            grade = "Outstanding 🌟"
        elif avg >= 8:
            grade = "Excellent"
        elif avg >= 7:
            grade = "Very Good"
        elif avg >= 5:
            grade = "Average"
        else:
            grade = "Needs Improvement"

        result = (
            f"Employee: {name}\n"
            f"Total Score: {total:.1f} / 50\n"
            f"Average Score: {avg:.2f}\n"
            f"Performance: {grade}"
        )

        messagebox.showinfo("Performance Report", result)

        # Bar chart
        plt.figure(figsize=(6, 4))
        plt.bar(skills, ratings, color="skyblue")
        plt.title(f"{name}'s Performance Analysis")
        plt.xlabel("Skill Areas")
        plt.ylabel("Ratings (out of 10)")
        plt.ylim(0, 10)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.show()

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric ratings for all fields.")

# Buttons
tk.Button(root, text="Analyze Performance", command=analyze_performance, font=("Arial", 12, "bold"),
          bg="#4CAF50", fg="white", width=20).pack(pady=15)

def clear_fields():
    name_entry.delete(0, tk.END)
    for e in entries.values():
        e.delete(0, tk.END)

tk.Button(root, text="Clear All", command=clear_fields, font=("Arial", 12, "bold"),
          bg="#f44336", fg="white", width=20).pack(pady=5)

root.mainloop()