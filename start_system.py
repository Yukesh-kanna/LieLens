import subprocess
import webbrowser
import time
import os

print("Starting system...")

if not os.path.exists("model/model.pkl"):
    subprocess.run(["python", "model/train_model.py"])

subprocess.Popen(["python", "-m", "core.collector"])

time.sleep(3)
webbrowser.open("http://localhost:8501")

subprocess.run(["streamlit", "run", "dashboard/app.py"])