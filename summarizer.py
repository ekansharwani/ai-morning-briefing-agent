import google.generativeai as genai

def generate_briefing_script(api_key, news_headlines, weather_info):
    """Generates a podcast script using the Gemini API."""
    print("Generating briefing script with Gemini...")
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash') # Using the fast model

    prompt = f"""
    You are a friendly and engaging morning podcast host. Your task is to create a short (about 300 words) audio briefing script based on the information provided below.
    Start with a cheerful greeting and the weather, then smoothly transition into the top headlines.
    Keep it concise and conversational, in as simple words as possible. No intro or outro music cues, just the script.

    Here is the information for today:

    Weather in Kharagpur:
    {weather_info}

    Top Headlines:
    {news_headlines}

    Now, please write the podcast script.
    """

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating script: {e}"