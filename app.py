import streamlit as st
from backend.pdf_processor import extract_pdf_text
from backend.analyzer import analyze_document
from backend.qa_engine import answer_question

st.set_page_config(page_title="Research Paper Analyzer", page_icon="📚", layout="wide")
st.title("📚 AI-Powered Research Paper Analyzer")
st.caption("Upload a research paper, understand its key sections, and ask questions about its content.")

with st.sidebar:
    st.header("About the project")
    st.write("An NLP-based assistant that extracts, summarizes and searches information from research papers.")
    st.info("Demo version: processing runs locally. No API key is required.")

uploaded = st.file_uploader("Upload your research paper (PDF)", type=["pdf"])
if uploaded:
    with st.spinner("Extracting text from your PDF..."):
        try:
            raw_text = extract_pdf_text(uploaded.getvalue())
        except Exception as e:
            st.error(f"Could not read this PDF: {e}")
            st.stop()

    if len(raw_text.strip()) < 100:
        st.warning("Very little text was extracted. The PDF may be scanned; OCR is not included in this demo.")
        st.stop()

    st.success(f"PDF processed successfully — {len(raw_text.split())} words extracted.")
    with st.spinner("Analysing the research paper..."):
        results = analyze_document(raw_text)

    tab1, tab2, tab3, tab4 = st.tabs(["📌 Overview", "📝 Summary", "🔍 Key information", "💬 Ask the paper"])

    with tab1:
        c1, c2, c3 = st.columns(3)
        c1.metric("Words extracted", f"{len(raw_text.split()):,}")
        c2.metric("Sentences", f"{results['sentence_count']:,}")
        c3.metric("Pages", "PDF text extracted")
        st.subheader("Document preview")
        st.text_area("First part of the document", raw_text[:5000], height=250)

    with tab2:
        st.subheader("Automatic summary")
        st.write(results["summary"])
        st.download_button("Download summary", results["summary"], file_name="research_summary.txt")

    with tab3:
        for heading, key in [
            ("Research objectives", "objectives"),
            ("Problem statement", "problem"),
            ("Methodology", "methodology"),
            ("Results / findings", "findings"),
            ("Conclusion", "conclusion"),
        ]:
            st.subheader(heading)
            st.write(results[key] or "No clearly labelled section was detected. Review the document preview or ask a question.")
        st.subheader("Important keywords")
        st.write(", ".join(results["keywords"]) if results["keywords"] else "No keywords detected.")

    with tab4:
        st.subheader("Ask a question about this paper")
        question = st.text_input("Example: What methodology does the paper use?")
        if st.button("Get answer", type="primary") and question.strip():
            with st.spinner("Searching the document..."):
                answer, evidence = answer_question(raw_text, question)
            st.markdown("**Answer**")
            st.write(answer)
            if evidence:
                with st.expander("View supporting text from the paper"):
                    for i, chunk in enumerate(evidence, 1):
                        st.markdown(f"**Relevant passage {i}**")
                        st.write(chunk)
else:
    st.info("👆 Upload a PDF to begin.")
    st.markdown("""
    **How to use**
    1. Upload a research paper in PDF format.
    2. Open the Summary tab to understand the paper quickly.
    3. Open Key information to inspect objectives, methodology and findings.
    4. Use Ask the paper to retrieve relevant passages for your questions.
    """)
