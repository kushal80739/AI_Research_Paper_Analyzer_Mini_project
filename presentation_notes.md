# Presentation guide (5–7 minutes)

## 1. Introduction
Good morning. Our project is titled AI-Powered Research Paper Analyzer. Students and researchers spend significant time reading lengthy research papers. Our system helps them understand a paper by extracting its text, generating a summary, identifying important sections and retrieving relevant passages for questions.

## 2. Problem statement
Manual analysis of multiple research papers is time-consuming. Technical language and lengthy content make it difficult to quickly identify objectives, methodology, results and conclusions.

## 3. Objectives
- Upload research papers in PDF format.
- Extract text automatically.
- Generate short summaries.
- Identify objectives, problem statement, methodology, findings and conclusion when labelled sections are present.
- Answer questions by retrieving relevant passages.
- Provide a simple interface.

## 4. Frontend explanation
The frontend is developed using Streamlit. It contains a PDF upload component and four tabs: Overview, Summary, Key Information and Ask the Paper. The user uploads a PDF and sees the extracted content and analysis.

## 5. Backend explanation
PyMuPDF reads the uploaded PDF and extracts selectable text. The analyzer module splits the text into sentences, calculates word frequencies, selects high-scoring sentences for an extractive summary, detects labelled sections and extracts frequent keywords. The question-answering module divides the document into overlapping chunks, converts them into TF-IDF vectors and uses cosine similarity to retrieve the most relevant passages for a question.

## 6. Live demonstration
1. Run `streamlit run app.py`.
2. Upload a research paper PDF.
3. Show the successful extraction and word count in Overview.
4. Open Summary and explain the selected sentences.
5. Open Key Information and show detected sections and keywords.
6. Ask: “What is the methodology used in this paper?” or a question clearly answered in the sample PDF.
7. Expand supporting passages to show where the answer was retrieved from.

## 7. Conclusion
The project demonstrates how NLP can reduce the effort needed to inspect research papers. It provides document extraction, extractive summarization, section identification and relevant-passage retrieval in one interface.

## 8. Honest technical note
This demonstration uses extractive NLP and TF-IDF retrieval. It is not yet a generative LLM assistant. Hugging Face models, LangChain and FAISS/ChromaDB are proposed enhancements for a more advanced version.
