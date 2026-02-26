from datetime import datetime

import streamlit as st

from core.report_generator import generate_report
from utils.logger import setup_logger

logger = setup_logger(__name__)

st.set_page_config(
    page_title="AI Research Agent",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Sidebar with app info and capabilities
st.sidebar.title("🧠 Research Agent")

st.sidebar.markdown(
    """
**Capabilities**
- Multi-intent biomedical crawling  
- Evidence ranking  
- LLM-grounded synthesis  
- Visual evidence extraction
"""
)

st.sidebar.caption("Production-grade AI Research PoC")

# Header content
st.title("🧬 AI Drug Research Agent")
st.caption(
    "Evidence-grounded biomedical discovery with full source and visual traceability"
)

# Input field
drug_name = st.text_input(
    "Drug / Gene / Target",
    placeholder="KCNT1, Quinidine, Potassium Channel",
)

# Execution flow
if st.button("🚀 Run Research") and drug_name.strip():
    logger.info(f"Running research agent for target={drug_name}")

    # noinspection PyTypeChecker
    with st.spinner("Running multi-intent crawl and synthesis pipeline..."):
        result = generate_report(drug_name.strip())

    st.subheader("📊 Intelligence Summary")
    c1, c2, c3 = st.columns(3)
    c1.metric("Sources Found", len(result["sources"]))
    c2.metric("Images Collected", len(result["images"]))
    c3.metric(
        "Generated At",
        datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
    )

    # ---------- REPORT ----------
    st.divider()
    st.subheader("📄 Structured Research Report")
    st.markdown(result["report"])

    # ---------- IMAGE GALLERY ----------
    if result["images"]:
        st.divider()
        st.subheader("🖼️ Visual Evidence Gallery")

        cols = st.columns(4)
        for idx, img_url in enumerate(result["images"][:16]):
            with cols[idx % 4]:
                st.image(img_url, use_container_width=True)

    # ---------- SOURCES ----------
    st.divider()
    st.subheader("📚 Reference Index (Citation Mapping)")

    ref_rows = []
    for idx, src in enumerate(result["sources"], start=1):
        ref_rows.append(
            {
                "Reference ID": f"S{idx}",
                "Title": src["title"] or "Untitled",
                "URL": src["url"],
                "Confidence Score": src["score"],
            }
        )

    st.dataframe(
        ref_rows,
        use_container_width=True,
        hide_index=True,
    )

    # ---------- DOWNLOAD OPTIONS ----------
    st.divider()
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    txt_content = f"Target: {drug_name}\n\n{result['report']}"

    d1, d2 = st.columns(2)
    base_filename = f"{drug_name.replace(' ', '_')}_research_report_{timestamp}"
    with d1:
        st.download_button(
            label="📄 Download as TXT",
            data=txt_content,
            file_name=f"{base_filename}.txt",
            mime="text/plain",
            use_container_width=True,
        )

    with d2:
        st.download_button(
            label="🧾 Download as Markdown",
            data=result['report'],
            file_name=f"{base_filename}.md",
            mime="text/markdown",
            use_container_width=True,
        )

else:
    st.info("Enter a drug, gene, or biological target and run the Research Agent.")
