import streamlit as st
from datetime import datetime
from core.report_generator import generate_report
from utils.logger import setup_logger

logger = setup_logger(__name__)

st.set_page_config(
    page_title="AI Drug Research Crawler",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- SIDEBAR ----------
st.sidebar.title("AI Research Crawler")
st.sidebar.markdown(
    """
**Purpose**
- Evidence-grounded biomedical research
- Multi-intent web crawling
- Source-backed LLM synthesis

**Best suited for**
- Rare disease research
- Drug repurposing discovery
- Pharma partner identification
"""
)

st.sidebar.divider()
st.sidebar.caption("Demo – Research Intelligence PoC")

# ---------- HEADER ----------
st.title("🧬 AI Drug Research Crawler")
st.caption("Production-grade biomedical research discovery with full source traceability")

# ---------- INPUT ----------
col1, col2 = st.columns([3, 1])
with col1:
    drug_name = st.text_input(
        label="Drug / Gene / Target Name",
        label_visibility="collapsed",
        placeholder="e.g. KCNT1, Quinidine, Potassium channel inhibitor",
    )
with col2:
    run_btn = st.button("🚀 Generate Report", use_container_width=True)

# ---------- MAIN LOGIC ----------
if run_btn and drug_name.strip():
    logger.info("UI trigger received for drug=%s", drug_name)

    with st.spinner("Running multi-intent crawl, ranking sources, and synthesizing report..."):
        result = generate_report(drug_name.strip())

    # ---------- METRICS ----------
    st.subheader("📊 Crawl Summary")

    total_sources = len(result["sources"])
    high_conf_sources = len([s for s in result["sources"] if s["score"] >= 2])

    m1, m2, m3 = st.columns(3)
    m1.metric("Total Sources", total_sources)
    m2.metric("High-Confidence Sources", high_conf_sources)
    m3.metric("Report Generated At", datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"))

    # ---------- REPORT ----------
    st.divider()
    st.subheader("📄 Structured Research Report")

    st.markdown(
        """
**Report Characteristics**
- Evidence-grounded
- Citation-enforced
- No speculative claims
- Explicit uncertainty handling
"""
    )

    st.markdown(result["report"])

    # ---------- SOURCE INSIGHTS ----------
    st.divider()
    st.subheader("🔎 Source Intelligence")

    with st.expander("View Crawled Sources (Ranked by Confidence)", expanded=False):
        for idx, src in enumerate(result["sources"], start=1):
            st.markdown(
                f"""
**S{idx}. {src['title'] or 'Untitled Source'}**  
- URL: {src['url']}  
- Confidence Score: `{src['score']}`
"""
            )

    # ---------- DOWNLOAD SECTION ----------
    st.divider()
    st.subheader("⬇️ Download Report")

    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M")
    base_filename = f"{drug_name.replace(' ', '_')}_research_report_{timestamp}"

    txt_content = (
        f"Drug / Target: {drug_name}\n"
        f"Generated At: {timestamp} UTC\n\n"
        f"{result['report']}\n\n"
        "Sources:\n"
        + "\n".join(
            f"- {s['title'] or 'Untitled'} | {s['url']} | score={s['score']}"
            for s in result["sources"]
        )
    )

    c1, c2 = st.columns(2)

    with c1:
        st.download_button(
            label="📄 Download as TXT",
            data=txt_content,
            file_name=f"{base_filename}.txt",
            mime="text/plain",
            use_container_width=True,
        )

    with c2:
        st.download_button(
            label="🧾 Download as Markdown",
            data=result["report"],
            file_name=f"{base_filename}.md",
            mime="text/markdown",
            use_container_width=True,
        )

else:
    st.info(
        "Enter a drug, gene, or biological target and generate a "
        "source-backed research intelligence report."
    )