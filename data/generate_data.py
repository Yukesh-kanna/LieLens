import pandas as pd
import numpy as np

np.random.seed(42)
rows = 3000

data = pd.DataFrame({
    "rpm": np.random.randint(800, 8000, rows),
    "load": np.random.uniform(20, 100, rows),
    "alarm_count": np.random.randint(0, 5, rows),
    "cycle_time": np.random.uniform(20, 80, rows),
    "hours": np.random.uniform(100, 10000, rows)
})

data["failure"] = np.where(
    (data["load"] > 90) |
    (data["alarm_count"] > 3) |
    (data["cycle_time"] > 70) |
    (data["hours"] > 8500),
    1, 0
)

data.to_csv("machine_data.csv", index=False)
print("Industrial CNC Dataset Generated")