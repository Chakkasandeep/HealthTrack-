
import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="HealthTrack",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 HealthTrack")
st.caption("Patient Symptom Monitoring Dashboard")

# Patient information
st.subheader("Patient Information")

patient_id = st.text_input(
    "Enter Patient ID",
    placeholder="Example: P101"
)

st.divider()

# Symptom submission
st.subheader("Add New Symptom")

with st.form("symptom_form"):

    symptom = st.text_input(
        "Symptom Description",
        placeholder="Example: Headache"
    )

    severity = st.slider(
        "Severity",
        min_value=1,
        max_value=10,
        value=5
    )

    submitted = st.form_submit_button(
        "Submit Symptom"
    )

    if submitted:

        if not patient_id.strip() or not symptom.strip():
            st.error("Please enter Patient ID and symptom.")

        else:

            payload = {
                "patient_id": patient_id.strip(),
                "symptom_description": symptom.strip(),
                "severity": severity
            }

            try:

                response = requests.post(
                    f"{API_URL}/symptoms",
                    json=payload,
                    timeout=10
                )

                if response.status_code == 200:
                    st.success("Symptom recorded successfully!")

                else:
                    st.error(
                        f"Submission failed: {response.text}"
                    )

            except requests.RequestException as e:
                st.error(f"Backend connection error: {e}")


st.divider()

# Patient symptom history
if patient_id.strip():

    st.subheader("Symptom History")

    try:

        response = requests.get(
            f"{API_URL}/patients/{patient_id.strip()}/symptoms",
            timeout=10
        )

        response.raise_for_status()

        records = response.json()

        if records:

            df = pd.DataFrame(records)

            df["timestamp"] = pd.to_datetime(
                df["timestamp"],
                utc=True
            )

            # Dashboard metrics
            total_entries = len(df)

            unique_symptoms = df[
                "symptom_description"
            ].nunique()

            col1, col2 = st.columns(2)

            col1.metric(
                "Total Entries",
                total_entries
            )

            col2.metric(
                "Symptoms Tracked",
                unique_symptoms
            )

            # History table
            st.subheader("Recent Symptom Records")

            st.dataframe(
                df[
                    [
                        "id",
                        "symptom_description",
                        "severity",
                        "timestamp"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No symptom records found for this patient.")

    except requests.RequestException as e:

        st.error(f"Unable to retrieve symptom history: {e}")
