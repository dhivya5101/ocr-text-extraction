import os
import shutil
from typing import Optional

import pytesseract


def get_tesseract_cmd(explicit_path: Optional[str] = None) -> str:
    """
    Locate tesseract executable automatically.
    """

    if explicit_path and os.path.isfile(explicit_path):
        return explicit_path

    env_path = os.environ.get("TESSERACT_CMD")
    if env_path and os.path.isfile(env_path):
        return env_path

    which_path = shutil.which("tesseract")
    if which_path:
        return which_path

    windows_default = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    if os.path.isfile(windows_default):
        return windows_default

    raise FileNotFoundError(
        "Tesseract not found. Install it and add to PATH."
    )


def configure_tesseract(tesseract_cmd: Optional[str] = None):
    """
    Configure pytesseract executable path.
    """
    pytesseract.pytesseract.tesseract_cmd = get_tesseract_cmd(tesseract_cmd)


def extract_text(image, lang: str = "eng", config: str = "") -> str:
    """
    Run OCR on processed image.
    """

    try:
        text = pytesseract.image_to_string(
            image,
            lang=lang,
            config=config
        )
        return text

    except Exception as e:
        raise RuntimeError(f"OCR extraction failed: {str(e)}")