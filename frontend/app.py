
import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="HealthTrack",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 HealthTrack")
st.caption("Patient Symptom Monitoring Dashboard")

st.subheader("Patient Information")

patient_id = st.text_input(
    "Enter Patient ID",
    placeholder="Example: P101"
)

st.divider()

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

    submitted = st.form_submit_button("Submit Symptom")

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

                response.raise_for_status()
                st.success("Symptom recorded successfully!")

            except requests.RequestException as e:
                st.error(f"Submission failed: {e}")

st.divider()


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

            st.subheader("Recent Symptom Records")

            header = st.columns([0.5, 1.5, 0.7, 2, 0.5])

            header[0].markdown("**ID**")
            header[1].markdown("**Symptom**")
            header[2].markdown("**Severity**")
            header[3].markdown("**Timestamp**")
            header[4].markdown("**Delete**")

            for _, record in df.iterrows():
                cols = st.columns([0.5, 1.5, 0.7, 2, 0.5])

                symptom_id = int(record["id"])

                cols[0].write(symptom_id)
                cols[1].write(record["symptom_description"])
                cols[2].write(int(record["severity"]))
                cols[3].write(
                    record["timestamp"].strftime(
                        "%Y-%m-%d %H:%M:%S UTC"
                    )
                )

                if cols[4].button(
                    "🗑️",
                    key=f"delete_{symptom_id}",
                    help="Delete this symptom record"
                ):
                    try:
                        delete_response = requests.delete(
                            f"{API_URL}/symptoms/{symptom_id}",
                            timeout=10
                        )

                        delete_response.raise_for_status()

                        st.success(
                            "Symptom record deleted successfully!"
                        )

                        st.rerun()

                    except requests.RequestException as e:
                        st.error(
                            f"Unable to delete symptom record: {e}"
                        )

            st.divider()

            st.subheader("Symptom Analytics")

            available_symptoms = sorted(
                df["symptom_description"].unique().tolist()
            )

            selected_symptom = st.selectbox(
                "Filter by Symptom",
                available_symptoms
            )

            filtered_df = df[
                df["symptom_description"] == selected_symptom
            ].sort_values("timestamp")

            fig = px.line(
                filtered_df,
                x="timestamp",
                y="severity",
                markers=True,
                title=f"{selected_symptom} Severity Trend",
                labels={
                    "timestamp": "Date",
                    "severity": "Severity (1-10)"
                }
            )

            fig.update_yaxes(
                range=[0, 10],
                dtick=1
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

            st.subheader("Filter Symptom History")

            history_symptom = st.selectbox(
                "Choose symptom to view",
                ["All Symptoms"] + available_symptoms
            )

            if history_symptom == "All Symptoms":
                display_df = df
            else:
                display_df = df[
                    df["symptom_description"] == history_symptom
                ]

            st.dataframe(
                display_df[
                    [
                        "id",
                        "symptom_description",
                        "severity",
                        "timestamp"
                    ]
                ],
                width="stretch",
                hide_index=True
            )

        else:
            st.info("No symptom records found for this patient.")

    except requests.RequestException as e:
        st.error(f"Unable to retrieve symptom history: {e}")
