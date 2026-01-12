# LLM-Based Automated BRD & Requirement Summarizer

## Objective
The objective of this project is to automate the conversion of unstructured business documents such as **Business Requirement Documents (BRDs)** and **meeting notes** into **structured requirements and user stories**.

This project demonstrates a real-world Business Analyst workflow using Python by transforming raw business inputs into clear, actionable outputs that can be reviewed by stakeholders or used in tools like Jira.

---

## Problem Statement
In many organizations, BRDs and meeting notes are:
- Unstructured
- Inconsistent
- Difficult to interpret
- Time-consuming to analyze manually

Business Analysts often spend a large amount of time converting these documents into structured requirements and user stories. This project addresses that problem by automating the initial requirement extraction and structuring process.

---

## Key Features
- Reads unstructured documents in **TXT, DOCX, and PDF** formats
- Processes both **BRDs and meeting notes**
- Extracts functional requirements using rule-based logic
- Converts requirements into:
  - User stories
  - Acceptance criteria
  - Priority (MoSCoW)
  - Complexity estimation
- Exports outputs in:
  - **JSON** format (machine-readable)
  - **CSV** format (Excel/Jira-friendly)
- Modular and clean Python architecture
- End-to-end execution with real file inputs and outputs

---

## Project Architecture
LLM-Based-Automated-BRD-Requirement-Summarizer
│
├── app.py # Main execution script
├── requirements.txt # Python dependencies
├── README.md # Project documentation
│
├── src # Core application logic
│ ├── document_loader.py
│ ├── requirement_extractor.py
│ ├── user_story_generator.py
│ ├── validator.py
│ └── exporter.py
│
├── data # Input documents
│ ├── brd
│ │ └── sample_brd.txt
│ └── meeting_notes
│ └── meeting.txt
│
├── output # Generated outputs
│ ├── json
│ ├── csv
│ └── summary
│
└── venv # Virtual environment (not tracked)

---

## Execution Flow
1. Load BRD documents from the `data/brd` folder
2. Load meeting notes from the `data/meeting_notes` folder
3. Combine all document text into a single input
4. Extract functional requirements using keyword-based rules
5. Generate user stories and acceptance criteria
6. Validate and enrich the extracted data
7. Export results into JSON, CSV, and summary text files

---

## Sample Input

### BRD Example
The system must allow users to upload documents.
The system should generate structured requirements.
Outputs must be exportable in CSV format.

### Meeting Notes Example
Stakeholders want faster requirement analysis.
Manual processing causes delays.

---

## Sample Output

After execution, the following files are generated:
- `output/json/user_stories.json`  
  Contains structured user stories in JSON format

- `output/csv/user_stories.csv`  
  Spreadsheet-friendly output that can be opened in Excel or imported into Jira

- `output/summary/summary.txt`  
  Confirms successful execution of the pipeline

---

## Technology Stack
- Python 3
- pandas
- python-docx
- PyPDF2
- Virtual Environment (venv)

---

## How to Run the Project (Step-by-Step)

### Step 1: Clone the Repository
git clone https://github.com/riyalytics/LLM-Based-Automated-BRD-Requirement-Summarizer.git
cd LLM-Based-Automated-BRD-Requirement-Summarizer

### Step 2: Create and Activate Virtual Environment
python -m venv venv
venv\Scripts\activate

### Step 3: Install Dependencies
pip install -r requirements.txt

### Step 4: Run the Application
python app.py

### Step 5: View the Output
After execution, check the output folder:
output/
├── json
├── csv
└── summary

### Use Cases:
Business Analysts automating requirement analysis
Product teams converting raw notes into structured user stories
Demonstrating Python-based document processing skills

### Future Enhancements:
Integrate Large Language Models (LLMs) for intelligent requirement inference
Detect ambiguous or missing requirements
Generate Jira-ready payloads
Add Streamlit UI for document upload and visualization
Improve validation and confidence scoring

### Author:
Riya
GitHub: https://github.com/riyalytics
