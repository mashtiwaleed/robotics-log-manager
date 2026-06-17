import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import csv
import random
from datetime import datetime
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "robot_logs.json")


def load_logs():
    if not os.path.exists(FILENAME):
        return []
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return []


def save_logs(logs):
    with open(FILENAME, "w", encoding="utf-8") as file:
        json.dump(logs, file, indent=4)


def generate_id(logs):
    if not logs:
        return 1
    return max(log["id"] for log in logs) + 1


logs = load_logs()


def refresh_table(data=None):
    for row in table.get_children():
        table.delete(row)

    data = data if data is not None else logs

    for log in data:
        table.insert("", "end", values=(
            log["id"],
            log["robot_name"],
            log["test_type"],
            log["date"],
            log["battery"],
            log["temperature"],
            log["distance"],
            log["speed"],
            log["status"],
            log["error"],
            log["notes"]
        ))


def clear_inputs():
    robot_name_entry.delete(0, tk.END)
    test_type_entry.delete(0, tk.END)
    battery_entry.delete(0, tk.END)
    temperature_entry.delete(0, tk.END)
    distance_entry.delete(0, tk.END)
    speed_entry.delete(0, tk.END)
    status_var.set("Success")
    error_var.set("None")
    notes_entry.delete(0, tk.END)


def add_log():
    try:
        log = {
            "id": generate_id(logs),
            "robot_name": robot_name_entry.get(),
            "test_type": test_type_entry.get(),
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "battery": float(battery_entry.get()),
            "temperature": float(temperature_entry.get()),
            "distance": float(distance_entry.get()),
            "speed": float(speed_entry.get()),
            "status": status_var.get(),
            "error": error_var.get(),
            "notes": notes_entry.get()
        }

        if not log["robot_name"] or not log["test_type"]:
            messagebox.showerror("Error", "Robot name and test type are required.")
            return

        logs.append(log)
        save_logs(logs)
        refresh_table()
        clear_inputs()
        messagebox.showinfo("Success", "Robot log added successfully.")

    except ValueError:
        messagebox.showerror("Error", "Battery, temperature, distance, and speed must be numbers.")


def delete_log():
    selected = table.selection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a log to delete.")
        return

    values = table.item(selected[0], "values")
    log_id = int(values[0])

    for log in logs:
        if log["id"] == log_id:
            logs.remove(log)
            break

    save_logs(logs)
    refresh_table()
    clear_inputs()
    messagebox.showinfo("Deleted", "Log deleted successfully.")


def update_log():
    selected = table.selection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a log to update.")
        return

    values = table.item(selected[0], "values")
    log_id = int(values[0])

    try:
        for log in logs:
            if log["id"] == log_id:
                log["robot_name"] = robot_name_entry.get()
                log["test_type"] = test_type_entry.get()
                log["battery"] = float(battery_entry.get())
                log["temperature"] = float(temperature_entry.get())
                log["distance"] = float(distance_entry.get())
                log["speed"] = float(speed_entry.get())
                log["status"] = status_var.get()
                log["error"] = error_var.get()
                log["notes"] = notes_entry.get()
                break

        save_logs(logs)
        refresh_table()
        clear_inputs()
        messagebox.showinfo("Updated", "Log updated successfully.")

    except ValueError:
        messagebox.showerror("Error", "Numeric fields must contain numbers.")


def select_log(event):
    selected = table.selection()

    if not selected:
        return

    values = table.item(selected[0], "values")
    clear_inputs()

    robot_name_entry.insert(0, values[1])
    test_type_entry.insert(0, values[2])
    battery_entry.insert(0, values[4])
    temperature_entry.insert(0, values[5])
    distance_entry.insert(0, values[6])
    speed_entry.insert(0, values[7])
    status_var.set(values[8])
    error_var.set(values[9])
    notes_entry.insert(0, values[10])


def search_logs():
    keyword = search_entry.get().lower()

    if not keyword:
        refresh_table()
        return

    results = []

    for log in logs:
        if (
            keyword in log["robot_name"].lower()
            or keyword in log["test_type"].lower()
            or keyword in log["status"].lower()
            or keyword in log["error"].lower()
            or keyword in log["notes"].lower()
        ):
            results.append(log)

    refresh_table(results)


