
from dataclasses import dataclass, asdict
from datetime import datetime
import csv
import json
import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# 1. FILE NAMES
# ==========================================

JSON_FILE = "fitness.json"
CSV_FILE = "fitness.csv"


# ==========================================
# 2. LAMBDA FUNCTION
# ==========================================

calculate_average = lambda total, count: total / count


# ==========================================
# 3. DATACLASS
# ==========================================

@dataclass
class Fitness:
    date: str
    daily_activity: str
    workout_name: str
    workout_duration: float
    steps: int
    calories_burned: float
    sleep_hours: float
    status: str


# ==========================================
# 4. INPUT VALIDATION FUNCTIONS
# ==========================================

def get_number(message, number_type=float):
    while True:
        try:
            value = number_type(input(message))

            if value < 0:
                print("Value cannot be negative.")
            else:
                return value

        except ValueError:
            print("Invalid input! Enter a valid number.")


def get_date():
    while True:
        date = input("Enter Date (DD-MM-YYYY): ").strip()

        try:
            datetime.strptime(date, "%d-%m-%Y")
            return date
        except ValueError:
            print("Invalid date format! Use DD-MM-YYYY.")


def get_status(steps):
    if steps >= 10000:
        return "Good Fitness"
    elif steps >= 5000:
        return "Moderate Fitness"
    else:
        return "Increase Physical Activity"


# ==========================================
# 5. JSON FILE HANDLING
# ==========================================

def save_json(records):
    try:
        fitness_data = [asdict(fitness) for fitness in records]

        with open(JSON_FILE, "w") as file:
            json.dump(fitness_data, file, indent=4)

        print("Fitness records saved successfully!")

    except OSError as error:
        print("Error saving JSON file:", error)


def load_json():
    try:
        with open(JSON_FILE, "r") as file:
            fitness_data = json.load(file)

        records = []

        for record in fitness_data:
            fitness = Fitness(**record)
            records.append(fitness)

        print("Fitness records loaded successfully!")
        return records

    except FileNotFoundError:
        print("No existing JSON file found.")
        return []

    except (json.JSONDecodeError, TypeError, KeyError) as error:
        print("Error reading JSON file:", error)
        return []


# ==========================================
# 6. FITNESS MANAGEMENT FUNCTIONS
# ==========================================

def add_fitness(records):
    print("\n--- ADD FITNESS DETAILS ---")

    date = get_date()

    for fitness in records:
        if fitness.date == date:
            print("Record already exists for this date!")
            return

    daily_activity = input("Enter Daily Activity: ").strip()
    workout_name = input("Enter Workout Name: ").strip()

    workout_duration = get_number("Enter Workout Duration: ")
    steps = get_number("Enter Total Steps: ", int)
    calories_burned = get_number("Enter Calories Burned: ")
    sleep_hours = get_number("Enter Sleep Hours: ")

    status = get_status(steps)

    fitness = Fitness(
        date,
        daily_activity,
        workout_name,
        workout_duration,
        steps,
        calories_burned,
        sleep_hours,
        status
    )

    records.append(fitness)
    save_json(records)

    print("Fitness record added successfully!")


def display_fitness(fitness):
    print("\nDate:", fitness.date)
    print("Daily Activity:", fitness.daily_activity)
    print("Workout Name:", fitness.workout_name)
    print("Workout Duration:", fitness.workout_duration)
    print("Total Steps:", fitness.steps)
    print("Calories Burned:", fitness.calories_burned)
    print("Sleep Hours:", fitness.sleep_hours)
    print("Fitness Status:", fitness.status)
    print("-" * 45)


def view_fitness(records):
    print("\n--- ALL FITNESS RECORDS ---")

    if not records:
        print("No records available.")
        return

    for fitness in records:
        display_fitness(fitness)


def search_fitness(records):
    date = input("Enter Date to Search: ").strip()

    for fitness in records:
        if fitness.date == date:
            print("Fitness Record Found!")
            display_fitness(fitness)
            return

    print("Fitness record not found.")


def update_fitness(records):
    date = input("Enter Date to Update: ").strip()

    for fitness in records:
        if fitness.date == date:

            print("Enter Updated Details:")

            new_date = get_date()

            for record in records:
                if record != fitness and record.date == new_date:
                    print("Another record already exists for this date!")
                    return

            fitness.daily_activity = input("Enter Daily Activity: ").strip()
            fitness.workout_name = input("Enter Workout Name: ").strip()

            fitness.workout_duration = get_number(
                "Enter Workout Duration: "
            )

            fitness.steps = get_number("Enter Total Steps: ", int)
            fitness.calories_burned = get_number("Enter Calories Burned: ")
            fitness.sleep_hours = get_number("Enter Sleep Hours: ")

            fitness.date = new_date
            fitness.status = get_status(fitness.steps)

            save_json(records)

            print("Fitness record updated successfully!")
            return

    print("Fitness record not found.")


