
import streamlit as st
from core.report_generator import generate_report

st.set_page_config(page_title="AI Drug Research Crawler", layout="wide")

st.title("AI Drug Research Crawler Demo")
st.write("Enter a drug name to generate a structured research report with sources.")

drug_name = st.text_input("Drug Name")

if st.button("Generate Report") and drug_name:
    with st.spinner("Crawling web & generating report..."):
        result = generate_report(drug_name)

    st.subheader("Research Report")
    st.markdown(result["report"])

    st.subheader("Sources")
    for src in result["sources"]:
        st.markdown(f"- [{src['title']}]({src['url']})")
