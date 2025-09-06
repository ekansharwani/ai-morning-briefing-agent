import os
from dotenv import load_dotenv

# Import our modular functions
from fetch_news import fetch_news_for_topics
from weather import get_weather
from summarizer import generate_briefing_script
from audio import create_audio_file

def run_briefing_agent(list_of_topics, city):
    """
    Runs the entire agent process for a given list of topics.
    Returns the generated script and the audio file path.
    """
    load_dotenv()
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    weather_api_key = os.getenv("WEATHER_API_KEY")
    gnews_api_key = os.getenv("GNEWS_API_KEY")

    if not all([gemini_api_key, weather_api_key, gnews_api_key]):
        raise ValueError("API keys not found. Please check your .env file.")

    # 1. Gather PERSONALIZED information
    print("Fetching news and weather...")
    personalized_news = fetch_news_for_topics(gnews_api_key, list_of_topics)
    weather = get_weather(weather_api_key, city)

    # 2. Generate the script
    print("Generating script...")
    script = generate_briefing_script(gemini_api_key, personalized_news, weather)
    
    # 3. Create the audio file
    print("Creating audio file...")
    audio_filename = "morning_briefing.mp3"
    create_audio_file(script, audio_filename)
    
    print("Agent run complete.")
    return script, audio_filename