def delete_fitness(records):
    date = input("Enter Date to Delete: ").strip()

    for fitness in records:
        if fitness.date == date:
            records.remove(fitness)
            save_json(records)

            print("Fitness record deleted successfully!")
            return

    print("Fitness record not found.")


# ==========================================
# 7. DATA PROCESSING FUNCTIONS
# ==========================================

def weekly_summary(records):
    if not records:
        print("No fitness records available.")
        return

    total_days = len(records)

    total_steps = sum(fitness.steps for fitness in records)
    total_calories = sum(fitness.calories_burned for fitness in records)
    total_workout = sum(fitness.workout_duration for fitness in records)
    total_sleep = sum(fitness.sleep_hours for fitness in records)

    average_steps = calculate_average(total_steps, total_days)
    average_calories = calculate_average(total_calories, total_days)
    average_sleep = calculate_average(total_sleep, total_days)

    highest_fitness = max(records, key=lambda fitness: fitness.steps)

    print("\n--- FITNESS SUMMARY ---")

    print("Total Tracking Days:", total_days)
    print("Total Steps:", total_steps)
    print("Total Calories Burned:", total_calories)
    print("Total Workout Duration:", total_workout)
    print("Total Sleep Hours:", total_sleep)

    print("\n--- DAILY AVERAGES ---")

    print("Average Steps:", round(average_steps, 2))
    print("Average Calories:", round(average_calories, 2))
    print("Average Sleep:", round(average_sleep, 2))

    print("\n--- BEST PERFORMANCE ---")

    print("Date:", highest_fitness.date)
    print("Highest Steps:", highest_fitness.steps)


def good_fitness_days(records):
    result = [
        fitness.date
        for fitness in records
        if fitness.status == "Good Fitness"
    ]

    print("\n--- GOOD FITNESS DAYS ---")

    if result:
        for date in result:
            print(date)
    else:
        print("No good fitness days found.")


def display_fitness_status(records):
    if not records:
        print("No fitness records available.")
        return

    print("\n--- FITNESS STATUS DETAILS ---")

    for fitness in records:
        print(
            fitness.date,
            "| Steps:", fitness.steps,
            "| Status:", fitness.status
        )


# ==========================================
# 8. CSV FILE HANDLING
# ==========================================

