import streamlit as st
from planner import generate_plan

st.set_page_config(page_title="AI Disaster Response Planner", layout="centered")
st.title("🚨 AI-Generated Disaster Response Planner")

disaster_type = st.selectbox("Select Disaster Type", ["Hurricane", "Earthquake", "Wildfire", "Flood", "Tornado"])
location = st.text_input("Enter Affected Location")

if st.button("Generate Response Plan"):
    if disaster_type and location:
        with st.spinner("Generating plan..."):
            plan = generate_plan(disaster_type, location)
            st.success("✅ Plan Generated!")
            st.text_area("Response Plan", value=plan, height=300)
    else:
        st.error("Please fill in both fields.")
