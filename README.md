
# SmartResume – Resume Analyzer

SmartResume is a web-based application that analyzes PDF resumes and compares detected skills with a job description.

## Features
- Upload PDF resumes
- Extract text from normal PDFs
- OCR support for scanned PDF resumes
- Detect technical skills
- Calculate skill match percentage
- Identify matched and missing skills
- Display suggestions for improvement
- View previous resume analysis results using analysis history

## Technologies Used
- HTML, CSS, JavaScript
- Python and FastAPI
- PyMuPDF
- Tesseract OCR
- Pytesseract and Pillow
- SQLite Database
- SQL

## Project Structure
- frontend – Website interface
- backend – FastAPI application
- uploads – Temporary uploaded resumes

## Requirements
- Python 3
- Tesseract OCR 5

For Windows, install Tesseract OCR before running the application.

## How to Run

Install Python dependencies:

    python -m pip install -r backend/requirements.txt

Start the backend:

    python -m uvicorn backend.app:app --reload

Start the frontend in another terminal:

    python -m http.server 5500 --directory frontend

Open in your browser:

    http://127.0.0.1:5500

## Analysis Method
The current version uses keyword-based skill matching to calculate the resume match percentage. It is a basic working prototype.

## Project Status
Basic working version completed.
