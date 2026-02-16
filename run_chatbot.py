import os
import threading
import subprocess
import time

# ====================================
# Step 1: Ensure database folder exists
# ====================================
db_folder = os.path.join("backend", "database")
if not os.path.exists(db_folder):
    os.makedirs(db_folder)
    print(f"Created folder: {db_folder}")

# ====================================
# Step 2: Function to run backend
# ====================================
def run_backend():
    print("Starting backend (app.py)...")
    subprocess.run(["python", "app.py"], cwd="backend")

# ====================================
# Step 3: Start backend in a thread
# ====================================
backend_thread = threading.Thread(target=run_backend, daemon=True)
backend_thread.start()

# Give backend a few seconds to initialize
time.sleep(5)

# ====================================
# Step 4: Launch Streamlit frontend on localhost
# ====================================
print("Starting frontend (Streamlit UI)...")
subprocess.run([
    "python", "-m", "streamlit", "run", "chat_ui.py",
    "--server.address", "127.0.0.1",
    "--server.port", "8501",
    "--browser.serverAddress", "127.0.0.1"
], cwd="frontend")

