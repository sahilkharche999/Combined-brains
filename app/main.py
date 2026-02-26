import streamlit as st

from core.report_generator import generate_report
from utils.logger import setup_logger

logger = setup_logger(__name__)

st.set_page_config(page_title="AI Drug Research Crawler", layout="wide")

st.title("AI Drug Research Crawler")
st.caption("Evidence-grounded biomedical research discovery")

drug_name = st.text_input("Enter Drug / Target Name")

if st.button("Generate Report") and drug_name.strip():
    with st.spinner("Running multi-intent crawl and analysis..."):
        result = generate_report(drug_name.strip())

    st.subheader("Structured Research Report")
    st.markdown(result["report"])

    st.subheader("Source Traceability")
    for src in result["sources"]:
        st.markdown(
            f"- [{src['title']}]({src['url']}) — confidence score: {src['score']}"
        )
