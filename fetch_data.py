import requests
import json

def fetch():
    print("Fetching data from HackerNews...")
    # Get the IDs of top stories
    url = "https://hacker-news.firebaseio.com/v0/topstories.json"
    response = requests.get(url)
    story_ids = response.json()[:25] # Get top 25 stories

    stories = []
    for s_id in story_ids:
        s_url = f"https://hacker-news.firebaseio.com/v0/item/{s_id}.json"
        story_data = requests.get(s_url).json()
        stories.append(story_data)

    # Save the raw data to a file for the next script
    with open("raw_data.json", "w") as f:
        json.dump(stories, f)
    print("Done! Raw data saved to raw_data.json")

if __name__ == "__main__":
    fetch()

