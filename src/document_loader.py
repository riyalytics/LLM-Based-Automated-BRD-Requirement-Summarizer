import os
from docx import Document
from PyPDF2 import PdfReader


def load_text_from_file(file_path):
    text = ""

    if file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

    elif file_path.endswith(".docx"):
        doc = Document(file_path)
        for para in doc.paragraphs:
            text += para.text + "\n"

    elif file_path.endswith(".pdf"):
        reader = PdfReader(file_path)
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"

    return text


def load_all_documents(folder_path):
    combined_text = ""
    for filename in os.listdir(folder_path):
        full_path = os.path.join(folder_path, filename)
        combined_text += load_text_from_file(full_path) + "\n"
    return combined_text
