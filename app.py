import streamlit as st
import joblib
import numpy as np
import pandas as pd
import random
import time
import google.generativeai as genai

# ============================
# Gemini API Setup
# ============================
genai.configure(api_key="YOUR_GEMINI_API_KEY")

# Correct model path
model_gemini = genai.GenerativeModel("models/gemini-1.5-flash")

# ============================
# Load ML Model & Scaler
# ============================
model = joblib.load("ed_dss_model.pkl")
scaler = joblib.load("scaler.pkl")

priority_map = {2: "Critical", 1: "Urgent", 0: "Non-Urgent"}

columns = [
    "Sex", "Age",
    "SBP", "DBP",
    "HR", "RR",
    "BT", "Saturation"
]

# ============================
# Session State Initialization
# ============================
if "queue" not in st.session_state:
    st.session_state.queue = []

if "current_patient" not in st.session_state:
    st.session_state.current_patient = None

if "patient_counter" not in st.session_state:
    st.session_state.patient_counter = 1

if "last_update" not in st.session_state:
    st.session_state.last_update = time.time()

# ============================
# Predict Priority + Score
# ============================
def predict_priority_and_score(vitals):

    data = pd.DataFrame([vitals], columns=columns)
    scaled = scaler.transform(data)

    probs = model.predict_proba(scaled)[0]

    pred_class = np.argmax(probs)
    score = np.max(probs) * 100

    return priority_map[pred_class], score

# ============================
# Add Patient
# ============================
def add_patient():

    vitals = [
        random.randint(0, 1),
        random.randint(20, 80),
        random.randint(90, 140),
        random.randint(60, 90),
        random.randint(70, 120),
        random.randint(16, 25),
        random.randint(36, 38),
        random.randint(90, 100)
    ]

    cat, score = predict_priority_and_score(vitals)

    patient = {
        "name": f"Patient {st.session_state.patient_counter}",
        "vitals": vitals,
        "category": cat,
        "score": score
    }

    st.session_state.patient_counter += 1
    st.session_state.queue.append(patient)

    sort_queue()

# ============================
# Sort Queue
# ============================
def sort_queue():
    st.session_state.queue.sort(
        key=lambda x: x["score"],
        reverse=True
    )

# ============================
# Vital Changes Simulation
# ============================
def update_vitals():
    for p in st.session_state.queue:
        v = p["vitals"]

        v[2] -= random.randint(0, 2)
        v[4] += random.randint(0, 3)
        v[7] -= random.randint(0, 1)

        v[2] = max(70, v[2])
        v[7] = max(80, v[7])

        cat, score = predict_priority_and_score(v)

        p["category"] = cat
        p["score"] = score

    sort_queue()

# ============================
# Treat Patient
# ============================
def treat_next():
    if st.session_state.queue:
        st.session_state.current_patient = \
            st.session_state.queue.pop(0)

# ============================
# Gemini Explanation
# ============================
def generate_ai_explanation(patient):

    v = patient["vitals"]

    prompt = f"""
You are an emergency department doctor.

Explain briefly why this patient needs urgent care.

Age: {v[1]}
Blood Pressure: {v[2]}/{v[3]}
Heart Rate: {v[4]}
Respiratory Rate: {v[5]}
Temperature: {v[6]} C
Oxygen Saturation: {v[7]}%

Provide concise clinical reasoning.
"""

    try:
        response = model_gemini.generate_content(prompt)
        return response.text.strip()

    except Exception as e:
        return f"AI explanation unavailable: {e}"

# ============================
# Auto Queue Update
# ============================
if time.time() - st.session_state.last_update > 5:
    update_vitals()
    st.session_state.last_update = time.time()
    st.rerun()

# ============================
# UI Layout
# ============================
st.set_page_config(layout="wide")
st.title("🚑 Emergency Department Live Priority Dashboard")

col1, col2 = st.columns(2)

# Doctor Panel
with col1:
    st.subheader("Doctor Status")

    if st.session_state.current_patient:
        patient = st.session_state.current_patient

        st.error(
            f"Treating: {patient['name']} "
            f"({patient['category']})"
        )

        st.markdown("### 🧠 AI Clinical Explanation")
        explanation = generate_ai_explanation(patient)
        st.write(explanation)

    else:
        st.success("Doctor Available")

# Controls
with col2:
    st.subheader("Controls")

    if st.button("➕ New Patient Arrival"):
        add_patient()

    if st.button("🩺 Treat Next Patient"):
        treat_next()

    if st.button("🔄 Clear Queue"):
        st.session_state.queue = []
        st.session_state.current_patient = None

# ============================
# Queue Display
# ============================
st.subheader("Waiting Queue")

if not st.session_state.queue:
    st.info("No patients waiting.")

for i, p in enumerate(st.session_state.queue, 1):

    v = p["vitals"]

    vitals_text = (
        f"BP: {v[2]}/{v[3]} | "
        f"HR: {v[4]} | "
        f"RR: {v[5]} | "
        f"Temp: {v[6]}°C | "
        f"SpO2: {v[7]}%"
    )

    text = (
        f"{i}. {p['name']} | "
        f"{p['category']} | "
        f"Score: {p['score']:.1f} | "
        f"{vitals_text}"
    )

    if p["category"] == "Critical":
        st.error(text)
    elif p["category"] == "Urgent":
        st.warning(text)
    else:
        st.info(text)
