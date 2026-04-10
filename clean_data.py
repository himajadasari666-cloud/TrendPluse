import json

def clean():
    print("Cleaning data...")
    # 1. Load the raw data you just fetched
    with open("raw_data.json", "r") as f:
        raw_stories = json.load(f)

    cleaned_stories = []
    for story in raw_stories:
        # 2. We only keep the Title and the Score (cleaning out the junk)
        if story and 'title' in story and 'score' in story:
            cleaned_stories.append({
                "title": story['title'],
                "score": story['score']
            })

    # 3. Save the clean data for the analyzer
    with open("clean_data.json", "w") as f:
        json.dump(cleaned_stories, f)
    print("Done! Clean data saved to clean_data.json")

if __name__ == "__main__":
    clean()

