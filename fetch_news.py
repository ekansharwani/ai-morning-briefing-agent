import requests
# Import libraries for handling dates and times to filter news articles
from datetime import datetime, timedelta

def fetch_news_for_topics(api_key, list_of_topics):
    """Fetches news articles from the GNews API based on a list of topics."""
    print("Fetching personalized news from GNews API...")
    if not list_of_topics:
        return "No topics provided."

    query = " OR ".join(f'"{topic}"' for topic in list_of_topics)
    
    # --- NEW CODE: Calculate yesterday's date to create a time window ---
    yesterday = datetime.now() - timedelta(days=1)
    # Format the date into the ISO 8601 format required by the GNews API
    from_date = yesterday.strftime('%Y-%m-%dT%H:%M:%SZ')

    base_url = "https://gnews.io/api/v4/search"
    params = {
        'q': query,
        'lang': 'en',
        'country': 'in',
        'max': 5,
        'apikey': api_key,
        'from': from_date # --- NEW CODE: Add the date filter to the request ---
    }

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()

        articles_text = []
        for article in data.get('articles', []):
            articles_text.append(f"Title: {article['title']}\nDescription: {article['description']}\n")
        
        # If no articles are found, return a helpful message
        if not articles_text:
            return "No recent articles found for your topics in the last 24 hours."
            
        return "\n".join(articles_text)

    except requests.exceptions.RequestException as e:
        return f"Error fetching news: {e}"
    except KeyError:
        return "Error: Could not parse news data. The API response might have changed."