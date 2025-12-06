import tkinter as tk
from tkinter import messagebox
from database import init_db
from graphs import show_bmi_graph

# Initialize database
con, cur = init_db()

# ------------------------------
# BMI Calculation Logic
# ------------------------------
def calculate_bmi():
    try:
        w = float(weight_entry.get())
        h = float(height_entry.get())

        if w <= 0 or h <= 0:
            messagebox.showerror("Error", "Weight and height must be positive values.")
            return

        bmi = w / (h * h)
        result.set(f"Your BMI: {bmi:.2f}")

        if bmi < 18.5:
            status.set("Category: Underweight")
        elif bmi < 24.9:
            status.set("Category: Normal Weight")
        elif bmi < 29.9:
            status.set("Category: Overweight")
        else:
            status.set("Category: Obese")

        cur.execute("INSERT INTO records(weight, height, bmi) VALUES (?, ?, ?)",
                    (w, h, bmi))
        con.commit()

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values!")


# ------------------------------
# Show Graph
# ------------------------------
def view_graph():
    cur.execute("SELECT bmi FROM records")
    records = cur.fetchall()

    if not show_bmi_graph(records):
        messagebox.showinfo("No Data", "No BMI records to display yet!")


# ------------------------------
# GUI Setup
# ------------------------------
app = tk.Tk()
app.title("Advanced BMI Calculator")
app.geometry("350x400")
app.resizable(False, False)

tk.Label(app, text="BMI CALCULATOR", font=("Arial", 18, "bold")).pack(pady=10)

tk.Label(app, text="Weight (kg):", font=("Arial", 12)).pack()
weight_entry = tk.Entry(app, font=("Arial", 12))
weight_entry.pack(pady=5)

tk.Label(app, text="Height (m):", font=("Arial", 12)).pack()
height_entry = tk.Entry(app, font=("Arial", 12))
height_entry.pack(pady=5)

result = tk.StringVar()
status = tk.StringVar()

tk.Button(app, text="Calculate BMI", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
          command=calculate_bmi).pack(pady=15)

tk.Label(app, textvariable=result, font=("Arial", 14)).pack()
tk.Label(app, textvariable=status, font=("Arial", 12, "italic")).pack()

tk.Button(app, text="Show BMI Trend Graph", font=("Arial", 11, "bold"),
          bg="#2196F3", fg="white", command=view_graph).pack(pady=20)

tk.Label(app, text="Developed by Logesh", font=("Arial", 10, "italic"), fg="gray").pack(pady=10)

app.mainloop()
