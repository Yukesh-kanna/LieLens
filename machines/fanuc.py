import random

def get_data():
    return {
        "rpm": random.randint(1000, 8000),
        "load": random.uniform(30, 100),
        "alarm_count": random.randint(0, 5),
        "cycle_time": random.uniform(20, 60),
        "hours": random.uniform(100, 8000),
        "machine_status": "RUNNING"
    }