def generate_user_stories(requirements):
    stories = []

    for req in requirements:
        stories.append({
            "user_story": f"As a user, I want {req['requirement']} so that business goals are achieved.",
            "acceptance_criteria": [
                "Given the system is available",
                "When the user performs the action",
                "Then the expected outcome occurs"
            ],
            "priority": "Must Have",
            "complexity": "Medium"
        })

    return stories
