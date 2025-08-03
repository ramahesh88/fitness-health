# This query reads data from our fitness database for some scenarios
# Contributor : Rahul Maheshwari

import sqlite3
import pandas as pd

# Connect to DB
conn = sqlite3.connect('fitness_health.db')

print("\nHealth Data Analysis & Observations:\n")

# -------------------------------
# Sleep vs Stress Levels
# -------------------------------
query1 = """
SELECT W.stress_level, ROUND(AVG(S.duration_hours),2) AS avg_sleep
FROM wellness_logs W
JOIN sleep_logs S ON W.user_id = S.user_id AND W.log_date = S.date
GROUP BY W.stress_level
ORDER BY W.stress_level;
"""
df1 = pd.read_sql(query1, conn)
print("Average Sleep Duration by Stress Level:")
print(df1, "\n")

# -------------------------------
# Workout Type Impact on Sleep
# -------------------------------
query2 = """
SELECT W.workout_type, ROUND(AVG(S.duration_hours), 2) AS avg_sleep
FROM workout_logs W
JOIN sleep_logs S ON W.user_id = S.user_id AND W.log_date = S.date
WHERE W.workout_type != 'None'
GROUP BY W.workout_type
ORDER BY avg_sleep DESC;
"""
df2 = pd.read_sql(query2, conn)
print("Sleep Duration by Workout Type:")
print(df2, "\n")


# -----------------------------------------------
# Weekly Sleep + Steps for a Sample User
# -----------------------------------------------
query3 = """
SELECT W.log_date, S.duration_hours AS sleep_hours, W.steps_taken
FROM sleep_logs S
JOIN workout_logs W ON S.user_id = W.user_id AND S.date = W.log_date
WHERE S.user_id = 10
ORDER BY W.log_date ASC;
"""
df3 = pd.read_sql(query3, conn)
print("Sleep and Steps Over Time for User")
print(df3, "\n")

# Cleanup
conn.close()
