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
    return max(log["id"] for log in logs ) + 1
def add_log(logs):
    print("\n--- Add NEW Robot Test ---")
    
    
    robot_name = input("Robot name: ")
    test_type = input("Test type: ")
    battery = float(input("Battery %: "))
    temperature = float(input("Temperature °C: "))
    distance = float(input("Distance traveled (m): "))
    speed = float(input("Speed (m/s): "))
    status = input("Status (Success/Failed): ")

    error = "None"
    if status.lower() == "failed":
        print("\nError Types:")
        print("1. Motor Error")
        print("2. Sensor Error")
        print("3. Low Battery")
        print("4. Navigation Error")
        print("5. Overheating")
        print("6. Unknown Error")
        choice = input("Choose error type: ")

        errors = {
            "1": "Motor Error",
            "2": "Sensor Error",
            "3": "Low Battery",
            "4": "Navigation Error",
            "5": "Overheating",
            "6": "Unknown Error"
        }

        error = errors.get(choice, "Unknown Error")

    notes = input("Notes: ")
    log = {
        "id": generate_id(logs),
        "robot_name": robot_name,
        "test_type": test_type,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "battery": battery,
        "temperature": temperature,
        "distance": distance,
        "speed": speed,
        "status": status.capitalize(),
        "error": error,
        "notes": notes
    }

    logs.append(log)
    save_logs(logs)

    print("\nLog added successfully.")


def view_logs(logs):
    print("\n--- All Robot Logs ---")

    if not logs:
        print("No logs found.")
        return

    for log in logs:
        print_log(log)


def print_log(log):
    print("\n------------------------------")
    print(f"ID: {log['id']}")
    print(f"Robot Name: {log['robot_name']}")
    print(f"Test Type: {log['test_type']}")
    print(f"Date: {log['date']}")
    print(f"Battery: {log['battery']}%")
    print(f"Temperature: {log['temperature']}°C")
    print(f"Distance: {log['distance']} m")
    print(f"Speed: {log['speed']} m/s")
    print(f"Status: {log['status']}")
    print(f"Error: {log['error']}")
    print(f"Notes: {log['notes']}")


def search_logs(logs):
    print("\n--- Search Logs ---")
    print("1. Search by Robot Name")
    print("2. Search by Status")
    print("3. Search by Test Type")
    print("4. Search by Error Type")

    choice = input("Choose: ")

    if choice == "1":
        keyword = input("Robot name: ").lower()
        results = [log for log in logs if keyword in log["robot_name"].lower()]

    elif choice == "2":
        keyword = input("Status (Success/Failed): ").lower()
        results = [log for log in logs if keyword == log["status"].lower()]

    elif choice == "3":
        keyword = input("Test type: ").lower()
        results = [log for log in logs if keyword in log["test_type"].lower()]

    elif choice == "4":
        keyword = input("Error type: ").lower()
        results = [log for log in logs if keyword in log["error"].lower()]

    else:
        print("Invalid choice.")
        return

    if not results:
        print("No matching logs found.")
    else:
        for log in results:
            print_log(log)


def update_log(logs):
    print("\n--- Update Log ---")

    try:
        log_id = int(input("Enter log ID to update: "))
    except:
        print("Invalid ID.")
        return

    for log in logs:
        if log["id"] == log_id:
            print_log(log)

            print("\nLeave empty if you do not want to change a field.")

            robot_name = input("New robot name: ")
            test_type = input("New test type: ")
            battery = input("New battery %: ")
            temperature = input("New temperature °C: ")
            distance = input("New distance (m): ")
            speed = input("New speed (m/s): ")
            status = input("New status (Success/Failed): ")
            error = input("New error: ")
            notes = input("New notes: ")

            if robot_name:
                log["robot_name"] = robot_name

            if test_type:
                log["test_type"] = test_type

            if battery:
                log["battery"] = float(battery)

            if temperature:
                log["temperature"] = float(temperature)

            if distance:
                log["distance"] = float(distance)

            if speed:
                log["speed"] = float(speed)

            if status:
                log["status"] = status.capitalize()

            if error:
                log["error"] = error

            if notes:
                log["notes"] = notes

            save_logs(logs)
            print("\nLog updated successfully.")
            return

    print("Log ID not found.")


