import joblib
import pandas as pd

model = joblib.load("model/model.pkl")

def predict_failure(data):
    df = pd.DataFrame([{
        "rpm": data["rpm"],
        "load": data["load"],
        "alarm_count": data["alarm_count"],
        "cycle_time": data["cycle_time"],
        "hours": data["hours"]
    }])

    prob = model.predict_proba(df)[0][1]
    return prob