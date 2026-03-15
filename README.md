# OCR Text Extraction Web App

This project is a simple OCR (Optical Character Recognition) web application that extracts text from images using **OpenCV** and **Tesseract OCR**.  
The interface is built with **Streamlit**, allowing users to upload images and instantly extract text.

---

# Features

- Upload images through a web interface
- Automatic image preprocessing for better OCR accuracy
- Text extraction using Tesseract
- Clean and formatted output text
- Download extracted text as a `.txt` file
- Supports multiple languages

---

# Tech Stack

- Python
- Streamlit
- OpenCV
- Tesseract OCR
- Pytesseract
- Pillow

---

# Project Structure

ocr-text-extraction
│
├── streamlit_app.py
├── requirements.txt
├── README.md
│
└── src
├── image_preprocessing.py
├── ocr_engine.py
└── text_cleaning.py

Run the Application
Start the Streamlit server

streamlit run app.py
Then open the browser at Local URL: http://localhost:8501

