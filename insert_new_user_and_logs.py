# This script inserts new user information or checks for existing users and then insert their fitness and other health metric log details. If log entries already exist for an user on a date, then it would be skipped. This code can be executed through notebook using the command %run insert_new_user_and_logs.py
# Contributor : Rahul Maheshwari

import sqlite3

# Connect to SQLite database
conn = sqlite3.connect('fitness_health.db')
cursor = conn.cursor()

# Step 1: Identify user type
print("Is this a new user or an existing user?")
user_type = input("Type 'new' or 'existing': ").strip().lower()

# Step 2: Handle user identification
if user_type == "new":
    print("Add New User Information")
    name = input("Full Name: ")
    age = int(input("Age (between 10 and 100): "))
    gender = input("Gender (Male/Female/Other): ")
    height = float(input("Height (in cm): "))
    weight = float(input("Weight (in kg): "))
    occupation = input("Enter Occupation: ")

    cursor.execute("""
        INSERT INTO users (name, age, gender, height, weight, occupation)
        VALUES (?, ?, ?, ?, ?, ?);
    """, (name, age, gender, height, weight, occupation))

    user_id = cursor.lastrowid
    print(f"New user created with user_id: {user_id}")

elif user_type == "existing":
    try:
        user_id = int(input("Enter your User ID: "))
        cursor.execute("SELECT name FROM users WHERE user_id = ?", (user_id,))
        result = cursor.fetchone()

        if result:
            print(f"Welcome back, {result[0]} (user_id: {user_id})")
        else:
            print("User ID not found. Please try again.")
            conn.close()
            exit()
    except ValueError:
        print("Invalid input. User ID must be a number.")
        conn.close()
        exit()

else:
    print("Invalid input. Please type 'new' or 'existing'.")
    conn.close()
    exit()


def log_exists(table_name, date_field, user_id, log_date):
    query = f"SELECT 1 FROM {table_name} WHERE user_id = ? AND {date_field} = ?"
    cursor.execute(query, (user_id, log_date))
    return cursor.fetchone() is not None


# Step 3: Gather and insert log data
print("Log Entry for Date")
log_date = input("Enter date (DD-MM-YYYY): ")
record_inserted = False

# Workout Log
if not log_exists("workout_logs", "log_date", user_id, log_date):
    print("Add Workout Log")
    workout_type = input("Workout Type (Yoga/Cardio/Strength/None): ")
    workout_duration = float(input("Workout Duration (in minutes): "))
    calories_burned = float(input("Calories Burned: "))
    steps_taken = int(input("Steps Taken: "))

    cursor.execute("""
        INSERT INTO workout_logs (user_id, log_date, workout_type, workout_duration, calories_burned, steps_taken)
        VALUES (?, ?, ?, ?, ?, ?);
    """, (user_id, log_date, workout_type, workout_duration, calories_burned, steps_taken))
    record_inserted = True
else:
    print("Workout log already exists. Skipping entry.")

# Sleep Log
if not log_exists("sleep_logs", "date", user_id, log_date):
    print("Add Sleep Log")
    sleep_duration = float(input("Sleep Duration (in hours): "))
    sleep_quality = input("Sleep Quality (Poor/Average/Good): ")

    cursor.execute("""
        INSERT INTO sleep_logs (user_id, date, duration_hours, quality)
        VALUES (?, ?, ?, ?);
    """, (user_id, log_date, sleep_duration, sleep_quality))
    record_inserted = True
else:
    print("Sleep log already exists. Skipping entry.")

# Hydration Log
if not log_exists("hydration_logs", "log_date", user_id, log_date):
    print("Add Hydration Log")
    water_intake = float(input("Water Intake (in liters): "))

    cursor.execute("""
        INSERT INTO hydration_logs (user_id, log_date, water_liters)
        VALUES (?, ?, ?);
    """, (user_id, log_date, water_intake))
    record_inserted = True
else:
    print("Hydration log already exists. Skipping entry.")

# Heart Rate Log
if not log_exists("heart_rate_logs", "date", user_id, log_date):
    print("Add Heart Rate Log")
    heart_rate = int(input("Heart Rate (in bpm): "))

    cursor.execute("""
        INSERT INTO heart_rate_logs (user_id, date, bpm_value)
        VALUES (?, ?, ?);
    """, (user_id, log_date, heart_rate))
    record_inserted = True
else:
    print("Heart rate log already exists. Skipping entry.")

# Wellness Log
if not log_exists("wellness_logs", "log_date", user_id, log_date):
    print("Add Wellness Log")
    stress_level = int(input("Stress Level (1–10): "))
    mood = input("Mood (Happy/Neutral/Sad/Stressed): ")

    cursor.execute("""
        INSERT INTO wellness_logs (user_id, log_date, stress_level, mood)
        VALUES (?, ?, ?, ?);
    """, (user_id, log_date, stress_level, mood))
    record_inserted = True
else:
    print("Wellness log already exists. Skipping entry.")

# Lifestyle Factors
# Check if lifestyle_factors entry already exists
cursor.execute("SELECT 1 FROM lifestyle_factors WHERE user_id = ?", (user_id,))
exists = cursor.fetchone()

if not exists:
    print("Add Lifestyle Factors")
    diet_quality = input("Diet Quality (Poor/Average/Good): ")
    alcohol_use = input("Alcohol Consumption (None/Low/Moderate/High): ")
    exercise_freq = input("Exercise Frequency (Low/Moderate/High): ")
    smoker = input("Smoke (Yes/No): ")
    diabetic = input("Diabetic (Yes/No): ")
    heart_disease = input("Heart Disease (Yes/No): ")

    cursor.execute("""
        INSERT INTO lifestyle_factors (user_id, diet_quality, alcohol_use, exercise_frequency, smoking_status, diabetic, heart_disease)
        VALUES (?, ?, ?, ?, ?, ?, ?);
    """, (user_id, diet_quality, alcohol_use, exercise_freq, smoker, diabetic, heart_disease))
    record_inserted = True
else:
    print("Lifestyle factors already exist for this user. Skipping entry.")

# Finalize changes
conn.commit()
conn.close()
if record_inserted:
    print(f"Records inserted successfully for user_id: {user_id}")
else:
    print(f"No new records inserted for user_id: {user_id}. All log entries already exist.")