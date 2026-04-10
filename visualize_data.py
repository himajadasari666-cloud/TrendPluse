import json

def visualize():
    print("Generating final report...")
    # 1. Load the analysis results
    with open("analysis.json", "r") as f:
        data = json.load(f)

    # 2. Create a visual text-based chart for the report
    report = f"""
    ====================================
    TRENDPULSE FINAL REPORT
    ====================================
    Total Stories Processed: {data['total_stories_checked']}
    
    TOP TRENDING STORY:
    Title: {data['top_story_title']}
    Score: {data['highest_score']} points
    
    CHART (Score Strength):
    [{'#' * (data['highest_score'] // 100)}] {data['highest_score']} pts
    ====================================
    """
    
    # 3. Save the final visualization
    with open("final_report.txt", "w") as f:
        f.write(report)
    
    print(report)
    print("SUCCESS! Final report saved to final_report.txt")

if __name__ == "__main__":
    visualize()





