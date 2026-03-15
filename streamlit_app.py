import streamlit as st
from PIL import Image
from pathlib import Path

from src.image_preprocessing import preprocess_image
from src.ocr_engine_new import configure_tesseract, extract_text
from src.text_cleaning import clean_text


st.set_page_config(page_title="OCR Text Extraction", layout="wide")

st.title("OCR Text Extraction System")

with st.sidebar:
    st.header("Settings")

    lang = st.selectbox(
        "Language",
        ["eng", "eng+fra", "eng+spa"]
    )

    tesseract_cmd = st.text_input(
        "Tesseract Path (optional)",
        placeholder="Leave empty if installed in system path"
    )

try:
    configure_tesseract(tesseract_cmd if tesseract_cmd else None)
except Exception as e:
    st.warning(f"Tesseract configuration warning: {str(e)}")


st.subheader("Upload Image")

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png", "bmp", "tiff"]
)

if uploaded_file is not None:

    col1, col2 = st.columns([1, 1.2])

    with col1:
        st.markdown("### Original Image")

        image = Image.open(uploaded_file)

        st.image(image, use_container_width=True)

        st.caption(f"File: {uploaded_file.name}")

    with col2:
        st.markdown("### Extracted Text")

        with st.spinner("Processing image..."):

            try:
                temp_path = f"temp_{uploaded_file.name}"

                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                prepped = preprocess_image(temp_path)

                raw_text = extract_text(prepped, lang=lang)

                cleaned_text = clean_text(raw_text)

                if cleaned_text.strip():

                    st.markdown(cleaned_text.replace("\n", "  \n"))

                    lines = [l for l in cleaned_text.split("\n") if l.strip()]

                    col_stats1, col_stats2, col_stats3 = st.columns(3)

                    with col_stats1:
                        st.metric("Lines", len(lines))

                    with col_stats2:
                        st.metric("Characters", len(cleaned_text))

                    with col_stats3:
                        st.metric("Words", len(cleaned_text.split()))

                    st.download_button(
                        label="Download Extracted Text",
                        data=cleaned_text,
                        file_name=f"{Path(uploaded_file.name).stem}_extracted.txt",
                        mime="text/plain"
                    )

                else:
                    st.warning("No text detected in this image")

                Path(temp_path).unlink(missing_ok=True)

            except Exception as e:
                st.error(f"Error processing image: {str(e)}")

st.divider()

st.info("Upload an image to extract text using OCR.")