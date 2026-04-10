import json

def analyze():
    print("Analyzing data...")
    # 1. Load the clean data
    with open("clean_data.json", "r") as f:
        stories = json.load(f)

    # 2. Find the story with the highest score
    if stories:
        top_story = max(stories, key=lambda x: x['score'])
        
        analysis_result = {
            "total_stories_checked": len(stories),
            "top_story_title": top_story['title'],
            "highest_score": top_story['score']
        }

        # 3. Save the analysis for the final chart
        with open("analysis.json", "w") as f:
            json.dump(analysis_result, f)
            
        print(f"Done! Trend found: {top_story['title']} with {top_story['score']} points.")

if __name__ == "__main__":
    analyze()



