import random

def get_data():
    return {
        "rpm": random.randint(1200, 7500),
        "load": random.uniform(25, 95),
        "alarm_count": random.randint(0, 3),
        "cycle_time": random.uniform(25, 70),
        "hours": random.uniform(200, 9000),
        "machine_status": "RUNNING"
    }