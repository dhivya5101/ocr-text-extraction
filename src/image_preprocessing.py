from pathlib import Path
import cv2


def preprocess_image(image_path: str):
    """
    Load and preprocess image for better OCR accuracy.

    Steps:
    1. Convert to grayscale
    2. Remove noise
    3. Apply threshold
    4. Improve text edges

    Returns:
        Processed image ready for OCR
    """

    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError(f"OpenCV failed to load image: {image_path}")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    denoise = cv2.medianBlur(gray, 3)

    thresh = cv2.threshold(
        denoise,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 1))
    processed = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)

    return processed