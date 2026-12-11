
# SmartResume – AI Resume Analyzer

SmartResume is a web-based application that analyzes resumes and compares them with job descriptions.

## Features
- Upload PDF resumes
- Extract text from PDF files
- OCR support for scanned PDF resumes
- Detect technical skills
- Calculate job match percentage
- Identify missing skills
- Display analysis results and suggestions

## Technologies Used
- HTML
- CSS
- JavaScript
- Python
- FastAPI
- PyMuPDF
- Tesseract OCR

## Project Structure
- frontend – Website design
- backend – Python API
- uploads – Uploaded resume files

## How to Run

Install dependencies:

    python -m pip install -r backend/requirements.txt

Start backend:

    python -m uvicorn backend.app:app --reload

Start frontend in another terminal:

    python -m http.server 5500 --directory frontend

Open http://127.0.0.1:5500

## Project Status
Basic working version completed.