def show_statistics():
    if not logs:
        messagebox.showinfo("Statistics", "No logs available.")
        return

    total = len(logs)
    success = sum(1 for log in logs if log["status"] == "Success")
    failed = sum(1 for log in logs if log["status"] == "Failed")
    success_rate = (success / total) * 100

    avg_battery = sum(log["battery"] for log in logs) / total
    avg_temp = sum(log["temperature"] for log in logs) / total
    max_temp = max(log["temperature"] for log in logs)
    total_distance = sum(log["distance"] for log in logs)

    errors = {}

    for log in logs:
        if log["error"] != "None":
            errors[log["error"]] = errors.get(log["error"], 0) + 1

    most_common_error = "None"
    if errors:
        most_common_error = max(errors, key=errors.get)

    stats = f"""
Total Tests: {total}
Successful Tests: {success}
Failed Tests: {failed}
Success Rate: {success_rate:.2f}%

Average Battery: {avg_battery:.2f}%
Average Temperature: {avg_temp:.2f}°C
Highest Temperature: {max_temp}°C
Total Distance: {total_distance:.2f} m

Most Common Error: {most_common_error}
"""

    messagebox.showinfo("Statistics", stats)


def simulate_test():
    robot_names = ["Rover-01", "Bot-X", "Scout-7", "MiniBot", "AutoNav"]
    test_types = ["Navigation", "Obstacle Avoidance", "Battery Test", "Speed Test", "Sensor Test"]
    error_types = ["Motor Error", "Sensor Error", "Low Battery", "Navigation Error", "Overheating", "Unknown Error"]

    status = random.choice(["Success", "Failed"])
    error = "None"

    if status == "Failed":
        error = random.choice(error_types)

    log = {
        "id": generate_id(logs),
        "robot_name": random.choice(robot_names),
        "test_type": random.choice(test_types),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "battery": random.randint(10, 100),
        "temperature": random.randint(25, 90),
        "distance": round(random.uniform(1, 50), 2),
        "speed": round(random.uniform(0.1, 3.0), 2),
        "status": status,
        "error": error,
        "notes": "Auto-generated robot test simulation."
    }

    logs.append(log)
    save_logs(logs)
    refresh_table()


def export_csv():
    if not logs:
        messagebox.showwarning("Warning", "No logs to export.")
        return

    filename = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv")]
    )

    if not filename:
        return

    with open(filename, "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "id", "robot_name", "test_type", "date", "battery",
            "temperature", "distance", "speed", "status", "error", "notes"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(logs)

    messagebox.showinfo("Exported", "CSV exported successfully.")


def export_txt():
    if not logs:
        messagebox.showwarning("Warning", "No logs to export.")
        return

    filename = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")]
    )

    if not filename:
        return

    with open(filename, "w", encoding="utf-8") as file:
        file.write("Robotics Log Manager Report\n")
        file.write("===========================\n\n")

        for log in logs:
            file.write(f"ID: {log['id']}\n")
            file.write(f"Robot Name: {log['robot_name']}\n")
            file.write(f"Test Type: {log['test_type']}\n")
            file.write(f"Date: {log['date']}\n")
            file.write(f"Battery: {log['battery']}%\n")
            file.write(f"Temperature: {log['temperature']}°C\n")
            file.write(f"Distance: {log['distance']} m\n")
            file.write(f"Speed: {log['speed']} m/s\n")
            file.write(f"Status: {log['status']}\n")
            file.write(f"Error: {log['error']}\n")
            file.write(f"Notes: {log['notes']}\n")
            file.write("---------------------------\n")

    messagebox.showinfo("Exported", "TXT report exported successfully.")


# GUI Window
root = tk.Tk()
root.title("Robotics Log Manager")
root.geometry("1350x800")
root.state("zoomed")
root.configure(bg="#101820")

title = tk.Label(
    root,
    text="Robotics Log Manager",
    font=("Arial", 26, "bold"),
    fg="#00ff99",
    bg="#101820"
)
title.pack(pady=10)

main_frame = tk.Frame(root, bg="#101820")
main_frame.pack(fill="both", expand=True, padx=15, pady=10)

# LEFT SCROLL AREA
left_container = tk.Frame(main_frame, bg="#101820", width=300)
left_container.pack(side="left", fill="y", padx=10)

canvas = tk.Canvas(left_container, bg="#101820", highlightthickness=0, width=300)
canvas.pack(side="left", fill="both", expand=True)

left_scrollbar = ttk.Scrollbar(left_container, orient="vertical", command=canvas.yview)
left_scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=left_scrollbar.set)

form_frame = tk.LabelFrame(
    canvas,
    text="Robot Test Details",
    font=("Arial", 12, "bold"),
    fg="white",
    bg="#101820",
    padx=10,
    pady=10
)

canvas_window = canvas.create_window((0, 0), window=form_frame, anchor="nw")


def update_scroll_region(event):
    canvas.configure(scrollregion=canvas.bbox("all"))


form_frame.bind("<Configure>", update_scroll_region)

table_frame = tk.Frame(main_frame, bg="#101820")
table_frame.pack(side="right", fill="both", expand=True)

# Inputs
tk.Label(form_frame, text="Robot Name", bg="#101820", fg="white").pack(anchor="w")
robot_name_entry = tk.Entry(form_frame, width=30)
robot_name_entry.pack(pady=2)

