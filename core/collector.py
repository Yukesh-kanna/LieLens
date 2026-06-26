import sqlite3
import time

# Select machine type here
from machines import fanuc   # change to siemens / haas if needed

from core.predictor import predict_failure
from core.recommendation import root_cause, maintenance_steps
from alerts.notifier import send_alert

# ============================
# DATABASE CONNECTION
# ============================

conn = sqlite3.connect("database/machine.db", check_same_thread=False)
cursor = conn.cursor()

# Create machine data table
cursor.execute("""
CREATE TABLE IF NOT EXISTS machine_data (
    rpm REAL,
    load REAL,
    alarm_count INTEGER,
    cycle_time REAL,
    hours REAL,
    probability REAL,
    cause TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

# Create alert history table
cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts (
    message TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

print("Collector Started...")

# ============================
# MAIN LOOP
# ============================

while True:

    # 1️⃣ Get machine data
    data = fanuc.get_data()   # Replace with other machine module if needed

    # 2️⃣ Predict failure probability
    prob = predict_failure(data)

    # 3️⃣ Detect root cause
    cause = root_cause(data)

    # 4️⃣ Store data in database
    cursor.execute(
        """
        INSERT INTO machine_data 
        (rpm, load, alarm_count, cycle_time, hours, probability, cause)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            data["rpm"],
            data["load"],
            data["alarm_count"],
            data["cycle_time"],
            data["hours"],
            prob,
            cause
        )
    )

    conn.commit()

    # 5️⃣ If high risk → Send alert
    if prob > 0.7:

        steps = maintenance_steps(cause)

        step_text = "\n".join([f"{i+1}. {s}" for i, s in enumerate(steps)])

        message = f"""
🚨 MACHINE FAILURE ALERT

Machine Type: FANUC
Failure Probability: {prob*100:.1f}%

Root Cause: {cause}

Current Data:
RPM: {data['rpm']}
Load: {data['load']:.1f}%
Alarm Count: {data['alarm_count']}
Cycle Time: {data['cycle_time']:.1f}s
Operating Hours: {data['hours']:.0f}

Recommended Maintenance Steps:
{step_text}
"""

        # Store alert history
        cursor.execute(
            "INSERT INTO alerts (message) VALUES (?)",
            (message,)
        )
        conn.commit()

        # Send notification
        send_alert(message)

        print("Alert Sent")

    else:
        print("Machine Normal")

    # Wait 5 seconds
    time.sleep(5)