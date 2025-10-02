import streamlit as st
import requests
# Streamlit App Title
st.title(" Langflow Astra API - Trip Planner")
# User input
user_input = st.text_input(" Enter your request:", "give me 1 week pune trip plan according to todays date")
# API endpoint & headers
url = f"https://api.langflow.astra.datastax.com/lf/5e657dac-cd31-4cc4-83b8-747ca1375807/api/v1/run/32ad91ec-2970-4bc3-acad-7fefc7bfec3e"

headers = {
"Content-Type": "application/json",
"Authorization": "Bearer AstraCS:OIATabcMoDFgqpMcbfZQlhAt:846fa1dbd4724f6f9568d5491c90d131a57878f9888686dc4cb499ebb61d801d"
}
# Button to send input
if st.button("Send to Langflow"):
    payload = {
        "input_value": user_input,
        "output_type": "chat",
        "input_type": "chat"
    }
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        result = response.json()
        # Extract only the "text" field from nested JSON
        try:
            text_output = result["outputs"][0]["outputs"][0]["results"]["message"]["data"]["text"]
            st.success(" Trip Plan Generated")
            st.write(text_output) # Only show text
        except (KeyError, IndexError):
            st.error(" Could not extract text from response")
            st.json(result) # fallback: show full JSON
    except requests.exceptions.RequestException as e:
        st.error(f" API request error: {e}")
    except ValueError as e:
        st.error(f" Response parsing error: {e}")