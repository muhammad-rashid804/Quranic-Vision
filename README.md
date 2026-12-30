# Quranic Vision — Quran Ayah Recognition

A Gradio web application that accepts an image containing Arabic Quran text, preprocesses it with OpenCV, extracts Arabic OCR using EasyOCR (Tesseract fallback), searches the Al-Quran Cloud `quran-simple` corpus with RapidFuzz, and retrieves the Jalandhry Urdu translation and Ibn Kathir Urdu tafsir.

## Run locally (Windows / Linux)

1. Install Python 3.10 or 3.11.
2. Install Tesseract OCR and its Arabic language data (`ara`). Tesseract is optional at runtime; EasyOCR is the primary OCR engine.
3. Create and activate a virtual environment.
4. Install dependencies: `pip install -r requirements.txt`
5. Start the app: `python app.py`
6. Open `http://127.0.0.1:7860`.

The first run downloads EasyOCR model weights and Quran text data, so it needs internet access and may take several minutes.

## Deploy on Hugging Face Spaces

- Create a new **Gradio** Space.
- Upload the contents of this folder (not the parent folder) to the Space repository.
- Keep `app.py`, `requirements.txt`, and `backend/engine.py` at the shown paths.
- Choose a CPU Basic hardware tier to begin. First startup can be slow because EasyOCR downloads model weights.
- The Space URL becomes the public demo URL. Do not use `share=True` for permanent deployment; Spaces hosts the app.

## Project structure

```text
quranic-vision/
├── app.py                 # Gradio UI and request orchestration
├── requirements.txt
├── README.md
└── backend/
    ├── __init__.py
    └── engine.py          # preprocessing, OCR, matching and data retrieval
```

## Important limitations / academic integrity

- Fuzzy matching is a candidate-finding method, not proof of Quranic correctness. OCR may fail on ornate calligraphy, multi-column layouts, low resolution, or images containing multiple ayahs.
- The matching threshold is configurable; raising it reduces false positives but may increase missed matches. Review every result against a verified Mushaf.
- Urdu translation and tafsir are retrieved from external services. Availability, exact edition contents, and licensing/redistribution terms should be checked before public or commercial use. The app displays source names and does not claim independent scholarly verification.
- The existing notebook's claim of 100% results on synthetic text inputs is not an image-OCR accuracy evaluation. Real held-out image tests are needed for a defensible accuracy figure.
