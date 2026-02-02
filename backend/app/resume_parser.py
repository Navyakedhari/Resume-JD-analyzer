# app/resume_parser.py

import pdfplumber
import re

def extract_text_from_pdf(pdf_path: str) -> str:
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return clean_text(text)


def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)     # remove extra spaces
    text = re.sub(r'[•●▪]', ' ', text)   # remove bullets
    text = text.strip()
    return text
