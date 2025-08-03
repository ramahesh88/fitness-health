# This code demonstrates the capability of our fitness application to support update operations
# Contributor : Rahul Maheshwari

import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect('fitness_health.db')
cursor = conn.cursor()

print("\n Executing UPDATE operations...\n")

# ---------------------------------------
# User Corrects Heart Rate Entry
# ---------------------------------------


# Before update

query1 = """
SELECT bpm_value FROM heart_rate_logs
WHERE user_id = 102 and date = '07-07-2025'
"""
df1 = pd.read_sql(query1, conn)
print("Before update operation, value of heart rate:")
print(df1, "\n")

# Update entry of heart rate based on some wearable device

cursor.execute("""
    UPDATE heart_rate_logs
    SET bpm_value = ?
    WHERE user_id = ? AND date = ?;
""", (72, 102, '07-07-2025'))
print("Heart rate updated for user 102 on 07-07-2025. \n")

# After update

query2 = """
SELECT bpm_value FROM heart_rate_logs
WHERE user_id = 102 and date = '07-07-2025'
"""
df2 = pd.read_sql(query2, conn)
print("After update operation, value of heart rate:")
print(df2, "\n")

# ---------------------------------------
# Update Mood + Stress Level for a Log
# ---------------------------------------

# Before update

query3 = """
SELECT mood, stress_level FROM wellness_logs
WHERE user_id = 102 and log_date = '07-07-2025'
"""
df3 = pd.read_sql(query3, conn)
print("Before update operation, value of mood and stress level:")
print(df3, "\n")

# Update Operation

cursor.execute("""
    UPDATE wellness_logs
    SET mood = ?, stress_level = ?
    WHERE user_id = ? AND log_date = ?;
""", ('Neutral', 5, 102, '07-07-2025'))
print("Wellness log updated for user 102 on 07-07-2025. \n")

# After Update

query3 = """
SELECT mood, stress_level FROM wellness_logs
WHERE user_id = 102 and log_date = '07-07-2025'
"""
df3 = pd.read_sql(query3, conn)
print("After update operation, value of mood and stress level:")
print(df3, "\n")

# ---------------------------------------
# Update Sleep Duration & Calories Post Review
# ---------------------------------------

# Before Update

query4 = """
SELECT s.duration_hours AS "Sleep duration hours", calories_burned AS "Calories burned"
FROM sleep_logs s, workout_logs w
WHERE s.user_id = w.user_id
and s.date = w.log_date
and s.user_id = 102 and s.date = '07-07-2025'
"""
df4 = pd.read_sql(query4, conn)
print("Before update operation, value of sleep duration and calories burned:")
print(df4, "\n")

# User tracked extra sleep hours and used some device to correct calorie burn || Update operation

cursor.execute("""
    UPDATE sleep_logs
    SET duration_hours = ?
    WHERE user_id = ? AND date = ?;
""", (6, 102, '07-07-2025'))

cursor.execute("""
    UPDATE workout_logs
    SET calories_burned = ?
    WHERE user_id = ? AND log_date = ?;
""", (400, 102, '07-07-2025'))

print("Sleep and workout logs updated for user 102 on 07-07-2025. \n")

# After Update

query4 = """
SELECT s.duration_hours AS "Sleep duration hours", calories_burned AS "Calories burned"
FROM sleep_logs s, workout_logs w
WHERE s.user_id = w.user_id
and s.date = w.log_date
and s.user_id = 102 and s.date = '07-07-2025'
"""
df4 = pd.read_sql(query4, conn)
print("After update operation, value of sleep duration and calories burned:")
print(df4, "\n")


# Finalize changes
conn.commit()
conn.close()
print("All updates executed successfully.")
