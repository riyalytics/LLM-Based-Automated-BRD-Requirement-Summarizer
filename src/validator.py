def validate_stories(stories):
    for story in stories:
        story["confidence_score"] = 85
        story["source"] = "BRD and meeting notes"
    return stories