tk.Label(form_frame, text="Test Type", bg="#101820", fg="white").pack(anchor="w")
test_type_entry = tk.Entry(form_frame, width=30)
test_type_entry.pack(pady=2)

tk.Label(form_frame, text="Battery %", bg="#101820", fg="white").pack(anchor="w")
battery_entry = tk.Entry(form_frame, width=30)
battery_entry.pack(pady=2)

tk.Label(form_frame, text="Temperature °C", bg="#101820", fg="white").pack(anchor="w")
temperature_entry = tk.Entry(form_frame, width=30)
temperature_entry.pack(pady=2)

tk.Label(form_frame, text="Distance (m)", bg="#101820", fg="white").pack(anchor="w")
distance_entry = tk.Entry(form_frame, width=30)
distance_entry.pack(pady=2)

tk.Label(form_frame, text="Speed (m/s)", bg="#101820", fg="white").pack(anchor="w")
speed_entry = tk.Entry(form_frame, width=30)
speed_entry.pack(pady=2)

tk.Label(form_frame, text="Status", bg="#101820", fg="white").pack(anchor="w")
status_var = tk.StringVar(value="Success")
status_menu = ttk.Combobox(
    form_frame,
    textvariable=status_var,
    values=["Success", "Failed"],
    state="readonly",
    width=27
)
status_menu.pack(pady=2)

tk.Label(form_frame, text="Error Type", bg="#101820", fg="white").pack(anchor="w")
error_var = tk.StringVar(value="None")
error_menu = ttk.Combobox(
    form_frame,
    textvariable=error_var,
    values=[
        "None",
        "Motor Error",
        "Sensor Error",
        "Low Battery",
        "Navigation Error",
        "Overheating",
        "Unknown Error"
    ],
    state="readonly",
    width=27
)
error_menu.pack(pady=2)

tk.Label(form_frame, text="Notes", bg="#101820", fg="white").pack(anchor="w")
notes_entry = tk.Entry(form_frame, width=30)
notes_entry.pack(pady=2)

# Buttons
tk.Button(form_frame, text="Add Log", width=25, command=add_log).pack(pady=2)
tk.Button(form_frame, text="Update Selected", width=25, command=update_log).pack(pady=2)
tk.Button(form_frame, text="Delete Selected", width=25, command=delete_log).pack(pady=2)
tk.Button(form_frame, text="Clear Inputs", width=25, command=clear_inputs).pack(pady=2)
tk.Button(form_frame, text="Simulate Test", width=25, command=simulate_test).pack(pady=2)
tk.Button(form_frame, text="Statistics", width=25, command=show_statistics).pack(pady=2)
tk.Button(form_frame, text="Export CSV", width=25, command=export_csv).pack(pady=2)
tk.Button(form_frame, text="Export TXT", width=25, command=export_txt).pack(pady=2)

# Search
search_frame = tk.Frame(table_frame, bg="#101820")
search_frame.pack(fill="x", pady=5)

search_entry = tk.Entry(search_frame, width=50)
search_entry.pack(side="left", padx=5)

tk.Button(search_frame, text="Search", command=search_logs).pack(side="left", padx=5)
tk.Button(search_frame, text="Reset", command=refresh_table).pack(side="left", padx=5)

# Table Container
table_container = tk.Frame(table_frame, bg="#101820")
table_container.pack(fill="both", expand=True)

columns = (
    "ID",
    "Robot",
    "Test Type",
    "Date",
    "Battery",
    "Temp",
    "Distance",
    "Speed",
    "Status",
    "Error",
    "Notes"
)

table_scroll_y = ttk.Scrollbar(table_container, orient="vertical")
table_scroll_x = ttk.Scrollbar(table_container, orient="horizontal")

table = ttk.Treeview(
    table_container,
    columns=columns,
    show="headings",
    yscrollcommand=table_scroll_y.set,
    xscrollcommand=table_scroll_x.set
)

table_scroll_y.config(command=table.yview)
table_scroll_x.config(command=table.xview)

column_widths = {
    "ID": 50,
    "Robot": 120,
    "Test Type": 160,
    "Date": 170,
    "Battery": 90,
    "Temp": 80,
    "Distance": 100,
    "Speed": 80,
    "Status": 100,
    "Error": 150,
    "Notes": 350
}

for col in columns:
    table.heading(col, text=col)
    table.column(
        col,
        width=column_widths[col],
        minwidth=column_widths[col],
        anchor="center"
    )

table.grid(row=0, column=0, sticky="nsew")
table_scroll_y.grid(row=0, column=1, sticky="ns")
table_scroll_x.grid(row=1, column=0, sticky="ew")

table_container.grid_rowconfigure(0, weight=1)
table_container.grid_columnconfigure(0, weight=1)

table.bind("<<TreeviewSelect>>", select_log)

refresh_table()

root.mainloop()