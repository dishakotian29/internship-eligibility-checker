import tkinter as tk

def check_eligibility():
    try:
        cgpa = float(entry_cgpa.get())
        attendance = float(entry_attendance.get())
        backlog = entry_backlog.get().lower()

        if cgpa >= 7 and attendance >= 75 and backlog == "no":
            result_label.config(text="✅ Eligible for Internship", fg="green")
        else:
            result_label.config(text="❌ Not Eligible", fg="red")

    except:
        result_label.config(text="Enter valid inputs!", fg="orange")

# Window
root = tk.Tk()
root.title("Internship Eligibility Checker")
root.geometry("350x300")

# Heading
tk.Label(root, text="Internship Checker", font=("Arial", 16)).pack(pady=10)

# CGPA
tk.Label(root, text="Enter CGPA:").pack()
entry_cgpa = tk.Entry(root)
entry_cgpa.pack()

# Attendance
tk.Label(root, text="Enter Attendance (%):").pack()
entry_attendance = tk.Entry(root)
entry_attendance.pack()


tk.Label(root, text="Any Backlogs? (Yes/No):").pack()
entry_backlog = tk.Entry(root)
entry_backlog.pack()

tk.Button(root, text="Check Eligibility", command=check_eligibility).pack(pady=10)


result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()

root.mainloop()