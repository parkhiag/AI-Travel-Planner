import streamlit as st
from dotenv import load_dotenv
import os
from utils import create_client, generate_itinerary

import utils.transport
import utils.session
# Load environment variables
load_dotenv()

# Initialize Groq client
client = create_client()

# Streamlit UI
st.set_page_config(page_title="AI Travel Planner", page_icon="🗺️")
st.title("🗺️ AI Travel Planner")
st.write("Plan your perfect trip using AI!")

# User inputs
destination = st.text_input("Enter Destination")
dates = st.text_input("Enter Travel Dates (e.g., 10th Dec - 15th Dec)")
interests = st.text_input("Your Interests (e.g., adventure, food, history)")

if st.button("Generate Itinerary"):
    if destination and dates and interests:
        with st.spinner("Creating your AI travel plan..."):
            itinerary = generate_itinerary(client, destination, dates, interests)
            st.subheader("Your AI-Generated Travel Plan")
            st.write(itinerary)
    else:
        st.warning("Please fill all the fields!")
