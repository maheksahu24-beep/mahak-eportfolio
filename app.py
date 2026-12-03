from pathlib import Path
import streamlit as st

# ----------------------------
# Mahak Sahu | E-Portfolio
# Edit the PROFILE and PROJECTS sections as your portfolio evolves.
# ----------------------------

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
DOCS = ROOT / "documents"

st.set_page_config(
    page_title="Mahak Sahu | E-Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Clean, editorial-style visual theme
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #F6F5F1; color: #182536; }
.block-container { max-width: 1160px; padding-top: 2rem; padding-bottom: 4rem; }
h1, h2, h3 { color: #17283D; }
h1, h2 { font-family: 'Playfair Display', serif; }
.hero {
    background: linear-gradient(120deg, #14263B 0%, #233F5B 100%);
    border-radius: 22px; padding: 2.2rem; color: #F8F7F2;
    border: 1px solid rgba(255,255,255,.08);
}
.hero h1 { color: #FFFFFF; font-size: clamp(2.2rem, 5vw, 3.5rem); margin: 0 0 .35rem 0; }
.hero p { color: #D6E0E9; font-size: 1.05rem; max-width: 680px; }
.eyebrow { color: #C9A96E; text-transform: uppercase; letter-spacing: .16em; font-size: .72rem; font-weight: 700; }
.pill {
    display: inline-block; border: 1px solid #D8D9D4; color: #45566A;
    border-radius: 999px; padding: .3rem .7rem; font-size: .78rem; margin: .15rem .25rem .15rem 0;
}
.panel {
    background: #FFFFFF; border: 1px solid #E7E6E0; border-radius: 18px;
    padding: 1.25rem 1.35rem; height: 100%;
}
.muted { color: #647386; }
.metric {
    background: #FFFFFF; border: 1px solid #E7E6E0; border-radius: 15px;
    padding: 1rem 1.1rem;
}
.metric strong { display:block; font-size:1.55rem; color:#17283D; }
.metric span { color:#657487; font-size:.82rem; }
.section-kicker { color:#A17C43; font-weight:700; text-transform:uppercase; letter-spacing:.13em; font-size:.72rem; }
hr { border-color: #E3E2DC; }
[data-testid="stSidebar"] { background: #ECEBE5; }
[data-testid="stSidebar"] h1 { font-family: 'DM Sans', sans-serif; font-size: 1.2rem; }
a { color: #9A7139 !important; }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# Profile content (update these values when needed)
# ----------------------------
NAME = "Mahak Sahu"
TAGLINE = "PGDM Student | Finance, Research & Data-Driven Decision Making"
INTRO = (
    "I am a PGDM student at the Fortune Institute of International Business (FIIB), "
    "building my understanding of finance, business research and analytical problem-solving. "
    "This portfolio brings together selected academic projects and learning experiences."
)
EMAIL = ""          # Add a professional email if you want it displayed.
LINKEDIN_URL = ""   # Add your LinkedIn URL.
RESUME_FILE = DOCS / "Mahak_Sahu_Resume.pdf"  # Add a PDF resume here to enable the download button.

PROJECTS = [
    {
        "title": "Financial Health Analysis: Decoding HUL’s Annual Report",
        "category": "Finance",
        "type": "Individual academic project",
        "stage": "Foundational learning project",
        "summary": (
            "An individual project focused on learning how to read and interpret a company's "
            "financial reports, and how the income statement, balance sheet and cash flow "
            "statement connect with one another."
        ),
        "focus": [
            "Reading and understanding annual-report information",
            "Connecting the income statement, balance sheet and cash flow statement",
            "Reviewing revenue, profitability, liquidity and cash generation",
            "Interpreting financial indicators to understand business health",
        ],
        "learning": (
            "The project helped build an initial understanding of financial statements and "
            "the way reported profit, operating cash flow and balance-sheet movements tell "
            "different but connected parts of a company's financial story."
        ),
        "evidence": "HUL_Financial_Health_Analysis.pptx",
        "evidence_label": "Download HUL project presentation",
    },
    {
        "title": "ThinkTank: Supply Chain Resilience & Buffer Strategy",
        "category": "Research & Strategic Problem-Solving",
        "type": "Competition project | Two-member team",
        "competition": "Exelerai Delhi (competition shared through the Amistop app)",
        "stage": "Reached Round 3 (one of eight selected teams)",
        "summary": (
            "A competition project examining supply-chain disruption risks, with a focus on "
            "rare-earth magnets used in electric two-wheelers. The team researched disruption "
            "cases, quantified possible shortage impacts, modelled buffer portfolios and "
            "developed an early-warning and response playbook."
        ),
        "focus": [
            "Research into supply-chain disruption cases and warning signals",
            "Quantification of buffer costs and shortage risks",
            "Comparison of alternative inventory and sourcing portfolios",
            "Scenario analysis and evidence-based recommendations",
            "Development of an early-warning system and 90-day response playbook",
        ],
        "learning": (
            "The project strengthened research-led problem-solving: moving from a broad "
            "business risk to measurable assumptions, comparing possible responses and "
            "presenting a recommendation supported by quantified analysis."
        ),
        "evidence": "ThinkTank_Supply_Chain_Resilience.pptx",
        "evidence_label": "Download ThinkTank presentation",
    },
]

# Sidebar navigation
with st.sidebar:
    st.markdown("## MAHAK SAHU")
    st.caption("PERSONAL E-PORTFOLIO")
    page = st.radio(
        "Explore",
        ["Home", "About", "Projects", "Learning & Skills", "Contact"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Finance · Research · Management")
    if LINKEDIN_URL:
        st.link_button("LinkedIn profile", LINKEDIN_URL, use_container_width=True)

# ----------------------------
# Pages
# ----------------------------
if page == "Home":
    left, right = st.columns([1.65, 1], gap="large")
    with left:
        st.markdown(
            f"""<div class="hero">
            <div class="eyebrow">WELCOME TO MY PORTFOLIO</div>
            <h1>{NAME}</h1>
            <p><b>{TAGLINE}</b></p>
            <p>{INTRO}</p>
            </div>""",
            unsafe_allow_html=True,
        )
        st.write("")
        st.markdown("### A snapshot of my interests")
        for label in ["Finance & Financial Understanding", "Business Research", "Strategic Problem-Solving", "Data Visualization"]:
            st.markdown(f'<span class="pill">{label}</span>', unsafe_allow_html=True)
    with right:
        photo = ASSETS / "profile.jpeg"
        if photo.exists():
            st.image(str(photo), use_container_width=True)
        else:
            st.markdown('<div class="panel"><h3>Profile photograph</h3><p class="muted">Add your photo at assets/profile.jpeg</p></div>', unsafe_allow_html=True)
        if RESUME_FILE.exists():
            st.download_button("Download my resume", RESUME_FILE.read_bytes(), file_name=RESUME_FILE.name, use_container_width=True)
    st.write("")
    st.markdown("### Featured work")
    c1, c2 = st.columns(2, gap="large")
    for col, project in zip([c1, c2], PROJECTS):
        with col:
            st.markdown(f"""
            <div class="panel">
              <div class="section-kicker">{project['category']}</div>
              <h3>{project['title']}</h3>
              <p class="muted">{project['type']}</p>
              <p>{project['summary']}</p>
            </div>""", unsafe_allow_html=True)
    st.caption("This portfolio is a work in progress. More projects and experiences will be added over time.")

elif page == "About":
    st.markdown('<div class="section-kicker">ABOUT</div>', unsafe_allow_html=True)
    st.title("A little about me")
    st.write(INTRO)
    st.markdown("### Education")
    st.markdown("""
    **Post Graduate Diploma in Management (PGDM)**  
    Fortune Institute of International Business (FIIB) · 2026–2028

    **Bachelor of Business Administration (BBA)**  
    Devi Ahilya Vishwavidyalaya (DAVV) · Graduated 2025
    """)
    st.markdown("### Areas I am exploring")
    st.write(
        "Finance, financial statement analysis, business research, data visualization "
        "and the use of evidence to support business decisions."
    )

elif page == "Projects":
    st.markdown('<div class="section-kicker">SELECTED WORK</div>', unsafe_allow_html=True)
    st.title("Projects & Competition")
    st.write("A selection of work that reflects my learning in finance and research-led problem-solving.")
    for idx, project in enumerate(PROJECTS, start=1):
        st.markdown(f"### {idx:02d} · {project['title']}")
        st.markdown(f'<span class="pill">{project["category"]}</span><span class="pill">{project["type"]}</span>', unsafe_allow_html=True)
        st.write(project["summary"])
        st.markdown("**Project focus**")
        for item in project["focus"]:
            st.markdown(f"- {item}")
        st.markdown("**Learning / outcome**")
        st.write(project["learning"])
        if project["category"].startswith("Research"):
            st.info(
                "Competition: Exelerai Delhi (shared through the Amistop app). Journey: cleared Round 1 and Round 2; selected among eight teams "
                "for Round 3 and presented the solution. The team did not finish as the winner."
            )
            st.caption(
                "Model details in the submitted presentation: 140 buffer portfolios considered, "
                "84 feasible portfolios ranked, and 4,000 simulated years per portfolio."
            )
        evidence = DOCS / project["evidence"]
        if evidence.exists():
            st.download_button(
                project["evidence_label"],
                evidence.read_bytes(),
                file_name=evidence.name,
                key=f"download_{idx}",
            )
        st.divider()
    brief = DOCS / "ThinkTank_Analysis_Brief.pdf"
    if brief.exists():
        st.download_button(
            "Download ThinkTank analysis brief",
            brief.read_bytes(),
            file_name=brief.name,
            key="thinktank_brief",
        )

elif page == "Learning & Skills":
    st.markdown('<div class="section-kicker">CONTINUOUS LEARNING</div>', unsafe_allow_html=True)
    st.title("Learning & Skills")
    st.write("A developing skill set shaped by coursework, independent practice and projects.")
    a, b = st.columns(2, gap="large")
    with a:
        st.markdown('<div class="panel"><h3>Finance & Business</h3><p>Financial statement reading<br>Financial health interpretation<br>Business research<br>Problem-solving</p></div>', unsafe_allow_html=True)
    with b:
        st.markdown('<div class="panel"><h3>Tools & Analytics</h3><p>Excel<br>SQL<br>Python<br>Power BI<br>Data visualization</p></div>', unsafe_allow_html=True)
    st.caption("Skill levels are intentionally not rated here. This section can be updated as you gain more practical experience.")

elif page == "Contact":
    st.markdown('<div class="section-kicker">GET IN TOUCH</div>', unsafe_allow_html=True)
    st.title("Contact")
    st.write("For academic, project and professional conversations:")
    if EMAIL:
        st.markdown(f"**Email:** [{EMAIL}](mailto:{EMAIL})")
    else:
        st.info("Add your professional email in app.py to display it here.")
    if LINKEDIN_URL:
        st.markdown(f"**LinkedIn:** [View my profile]({LINKEDIN_URL})")
    else:
        st.info("Add your LinkedIn profile URL in app.py to display it here.")
    st.caption("Phone number is not displayed in this starter version.")

st.markdown("---")
st.caption("© Mahak Sahu · E-Portfolio · Built with Streamlit")
