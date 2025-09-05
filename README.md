# Personalized AI Morning Briefing Agent 📰🎙️

This project is an intelligent Python agent that serves as a personal morning podcast host. It fetches the latest news based on your interests, gets the current weather, uses Google's Gemini API to write a conversational briefing script, and converts it into an MP3 audio file you can listen to.

The entire application is wrapped in a user-friendly web interface built with Streamlit.

---

### ✨ Live Demo

**[https://ai-morning-briefing-agent.streamlit.app/](https://your-app-name.streamlit.app/)**

---

### Key Features

* **Dynamic & Personalized Content:** Fetches real-time news articles from GNews API based on user-defined topics.
* **Real-Time Data Integration:** Pulls current weather information for a specific location using the OpenWeatherMap API.
* **AI-Powered Summarization:** Leverages the Google Gemini API to analyze the gathered data and generate a unique, coherent, and conversational script.
* **Text-to-Speech Conversion:** Automatically converts the final script into a ready-to-play MP3 audio file using gTTS.
* **Interactive Web UI:** A simple and clean interface built with Streamlit allows users to easily input their topics and interact with the agent.

### ⚙️ How It Works

The agent follows a simple but powerful "Sensor -> Brain -> Actuator" model:

1.  **Sensors (Data Gathering):** The agent first calls the GNews and OpenWeatherMap APIs to gather raw text data about the user's topics and local weather.
2.  **Brain (Processing):** All the raw text is packaged into a carefully designed prompt and sent to the Google Gemini API. Gemini processes the information and writes a high-quality briefing script.
3.  **Actuator (Action):** The generated text script is passed to the gTTS library, which creates the final MP3 audio file.



### 🛠️ Tech Stack

* **Language:** Python
* **Web Framework:** Streamlit
* **Generative AI:** Google Gemini API
* **Data Sources:** GNews API, OpenWeatherMap API
* **Text-to-Speech:** gTTS
* **Deployment:** Streamlit Community Cloud

### 🚀 Setup and Local Installation

To run this project on your local machine:

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/ai-morning-briefing-agent.git](https://github.com/your-username/ai-morning-briefing-agent.git)
    cd ai-morning-briefing-agent
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows, use: .\.venv\Scripts\activate
    ```

3.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Create a `.env` file:** Create a file named `.env` in the root directory and add your secret API keys:
    ```
    GEMINI_API_KEY="YOUR_GEMINI_API_KEY_HERE"
    WEATHER_API_KEY="YOUR_OPENWEATHERMAP_API_KEY_HERE"
    GNEWS_API_KEY="YOUR_GNEWS_API_KEY_HERE"
    ```

5.  **Run the Streamlit app:**
    ```bash
    streamlit run app.py
    ```
