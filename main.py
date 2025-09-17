from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

import shutil
import os
from pdf2image import convert_from_path
from PIL import Image
import pytesseract
import cv2
import numpy as np

# ---------------- FastAPI app ----------------
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- Upload settings ----------------
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "bmp", "tiff", "pdf"}

def allowed_file(filename: str):
    return any(filename.lower().endswith(ext) for ext in ALLOWED_EXTENSIONS)

# ---------------- Main OMR Parsing ----------------
@app.post("/parse-omr/")
async def parse_omr(file: UploadFile = File(...)):
    if not allowed_file(file.filename):
        raise HTTPException(status_code=400, detail="Only image or PDF files are allowed!")

    # Save uploaded file
    file_location = f"{UPLOAD_DIR}/{file.filename}"
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Convert PDF to images if needed
    images = []
    if file.filename.lower().endswith(".pdf"):
        images = convert_from_path(file_location)
    else:
        image = Image.open(file_location)
        images = [image]

    results = []

    # Process each page/image
    for image in images:
        open_cv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        gray = cv2.cvtColor(open_cv_image, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV)

        # OCR
        custom_config = r'--oem 3 --psm 6'
        extracted_text = pytesseract.image_to_string(thresh, config=custom_config)

        # Parse multiple rolls
        current_roll = None
        current_answers = []

        for line in extracted_text.split('\n'):
            line = line.strip()
            if not line:
                continue

            if "Roll" in line or "roll" in line:
                # Save previous roll block
                if current_roll is not None:
                    results.append({
                        "roll_number": current_roll,
                        "answers": current_answers
                    })
                    current_answers = []

                # Extract roll number
                parts = line.replace(":", " ").split()
                roll_found = False
                for part in parts:
                    if part.isdigit():
                        current_roll = part
                        roll_found = True
                        break
                if not roll_found:
                    current_roll = "Unknown"
                continue

            # Capture answers
            if ":" in line:
                q_part, ans_part = line.split(":", 1)
                current_answers.append({"question": q_part.strip(), "answer": ans_part.strip()})

        # Append last roll in page
        if current_roll is not None:
            results.append({
                "roll_number": current_roll,
                "answers": current_answers
            })

    return JSONResponse(content={"results": results})
