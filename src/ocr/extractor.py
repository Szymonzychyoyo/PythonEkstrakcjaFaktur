import pytesseract
from PIL import Image
import pdfplumber
from pathlib import Path


def extract_text(file_path: Path) -> str:
    if file_path.suffix.lower() in [".png", ".jpg", ".jpeg"]:
        image = Image.open(file_path)
        return pytesseract.image_to_string(image, lang="pol")

    if file_path.suffix.lower() == ".pdf":
        full_text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    full_text += text + "\n"
        return full_text

    raise ValueError("Nieobsługiwany format pliku")
