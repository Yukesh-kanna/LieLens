import random

def get_data():
    return {
        "rpm": random.randint(900, 7000),
        "load": random.uniform(40, 98),
        "alarm_count": random.randint(0, 2),
        "cycle_time": random.uniform(30, 80),
        "hours": random.uniform(50, 6000),
        "machine_status": "RUNNING"
    }