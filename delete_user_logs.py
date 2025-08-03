# This code demonstrates the capability of our fitness application to support delete operations
# Contributor : Rahul Maheshwari

import sqlite3

# Connect to DB
conn = sqlite3.connect('fitness_health.db')
cursor = conn.cursor()

print("\n Running DELETE operations...\n")

# ----------------------------------------
# Delete all logs for a specific user
# ----------------------------------------
log_tables = {
    'workout_logs': 'log_date',
    'sleep_logs': 'date',
    'hydration_logs': 'log_date',
    'heart_rate_logs': 'date',
    'wellness_logs': 'log_date',
}

target_user = 99
target_date = '31-12-2023'

# Show counts before deletion
print(f" Record counts for user_id {target_user} on {target_date}:\n")

for table, date_col in log_tables.items():
    cursor.execute(f"""
        SELECT COUNT(*) FROM {table}
        WHERE user_id = ? AND {date_col} = ?;
    """, (target_user, target_date))
    count = cursor.fetchone()[0]
    print(f"{table}: {count} record(s)")

for table, date_col in log_tables.items():
    cursor.execute(f"""
        DELETE FROM {table}
        WHERE user_id = ? AND {date_col} = ?;
    """, (target_user, target_date))
    print(f" \n Deleted records from {table} of user_id {target_user} for the date {target_date}")

# Show counts after deletion
print(f" Record counts for user_id {target_user} on {target_date}:\n")

for table, date_col in log_tables.items():
    cursor.execute(f"""
        SELECT COUNT(*) FROM {table}
        WHERE user_id = ? AND {date_col} = ?;
    """, (target_user, target_date))
    count = cursor.fetchone()[0]
    print(f"{table}: {count} record(s)")

# Finalize
conn.commit()
conn.close()
print("\n Delete operations completed.")
