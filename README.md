# AI-Powered Research Paper Analyzer

A local mini-project built with Python, Streamlit, PyMuPDF and TF-IDF.

## Requirements
- Python 3.10 or later
- VS Code (recommended)
- Internet connection for the first package installation

## Run the project
1. Extract the ZIP file.
2. Open the `ai_research_paper_analyzer` folder in VS Code.
3. Open Terminal in VS Code.
4. Create a virtual environment (recommended):
   - Windows: `py -m venv .venv`
   - Activate: `.venv\Scripts\activate`
5. Install dependencies: `pip install -r requirements.txt`
6. Start the app: `streamlit run app.py`
7. Open the local URL shown in the terminal (normally http://localhost:8501).

## Architecture
- `app.py`: Streamlit frontend and user interaction.
- `backend/pdf_processor.py`: extracts text from PDF pages using PyMuPDF.
- `backend/analyzer.py`: extractive summary, keyword frequency and labelled-section detection.
- `backend/qa_engine.py`: splits document into overlapping chunks, ranks them using TF-IDF cosine similarity and returns relevant passages.

## Important limitations
- The demo extracts selectable PDF text. Scanned/image-only PDFs need OCR.
- Summary is extractive, not a generative AI summary.
- Question answering retrieves relevant passages; it does not generate a verified natural-language answer.
- Section extraction works best when the PDF has clearly labelled headings.
- Always verify extracted information against the original paper.

## Suggested future enhancements
Integrate Hugging Face summarization and question-answering models, LangChain document chains, and FAISS or ChromaDB vector search.
