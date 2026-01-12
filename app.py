from src.document_loader import load_all_documents
from src.requirement_extractor import extract_requirements
from src.user_story_generator import generate_user_stories
from src.validator import validate_stories
from src.exporter import export_json, export_csv
import os

print("Starting BRD & Requirement Summarizer...")

# Load documents
print("Loading BRD documents...")
brd_text = load_all_documents("data/brd")

print("Loading meeting notes...")
meeting_text = load_all_documents("data/meeting_notes")

# Combine all text
combined_text = brd_text + meeting_text
print("Documents loaded successfully.")

# Extract requirements
print("Extracting requirements...")
requirements = extract_requirements(combined_text)
print(f"Found {len(requirements)} requirements.")

# Generate user stories
print("Generating user stories...")
stories = generate_user_stories(requirements)

# Validate stories
print("Validating stories...")
validated_stories = validate_stories(stories)

# Ensure output folders exist
os.makedirs("output/json", exist_ok=True)
os.makedirs("output/csv", exist_ok=True)
os.makedirs("output/summary", exist_ok=True)

# Export outputs
print("Exporting outputs...")
export_json(validated_stories, "output/json/user_stories.json")
export_csv(validated_stories, "output/csv/user_stories.csv")

with open("output/summary/summary.txt", "w", encoding="utf-8") as f:
    f.write("Requirement summarization completed successfully.")

print("Process completed successfully.")
print("Check the output folder for results.")
