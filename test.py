import joblib
import numpy as np
import time
import threading
import random

# ------------------------
# Load model & scaler
# ------------------------
model = joblib.load("ed_dss_model.pkl")
scaler = joblib.load("scaler.pkl")

priority_map = {
    2: "Critical",
    1: "Urgent",
    0: "Non-Urgent"
}

priority_rank = {
    "Critical": 3,
    "Urgent": 2,
    "Non-Urgent": 1
}

queue = []
queue_lock = threading.Lock()
doctor_busy = False

TREATMENT_TIME = 10  # simulate 3 minutes


# ------------------------
# Predict priority
# ------------------------
def predict_priority(vitals):
    data = np.array([vitals])
    data_scaled = scaler.transform(data)
    pred = model.predict(data_scaled)[0]
    return priority_map[pred]


# ------------------------
# Add patient
# ------------------------
def add_patient(name, vitals):
    category = predict_priority(vitals)

    with queue_lock:
        queue.append({
            "name": name,
            "vitals": vitals,
            "category": category
        })

        sort_queue()

    print(f"\nArrival: {name} → {category}")
    show_queue()


# ------------------------
# Sort queue
# ------------------------
def sort_queue():
    queue.sort(
        key=lambda x: priority_rank[x["category"]],
        reverse=True
    )


# ------------------------
# Queue display
# ------------------------
def show_queue():
    print("\nWaiting Queue:")
    for i, p in enumerate(queue, 1):
        print(i, p["name"], "-", p["category"])


# ------------------------
# Monitor queue continuously
# ------------------------
def monitor_queue():
    while True:
        time.sleep(5)

        with queue_lock:
            for p in queue:
                # recheck priority
                new_cat = predict_priority(p["vitals"])
                p["category"] = new_cat

            sort_queue()

        print("\nQueue re-evaluated.")
        show_queue()


# ------------------------
# Doctor processing
# ------------------------
def doctor():
    global doctor_busy

    while True:
        with queue_lock:
            if not queue:
                time.sleep(1)
                continue

            patient = queue.pop(0)

        doctor_busy = True
        print(f"\nDoctor treating: {patient['name']} "
              f"({patient['category']})")

        time.sleep(TREATMENT_TIME)

        print(f"Treatment done: {patient['name']}")
        doctor_busy = False



def generate_patients():
    i = 1
    while True:
        time.sleep(random.randint(5, 10))

        vitals = [
            random.randint(0, 1),   
            random.randint(20, 80),
            random.randint(80, 140), 
            random.randint(50, 90),  
            random.randint(70, 140), 
            random.randint(16, 35),  
            random.randint(36, 39),  
            random.randint(85, 100)  
        ]

        add_patient(f"Patient_{i}", vitals)
        i += 1


# ------------------------
# Start threads
# ------------------------
threading.Thread(target=doctor, daemon=True).start()
threading.Thread(target=monitor_queue, daemon=True).start()
threading.Thread(target=generate_patients, daemon=True).start()

# keep main alive
while True:
    time.sleep(1)
