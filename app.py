# app.py
import streamlit as st
from agent import run_briefing_agent # Import our agent's main function
from config import TOPICS as default_topics # Import default topics for the text box

# --- UI Configuration ---
st.set_page_config(
    page_title="Your AI Morning Briefing",
    page_icon="📰",
    layout="wide"
)

st.title("📰 Your Personalized AI Morning Briefing")
st.markdown("Catch up on the latest news, in just 2 minutes!")
st.markdown("Enter topics you're interested in, one per line. The agent will fetch the latest news, summarize it, and generate an audio briefing just for you.")

# --- User Input Section ---
st.header("Step 1: Enter Your Location")
city_input = st.text_input("For which city would you like the weather?", value="Kharagpur")

st.header("Step 2: Choose Your Topics")
default_topics_text = "\n".join(default_topics)
topics_input = st.text_area("Enter your topics (one per line):", value=default_topics_text, height=150)

# --- Agent Execution ---
if st.button("Generate My Briefing", type="primary"):
    if not topics_input.strip():
        st.error("Please enter at least one topic.")
    else:
        # Convert the text area string into a list of clean topic strings
        topics_list = [topic.strip() for topic in topics_input.split('\n') if topic.strip()]

        # Show a spinner while the agent is working
        with st.spinner("Your agent is gathering news and creating your briefing... This might take a moment."):
            try:
                # Call the agent function
                script, audio_filename = run_briefing_agent(topics_list)

                st.success("Your briefing is ready!")

                # Display the audio player
                st.subheader("Listen to Your Briefing")
                st.audio(audio_filename)
                
                # Display the generated script
                st.subheader("Your Briefing Script")
                st.text_area("", value=script, height=300)

            except Exception as e:
                st.error(f"An error occurred: {e}")