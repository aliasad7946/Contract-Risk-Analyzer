import streamlit as st
from PyPDF2 import PdfReader
from docx import Document

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Contract Risk Analyzer",
    page_icon="⚖️",
    layout="wide"
)

# -----------------------------
# Title
# -----------------------------
st.title("⚖️ AI Contract Risk Analyzer")

st.write(
    "Upload a contract and extract its text for AI analysis."
)

# -----------------------------
# File Upload
# -----------------------------
uploaded_file = st.file_uploader(
    "Upload a PDF or DOCX contract",
    type=["pdf", "docx"]
)

# -----------------------------
# Process Uploaded File
# -----------------------------
if uploaded_file:

    text = ""

    # Read PDF
    if uploaded_file.name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)

        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted

    # Read DOCX
    elif uploaded_file.name.endswith(".docx"):
        document = Document(uploaded_file)

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

    st.success("✅ Contract uploaded successfully!")

    # -----------------------------
    # Contract Statistics
    # -----------------------------
    word_count = len(text.split())
    character_count = len(text)

    st.subheader("📊 Contract Statistics")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Words", word_count)

    with col2:
        st.metric("Characters", character_count)

    # -----------------------------
    # Risk Dashboard
    # -----------------------------
    st.subheader("⚠️ Risk Dashboard")

    risk_clauses = {
        "Confidentiality": "confidential" in text.lower(),
        "Termination": "termination" in text.lower(),
        "Indemnification": "indemn" in text.lower(),
        "Governing Law": "governing law" in text.lower(),
        "Arbitration": "arbitration" in text.lower(),
        "Force Majeure": "force majeure" in text.lower(),
    }

    for clause, found in risk_clauses.items():
        if found:
            st.success(f"✅ {clause} clause detected")
        else:
            st.warning(f"⚠️ {clause} clause not found")

    # -----------------------------
    # Extracted Text
    # -----------------------------
    st.subheader("📄 Extracted Text")

    st.text_area(
        "Contract Contents",
        text,
        height=400
    )