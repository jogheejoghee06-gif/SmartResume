
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pypdf import PdfReader
from pathlib import Path
import pytesseract
import fitz
from PIL import Image
import io
from backend.database import save_analysis, get_analysis_history
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

app = FastAPI(title="SmartResume API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = Path(__file__).resolve().parent.parent / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

SKILLS = [
    "python", "java", "html", "css", "javascript",
    "react", "sql", "mysql", "fastapi", "flask",
    "machine learning", "communication"
]


def extract_text(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""

    for page in doc:
        page_text = page.get_text().strip()

        if page_text:
            text += page_text + " "
        else:
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
            image = Image.open(
                io.BytesIO(pix.tobytes("png"))
            )
            text += pytesseract.image_to_string(image) + " "

    doc.close()
    return text


@app.get("/")
def home():
    return {"message": "SmartResume API is running"}

@app.get("/history")
def analysis_history():
    return get_analysis_history()

@app.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):
    if not resume.filename.lower().endswith(".pdf"):
        return {"error": "Please upload a PDF file"}

    content = await resume.read()

    if not content.startswith(b"%PDF"):
        return {"error": "Invalid PDF file"}

    file_path = UPLOAD_DIR / Path(resume.filename).name
    file_path.write_bytes(content)

    text = extract_text(str(file_path)).lower()

    found_skills = [
        skill for skill in SKILLS if skill in text
    ]

    job_text = job_description.lower()

    required_skills = [
        skill for skill in SKILLS if skill in job_text
    ]

    matched = [
        skill for skill in required_skills
        if skill in found_skills
    ]

    missing = [
        skill for skill in required_skills
        if skill not in found_skills
    ]

    score = round(
        len(matched) / len(required_skills) * 100
    ) if required_skills else 0

    save_analysis(
        resume.filename,
        score,
        matched,
        missing
    )

    return {
        "score": score,
        "skills": found_skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "suggestion": (
            "Consider learning the missing skills."
            if missing else "Your detected skills match the listed requirements."
        )
    }