def export_csv(records):
    if not records:
        print("No records available to export.")
        return

    try:
        with open(CSV_FILE, "w", newline="") as file:

            fieldnames = [
                "Date",
                "Daily_Activity",
                "Workout_Name",
                "Workout_Duration",
                "Steps",
                "Calories_Burned",
                "Sleep_Hours",
                "Status"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for fitness in records:

                record = {
                    "Date": fitness.date,
                    "Daily_Activity": fitness.daily_activity,
                    "Workout_Name": fitness.workout_name,
                    "Workout_Duration": fitness.workout_duration,
                    "Steps": fitness.steps,
                    "Calories_Burned": fitness.calories_burned,
                    "Sleep_Hours": fitness.sleep_hours,
                    "Status": fitness.status
                }

                writer.writerow(record)

        print("CSV file created successfully!")

    except OSError as error:
        print("Error exporting CSV:", error)


def view_csv_dataset():
    try:
        df = pd.read_csv(CSV_FILE)

        print("\n--- CSV DATASET ---")
        print(df)

        print("\nTotal Records:", len(df))
        print("Total Columns:", len(df.columns))
        print("Column Names:", df.columns.tolist())

    except FileNotFoundError:
        print("CSV file not found. Export the dataset first.")

    except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        print("Error reading CSV:", error)


def view_json_dataset():
    try:
        df = pd.read_json(JSON_FILE)

        print("\n--- JSON DATASET ---")
        print(df)

        print("\nTotal Records:", len(df))
        print("Total Columns:", len(df.columns))
        print("Column Names:", df.columns.tolist())

    except FileNotFoundError:
        print("JSON file not found.")

    except (ValueError, TypeError) as error:
        print("Error reading JSON:", error)


# ==========================================
# 9. DATA VISUALIZATION FUNCTIONS
# ==========================================

# LINE CHART
def steps_line_chart(records):

    if not records:
        print("No fitness records available.")
        return

    df = pd.DataFrame([asdict(fitness) for fitness in records])

    df = df[["date", "steps"]]
    df = df.dropna()

    if df.empty:
        print("No complete data available.")
        return

    df["date"] = pd.to_datetime(
        df["date"],
        format="%d-%m-%Y"
    )

    df = df.sort_values("date")

    plt.figure(figsize=(9, 5))

    plt.plot(
        df["date"],
        df["steps"],
        marker="o",
        label="Daily Steps"
    )

    plt.title("Daily Steps Progress")
    plt.xlabel("Date")
    plt.ylabel("Number of Steps")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


# BAR CHART
def steps_bar_chart(records):

    if not records:
        print("No fitness records available.")
        return

    df = pd.DataFrame([asdict(fitness) for fitness in records])

    df = df[["date", "steps"]]
    df = df.dropna()

    if df.empty:
        print("No complete data available.")
        return

    df = df.sort_values("date")

    plt.figure(figsize=(9, 5))

    plt.bar(
        df["date"],
        df["steps"],
        edgecolor="black"
    )

    plt.title("Daily Steps Comparison")
    plt.xlabel("Date")
    plt.ylabel("Number of Steps")
    plt.xticks(rotation=45)
    plt.grid(axis="y")
    plt.tight_layout()
    plt.show()


# PIE CHART
def workout_pie_chart(records):

    if not records:
        print("No fitness records available.")
        return

    df = pd.DataFrame([asdict(fitness) for fitness in records])

    df = df[["date", "workout_duration"]]
    df = df.dropna()

    df = df[df["workout_duration"] > 0]

    if df.empty:
        print("No workout data available.")
        return

    plt.figure(figsize=(7, 7))

    plt.pie(
        df["workout_duration"],
        labels=df["date"],
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Workout Duration Distribution")
    plt.tight_layout()
    plt.show()


# HISTOGRAM
def steps_histogram(records):

    if not records:
        print("No fitness records available.")
        return

    df = pd.DataFrame([asdict(fitness) for fitness in records])

    df = df[["steps"]]
    df = df.dropna()

    if df.empty:
        print("No steps data available.")
        return

    plt.figure(figsize=(8, 5))

    plt.hist(
        df["steps"],
        bins=5,
        edgecolor="black"
    )

    plt.title("Distribution of Daily Steps")
    plt.xlabel("Number of Steps")
    plt.ylabel("Number of Days")
    plt.grid(axis="y")
    plt.tight_layout()
    plt.show()


# ==========================================
# 10. SUBMENUS
# ==========================================

def fitness_management_menu(records):

    while True:
        print("\n--- FITNESS MANAGEMENT ---")
        print("1. Add Fitness Details")
        print("2. View All Records")
        print("3. Search Record")
        print("4. Update Record")
        print("5. Delete Record")
        print("6. Back")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_fitness(records)
        elif choice == "2":
            view_fitness(records)
        elif choice == "3":
            search_fitness(records)
        elif choice == "4":
            update_fitness(records)
        elif choice == "5":
            delete_fitness(records)
        elif choice == "6":
            break
        else:
            print("Invalid choice!")


def data_management_menu(records):

    while True:
        print("\n--- DATA MANAGEMENT ---")
        print("1. Export CSV")
        print("2. View CSV Dataset")
        print("3. View JSON Dataset")
        print("4. Back")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            export_csv(records)
        elif choice == "2":
            view_csv_dataset()
        elif choice == "3":
            view_json_dataset()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")


def data_processing_menu(records):

    while True:
        print("\n--- DATA PROCESSING ---")
        print("1. Display Fitness Status")
        print("2. Weekly Fitness Summary")
        print("3. Back")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            display_fitness_status(records)
        elif choice == "2":
            weekly_summary(records)
        elif choice == "3":
            break
        else:
            print("Invalid choice!")


def data_visualization_menu(records):

    while True:
        print("\n--- DATA VISUALIZATION ---")
        print("1. Line Chart")
        print("2. Bar Chart")
        print("3. Pie Chart")
        print("4. Histogram")
        print("5. Back")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            steps_line_chart(records)
        elif choice == "2":
            steps_bar_chart(records)
        elif choice == "3":
            workout_pie_chart(records)
        elif choice == "4":
            steps_histogram(records)
        elif choice == "5":
            break
        else:
            print("Invalid choice!")


def fitness_reports_menu(records):

    while True:
        print("\n--- FITNESS SUMMARY AND REPORTS ---")
        print("1. Weekly Fitness Summary")
        print("2. Good Fitness Days")
        print("3. Complete Fitness Report")
        print("4. Back")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            weekly_summary(records)
        elif choice == "2":
            good_fitness_days(records)
        elif choice == "3":
            weekly_summary(records)
            good_fitness_days(records)
        elif choice == "4":
            break
        else:
            print("Invalid choice!")


# ==========================================
# 11. MAIN FUNCTION
# ==========================================

def main():

    records = load_json()

    while True:

        print("\n" + "=" * 55)
        print("              FIT-TRACK DASHBOARD")
        print("           Personal Fitness Tracker")
        print("=" * 55)

        print("1. Fitness Management")
        print("2. Data Management")
        print("3. Data Processing")
        print("4. Data Visualization")
        print("5. Fitness Summary and Reports")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            fitness_management_menu(records)

        elif choice == "2":
            data_management_menu(records)

        elif choice == "3":
            data_processing_menu(records)

        elif choice == "4":
            data_visualization_menu(records)

        elif choice == "5":
            fitness_reports_menu(records)

        elif choice == "6":
            print("Thank you for using Fit-Track!")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


# ==========================================
# 12. PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":
    main()