def delete_log(logs):
    print("\n--- Delete Log ---")

    try:
        log_id = int(input("Enter log ID to delete: "))
    except:
        print("Invalid ID.")
        return

    for log in logs:
        if log["id"] == log_id:
            logs.remove(log)
            save_logs(logs)
            print("Log deleted successfully.")
            return

    print("Log ID not found.")


def show_statistics(logs):
    print("\n--- Statistics ---")

    if not logs:
        print("No logs available.")
        return

    total = len(logs)
    success = sum(1 for log in logs if log["status"].lower() == "success")
    failed = sum(1 for log in logs if log["status"].lower() == "failed")
    success_rate = (success / total) * 100

    avg_battery = sum(log["battery"] for log in logs) / total
    avg_temperature = sum(log["temperature"] for log in logs) / total
    max_temperature = max(log["temperature"] for log in logs)
    total_distance = sum(log["distance"] for log in logs)

    errors = {}

    for log in logs:
        error = log["error"]

        if error != "None":
            errors[error] = errors.get(error, 0) + 1

    most_common_error = "None"

    if errors:
        most_common_error = max(errors, key=errors.get)

    print(f"Total Tests: {total}")
    print(f"Successful Tests: {success}")
    print(f"Failed Tests: {failed}")
    print(f"Success Rate: {success_rate:.2f}%")
    print(f"Average Battery: {avg_battery:.2f}%")
    print(f"Average Temperature: {avg_temperature:.2f}°C")
    print(f"Highest Temperature: {max_temperature}°C")
    print(f"Total Distance: {total_distance:.2f} m")
    print(f"Most Common Error: {most_common_error}")


def export_txt_report(logs):
    if not logs:
        print("No logs to export.")
        return

    with open("robotics_report.txt", "w", encoding="utf-8") as file:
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

    print("TXT report exported successfully.")


def export_csv(logs):
    if not logs:
        print("No logs to export.")
        return

    with open("robotics_logs.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "id",
            "robot_name",
            "test_type",
            "date",
            "battery",
            "temperature",
            "distance",
            "speed",
            "status",
            "error",
            "notes"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(logs)

    print("CSV file exported successfully.")


def simulate_robot_test(logs):
    robot_names = ["Rover-01", "Bot-X", "Scout-7", "MiniBot", "AutoNav"]
    test_types = ["Navigation", "Obstacle Avoidance", "Battery Test", "Speed Test", "Sensor Test"]
    error_types = [
        "Motor Error",
        "Sensor Error",
        "Low Battery",
        "Navigation Error",
        "Overheating",
        "Unknown Error"
    ]

    battery = random.randint(10, 100)
    temperature = random.randint(25, 90)
    distance = round(random.uniform(1, 50), 2)
    speed = round(random.uniform(0.1, 3.0), 2)

    status = random.choice(["Success", "Failed"])

    error = "None"

    if status == "Failed":
        error = random.choice(error_types)

    log = {
        "id": generate_id(logs),
        "robot_name": random.choice(robot_names),
        "test_type": random.choice(test_types),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "battery": battery,
        "temperature": temperature,
        "distance": distance,
        "speed": speed,
        "status": status,
        "error": error,
        "notes": "Auto-generated robot test simulation."
    }

    logs.append(log)
    save_logs(logs)

    print("\nSimulated robot test added successfully.")
    print_log(log)


def show_menu():
    print("\n==============================")
    print("     ROBOTICS LOG MANAGER")
    print("==============================")
    print("1. Add New Robot Test")
    print("2. View All Logs")
    print("3. Search Logs")
    print("4. Update Log")
    print("5. Delete Log")
    print("6. Show Statistics")
    print("7. Export TXT Report")
    print("8. Export CSV File")
    print("9. Simulate Robot Test")
    print("0. Exit")


def main():
    logs = load_logs()

    while True:
        show_menu()
        choice = input("Choose: ")

        if choice == "1":
            add_log(logs)

        elif choice == "2":
            view_logs(logs)

        elif choice == "3":
            search_logs(logs)

        elif choice == "4":
            update_log(logs)

        elif choice == "5":
            delete_log(logs)

        elif choice == "6":
            show_statistics(logs)

        elif choice == "7":
            export_txt_report(logs)

        elif choice == "8":
            export_csv(logs)

        elif choice == "9":
            simulate_robot_test(logs)

        elif choice == "0":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Try again.")


main()