import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

from PyPDF2 import PdfReader
from docx import Document

from utils.clause_detector import detect_clauses
from utils.risk_engine import calculate_risk
from utils.ai_analyzer import analyze_contract


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Contract Risk Analyzer",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ AI Contract Risk Analyzer")

st.markdown("""
Upload a **PDF** or **DOCX** contract to perform an automated legal risk analysis.

### Features
- 📄 Extract Contract Text
- 📊 Contract Dashboard
- ⚖️ Clause Detection
- 🚨 Risk Scoring
- 📋 Missing Clause Detection
- 🤖 AI Legal Analysis
""")

uploaded_file = st.file_uploader(
    "Upload Contract",
    type=["pdf", "docx"]
)

if uploaded_file:

    text = ""

    # -----------------------------
    # Read PDF
    # -----------------------------
    if uploaded_file.name.endswith(".pdf"):

        reader = PdfReader(uploaded_file)

        for page in reader.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

    # -----------------------------
    # Read DOCX
    # -----------------------------
    elif uploaded_file.name.endswith(".docx"):

        document = Document(uploaded_file)

        for paragraph in document.paragraphs:

            text += paragraph.text + "\n"

    st.success("✅ Contract uploaded successfully!")

    # -----------------------------
    # Clause Detection
    # -----------------------------
    detected_clauses = detect_clauses(text)

    risk_score, risk_level, missing_clauses = calculate_risk(
        detected_clauses
    )

    word_count = len(text.split())
    character_count = len(text)

    clauses_found = sum(detected_clauses.values())
    total_clauses = len(detected_clauses)

    coverage = round((clauses_found / total_clauses) * 100)

    # -----------------------------
    # Dashboard
    # -----------------------------
    st.subheader("📊 Contract Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Words", word_count)
    c2.metric("Characters", character_count)
    c3.metric("Clauses", f"{clauses_found}/{total_clauses}")
    c4.metric("Coverage", f"{coverage}%")

    st.divider()

    # -----------------------------
    # Risk Dashboard
    # -----------------------------
    st.subheader("⚠️ Overall Contract Risk")

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=risk_score,
            title={"text": "Overall Contract Risk"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "darkred"},
                "steps": [
                    {"range": [0, 30], "color": "lightgreen"},
                    {"range": [30, 70], "color": "gold"},
                    {"range": [70, 100], "color": "tomato"},
                ],
            },
        )
    )

    st.plotly_chart(fig, use_container_width=True)

    a, b = st.columns(2)

    a.metric("Risk Score", f"{risk_score}/100")

    if "Low" in risk_level:
        b.success(risk_level)

    elif "Medium" in risk_level:
        b.warning(risk_level)

    else:
        b.error(risk_level)

    st.divider()

    # -----------------------------
    # Executive Summary
    # -----------------------------
    st.subheader("📄 Executive Summary")

    st.info(f"""
This contract contains **{clauses_found}** out of **{total_clauses}** legal clauses.

Coverage: **{coverage}%**

Overall Risk: **{risk_level}**

Manual legal review is recommended before signing.
""")

    st.divider()

    # -----------------------------
    # Clause Analysis
    # -----------------------------
    st.subheader("📋 Clause Analysis")

    rows = []

    for clause, found in detected_clauses.items():

        rows.append(
            {
                "Clause": clause,
                "Status": "✅ Found" if found else "❌ Missing"
            }
        )

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # -----------------------------
    # Missing Clauses
    # -----------------------------
    st.subheader("⚠️ Missing Clauses")

    if missing_clauses:

        for clause in missing_clauses:

            st.warning(clause)

    else:

        st.success("No important clauses are missing.")

    st.divider()

    # -----------------------------
    # AI Legal Analysis
    # -----------------------------
    st.subheader("🤖 AI Legal Analysis")

    if st.button("🤖 Analyze with AI"):

        with st.spinner("Analyzing contract using Llama 3.2..."):

            try:

                ai_result = analyze_contract(text)

                st.success("AI Analysis Completed!")

                st.markdown(ai_result)

            except Exception as e:

                st.error("AI Analysis Failed")
                st.exception(e)

    st.divider()

    # -----------------------------
    # Download Report
    # -----------------------------
    report = f"""
AI CONTRACT RISK REPORT

Words: {word_count}
Characters: {character_count}

Clauses Found: {clauses_found}/{total_clauses}
Coverage: {coverage}%

Risk Score: {risk_score}
Risk Level: {risk_level}

Missing Clauses:

"""

    for clause in missing_clauses:
        report += f"- {clause}\n"

    report += f"""

Executive Summary

This contract contains {clauses_found} out of {total_clauses} important legal clauses.

Coverage: {coverage}%

Overall Risk: {risk_level}

Manual legal review is recommended.
"""

    st.download_button(
        "📥 Download Risk Report",
        report,
        file_name="Contract_Risk_Report.txt",
        mime="text/plain"
    )

    st.divider()

    # -----------------------------
    # Extracted Contract
    # -----------------------------
    st.subheader("📄 Extracted Contract")

    st.text_area(
        "Contract Text",
        text,
        height=400
    ) 