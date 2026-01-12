def extract_requirements(text):
    requirements = []

    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue

        if any(word in line.lower() for word in ["must", "should", "required"]):
            requirements.append({
                "requirement": line,
                "type": "Functional"
            })

    return requirements
