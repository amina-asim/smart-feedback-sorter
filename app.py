
import streamlit as st
import requests

st.set_page_config(
    page_title="Smart Feedback Sorter",
    page_icon="💬",
    layout="centered"
)

WEBHOOK_URL = "http://localhost:5678/webhook/feedback"

st.title("💬 Smart Feedback Sorter")
st.write("Share your feedback and our AI will automatically classify it.")

with st.form("feedback_form"):
    name = st.text_input("Your Name")
    email = st.text_input("Email Address")
    message = st.text_area("Your Feedback", height=150)

    submitted = st.form_submit_button("Submit Feedback")

if submitted:
    if not name.strip() or not email.strip() or not message.strip():
        st.warning("Please complete all fields.")
    else:
        payload = {
            "name": name,
            "email": email,
            "message": message
        }

        with st.spinner("Analyzing your feedback..."):
            try:
                response = requests.post(
                    WEBHOOK_URL,
                    json=payload,
                    timeout=60
                )

                if response.status_code == 200:
                    result = response.json()

                    st.success("Your feedback was submitted successfully!")

                    st.subheader("AI Classification")
                    st.write("**Sentiment:**", result.get("sentiment", "N/A"))
                    st.write("**Category:**", result.get("category", "N/A"))
                    st.write("**Urgency:**", result.get("urgency", "N/A"))
                    st.write("**Summary:**", result.get("summary", "N/A"))

                else:
                    st.error(
                        response.json().get(
                            "error",
                            "We couldn't sort your feedback right now. Please try again."
                        )
                    )

            except requests.exceptions.RequestException:
                st.error(
                    "Unable to connect to the feedback service. "
                    "Please try again later."
                )
