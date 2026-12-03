from pathlib import Path
import streamlit as st
EMAIL = "28-mahak.sahu@fiib.edu.in"

LINKEDIN_URL = "https://www.linkedin.com/in/mahaksahu16"

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
DOCS = ROOT / "documents"

st.set_page_config(page_title="Mahak Sahu | E-Portfolio", page_icon="✦",
                   layout="wide", initial_sidebar_state="collapsed")

# Edit these details as your portfolio grows.
NAME = "Mahak Sahu"
TAGLINE = "Finance | Business Research | Data-Driven Decision Making"
INTRO = (
    "I am a PGDM student at the Fortune Institute of International Business (FIIB), "
    "building my understanding of finance, business research and analytical problem-solving. "
    "This portfolio brings together selected projects and learning experiences."
)
EMAIL = ""          # Add a professional email if you want it displayed.
LINKEDIN_URL = ""   # Add your LinkedIn profile URL.
RESUME_FILE = DOCS / "Mahak_Sahu_Resume.pdf"

PROJECTS = [
    {
        "number": "01",
        "title": "Financial Health Analysis: Decoding HUL’s Annual Report",
        "category": "FINANCE",
        "kind": "Individual academic project",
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
        "evidence_label": "Download HUL presentation",
    },
    {
        "number": "02",
        "title": "ThinkTank: Supply Chain Resilience & Buffer Strategy",
        "category": "RESEARCH & STRATEGIC PROBLEM-SOLVING",
        "kind": "Competition project · Two-member team",
        "stage": "Reached Round 3 · One of eight selected teams",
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

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');
:root {--navy:#101D33;--navy2:#1A3557;--blue:#5AA7E8;--gold:#E7BD76;--ink:#17243A;--muted:#66758A;}
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:radial-gradient(circle at 8% 4%,rgba(90,167,232,.10),transparent 25rem),linear-gradient(180deg,#F8F7F3 0%,#F2F5F9 100%);color:var(--ink);}
[data-testid="stHeader"] {background:rgba(248,247,243,.94);height:2.5rem;}
[data-testid="stSidebar"] {display:none;}
.block-container {max-width:1220px;padding-top:.8rem;padding-bottom:3.5rem;}
h1,h2,h3 {font-family:'Manrope',sans-serif;color:var(--navy);letter-spacing:-.035em;}
.brand-row {display:flex;align-items:center;justify-content:space-between;gap:1rem;padding:.25rem .15rem .85rem;border-bottom:1px solid rgba(16,29,51,.12);margin-bottom:.6rem;}
.brand-name {color:var(--navy);font-family:'Manrope',sans-serif;font-size:1.05rem;font-weight:800;letter-spacing:.10em;}
.brand-sub {color:#758196;font-size:.68rem;font-weight:700;letter-spacing:.18em;text-transform:uppercase;margin-top:.12rem;}
.brand-tag {color:#8B6B3E;background:rgba(231,189,118,.18);border:1px solid rgba(190,145,77,.28);border-radius:999px;padding:.42rem .8rem;font-size:.70rem;font-weight:700;letter-spacing:.08em;}
div[role="radiogroup"] {display:flex;flex-wrap:wrap;gap:.45rem;padding:.35rem 0 1.1rem;border-bottom:1px solid rgba(16,29,51,.10);margin-bottom:1.2rem;}
div[role="radiogroup"]>label {background:rgba(255,255,255,.78);border:1px solid #E1E6ED;border-radius:999px;padding:.42rem .95rem;margin:0!important;transition:all .18s ease;}
div[role="radiogroup"]>label:hover {border-color:#8CBCE5;background:#fff;transform:translateY(-1px);}
div[role="radiogroup"]>label p {font-size:.86rem;font-weight:650;color:#34445B;}
div[role="radiogroup"]>label>div:first-child {display:none;}
div[role="radiogroup"]>label:has(input:checked) {background:var(--navy);border-color:var(--navy);}
div[role="radiogroup"]>label:has(input:checked) p {color:#fff!important;}
.hero {position:relative;overflow:hidden;background:radial-gradient(circle at 90% 15%,rgba(90,167,232,.27),transparent 17rem),radial-gradient(circle at 75% 110%,rgba(231,189,118,.18),transparent 18rem),linear-gradient(125deg,#101D33 0%,#1A3557 65%,#23496C 100%);border-radius:26px;padding:clamp(1.7rem,4vw,3.3rem);color:#F8FAFD;min-height:350px;box-shadow:0 18px 45px rgba(16,29,51,.14);border:1px solid rgba(255,255,255,.10);}
.hero:after {content:"✦";position:absolute;right:5%;bottom:-5.8rem;color:rgba(255,255,255,.055);font-size:19rem;line-height:1;pointer-events:none;}
.eyebrow,.section-kicker {color:#C9A96E;text-transform:uppercase;letter-spacing:.19em;font-size:.70rem;font-weight:800;margin-bottom:.65rem;}
.hero h1 {color:#fff;font-size:clamp(2.7rem,6vw,4.8rem);line-height:1.04;margin:0 0 .8rem;}
.hero .tagline {color:#C9E3FA;font-size:clamp(1rem,2vw,1.22rem);font-weight:650;margin-bottom:.85rem;}
.hero .intro {color:#E1E8F0;max-width:660px;font-size:1rem;line-height:1.8;margin-bottom:1.3rem;}
.hero-chip {display:inline-block;color:#F7F8FB;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.08);border-radius:999px;padding:.42rem .78rem;margin:.18rem .25rem .18rem 0;font-size:.78rem;font-weight:600;}
.photo-frame {background:#E8EDF3;border:6px solid rgba(255,255,255,.9);border-radius:24px;overflow:hidden;box-shadow:0 18px 42px rgba(16,29,51,.16);}
.section-heading {color:var(--navy);font-family:'Manrope',sans-serif;font-size:clamp(1.7rem,3vw,2.35rem);font-weight:800;letter-spacing:-.045em;margin:0 0 .45rem;}
.section-copy {color:var(--muted);max-width:760px;margin-bottom:1.2rem;}
.project-card,.soft-panel {background:rgba(255,255,255,.95);border:1px solid #E3E8EF;border-radius:20px;padding:1.35rem 1.45rem;box-shadow:0 8px 25px rgba(16,29,51,.045);margin-bottom:.7rem;}
.project-card {transition:transform .2s ease,box-shadow .2s ease;}
.project-card:hover {transform:translateY(-3px);box-shadow:0 16px 32px rgba(16,29,51,.10);}
.project-number {color:#A1ADBC;font-size:.75rem;font-weight:800;letter-spacing:.15em;}
.project-category {display:inline-block;color:#8B6737;background:#FBF4E8;border:1px solid #F0E0C5;border-radius:999px;padding:.3rem .62rem;font-size:.66rem;font-weight:800;letter-spacing:.10em;margin:.55rem 0 .7rem;}
.project-card h3 {font-size:1.18rem;line-height:1.35;margin:.1rem 0 .55rem;}
.project-meta {color:#718096;font-size:.78rem;font-weight:650;margin-bottom:.75rem;}
.project-card p {color:#526176;font-size:.91rem;}
.stat-card {background:#fff;border:1px solid #E3E8EF;border-radius:17px;padding:1.05rem 1.15rem;box-shadow:0 6px 20px rgba(16,29,51,.035);}
.stat-value {color:var(--navy);font-family:'Manrope',sans-serif;font-size:1.45rem;font-weight:800;}
.stat-label {color:#748196;font-size:.76rem;margin-top:.15rem;}
.gold-line {height:3px;width:52px;border-radius:9px;background:linear-gradient(90deg,#D7A95E,#F0D9AC);margin:.8rem 0 1rem;}
.stDownloadButton button,.stLinkButton a {border-radius:999px!important;border:1px solid #D7B77E!important;background:#FFF9EF!important;color:#604A2C!important;font-weight:700!important;}
.stDownloadButton button:hover,.stLinkButton a:hover {background:#F8EBD5!important;}
.footer {color:#8290A2;border-top:1px solid #E1E6EC;padding-top:1rem;margin-top:2.5rem;font-size:.78rem;text-align:center;}
@media(max-width:760px){.block-container{padding-left:1rem;padding-right:1rem;}.brand-tag{display:none;}div[role="radiogroup"]{gap:.25rem;}div[role="radiogroup"]>label{padding:.35rem .65rem;}div[role="radiogroup"]>label p{font-size:.76rem;}.hero{min-height:auto;}}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="brand-row">
  <div><div class="brand-name">MAHAK SAHU</div><div class="brand-sub">Personal E-Portfolio</div></div>
  <div class="brand-tag">FINANCE · RESEARCH · MANAGEMENT</div>
</div>
""", unsafe_allow_html=True)

page = st.radio("Main navigation", ["Home", "About", "Projects", "Learning & Skills", "Contact"],
                horizontal=True, label_visibility="collapsed")

if page == "Home":
    left, right = st.columns([1.65, .9], gap="large", vertical_alignment="center")
    with left:
        st.markdown(f"""
        <div class="hero">
          <div class="eyebrow">WELCOME TO MY PORTFOLIO</div>
          <h1>{NAME}</h1>
          <div class="tagline">{TAGLINE}</div>
          <div class="intro">{INTRO}</div>
          <span class="hero-chip">Finance</span><span class="hero-chip">Business Research</span>
          <span class="hero-chip">Problem-Solving</span><span class="hero-chip">Data Visualization</span>
        </div>""", unsafe_allow_html=True)
    with right:
        photo = ASSETS / "profile.jpeg"
        if photo.exists():
            st.markdown('<div class="photo-frame">', unsafe_allow_html=True)
            st.image(str(photo), use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="soft-panel"><div class="section-kicker">PROFILE</div><h3>Mahak Sahu</h3><p>Place your photograph at <code>assets/profile.jpeg</code>.</p></div>', unsafe_allow_html=True)
        if RESUME_FILE.exists():
            st.download_button("↓  Download Resume", RESUME_FILE.read_bytes(),
                               file_name=RESUME_FILE.name, use_container_width=True)

    st.write("")
    st.markdown('<div class="section-kicker">A QUICK INTRODUCTION</div><div class="section-heading">Curious about how businesses work.</div><div class="section-copy">I enjoy exploring how financial information, research and structured analysis can help explain business challenges and support better decisions.</div>', unsafe_allow_html=True)
    a, b, c = st.columns(3)
    for col, value, label in [(a, "Finance", "Primary area of interest"),
                              (b, "Research", "Evidence-led problem-solving"),
                              (c, "Learning", "Building skills through projects")]:
        with col:
            st.markdown(f'<div class="stat-card"><div class="stat-value">{value}</div><div class="stat-label">{label}</div></div>', unsafe_allow_html=True)

    st.write("")
    st.markdown('<div class="section-kicker">SELECTED WORK</div><div class="section-heading">A few projects I have worked on.</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2, gap="large")
    for col, project in zip([c1, c2], PROJECTS):
        with col:
            st.markdown(f"""<div class="project-card">
            <div class="project-number">{project['number']} / SELECTED PROJECT</div>
            <div class="project-category">{project['category']}</div><h3>{project['title']}</h3>
            <div class="project-meta">{project['kind']}</div><p>{project['summary']}</p></div>""",
            unsafe_allow_html=True)
    st.caption("This portfolio is a work in progress. More projects and experiences will be added over time.")

elif page == "About":
    st.markdown('<div class="section-kicker">BEHIND THE WORK</div><div class="section-heading">A little about me.</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-copy">{INTRO}</div>', unsafe_allow_html=True)
    a, b = st.columns(2, gap="large")
    with a:
        st.markdown("""<div class="soft-panel"><div class="section-kicker">EDUCATION</div>
        <h3>PGDM</h3><p><b>Fortune Institute of International Business (FIIB)</b><br>2026–2028</p>
        <div class="gold-line"></div><h3>Bachelor of Business Administration</h3>
        <p><b>Devi Ahilya Vishwavidyalaya (DAVV)</b><br>Graduated 2025</p></div>""", unsafe_allow_html=True)
    with b:
        st.markdown("""<div class="soft-panel"><div class="section-kicker">AREAS I AM EXPLORING</div>
        <h3>Finance & financial understanding</h3><p>Reading financial statements and understanding what they reveal about a business.</p>
        <div class="gold-line"></div><h3>Research & problem-solving</h3>
        <p>Breaking down business challenges, examining evidence and comparing possible solutions.</p></div>""", unsafe_allow_html=True)

elif page == "Projects":
    st.markdown('<div class="section-kicker">SELECTED WORK</div><div class="section-heading">Projects & competition.</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-copy">A selection of work that reflects my learning in financial understanding and research-led problem-solving.</div>', unsafe_allow_html=True)
    for project in PROJECTS:
        st.markdown(f"""<div class="project-card"><div class="project-number">{project['number']} / PROJECT</div>
        <div class="project-category">{project['category']}</div><h3>{project['title']}</h3>
        <div class="project-meta">{project['kind']} · {project['stage']}</div><p>{project['summary']}</p></div>""",
        unsafe_allow_html=True)
        st.markdown("**Project focus**")
        for item in project["focus"]:
            st.markdown(f"- {item}")
        st.markdown("**Learning / outcome**")
        st.write(project["learning"])
        if project["category"].startswith("RESEARCH"):
            st.info("Competition: Exelerai Delhi (shared through the Amistop app). The team cleared Round 1 and Round 2, was selected among eight teams for Round 3 and presented its solution. The team did not finish as the winner.")
            st.caption("The submitted presentation describes 140 buffer portfolios considered, 84 feasible portfolios ranked, and 4,000 simulated years per portfolio.")
        evidence = DOCS / project["evidence"]
        if evidence.exists():
            st.download_button(f"↓  {project['evidence_label']}", evidence.read_bytes(),
                               file_name=evidence.name, key=f"download_{project['number']}")
        st.write("")
    brief = DOCS / "ThinkTank_Analysis_Brief.pdf"
    if brief.exists():
        st.download_button("↓  Download ThinkTank analysis brief", brief.read_bytes(),
                           file_name=brief.name, key="thinktank_brief")

elif page == "Learning & Skills":
    st.markdown('<div class="section-kicker">CONTINUOUS LEARNING</div><div class="section-heading">Learning, one step at a time.</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-copy">A developing skill set shaped by coursework, independent practice and projects. I prefer to show the areas I am working on rather than assign skill percentages.</div>', unsafe_allow_html=True)
    a, b = st.columns(2, gap="large")
    with a:
        st.markdown("""<div class="soft-panel"><div class="section-kicker">01 · BUSINESS</div><h3>Finance & Management</h3>
        <div class="gold-line"></div><p>Financial statement reading<br>Financial health interpretation<br>Business research<br>Structured problem-solving</p></div>""", unsafe_allow_html=True)
    with b:
        st.markdown("""<div class="soft-panel"><div class="section-kicker">02 · DIGITAL TOOLS</div><h3>Tools & Analytics</h3>
        <div class="gold-line"></div><p>Excel<br>SQL<br>Python<br>Power BI<br>Data visualization</p></div>""", unsafe_allow_html=True)
    st.caption("Skill levels are intentionally not rated here. This section can be updated as practical experience grows.")


elif page == "Contact":
    st.markdown('<div class="section-kicker">LET’S CONNECT</div><div class="section-heading">Open to meaningful conversations.</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-copy">For academic, project and professional conversations, you can reach me through the details below.</div>', unsafe_allow_html=True)
    a, b = st.columns(2, gap="large")
    with a:
        st.markdown('<div class="soft-panel"><div class="section-kicker">EMAIL</div><h3>Say hello.</h3>', unsafe_allow_html=True)
        if EMAIL:
            st.markdown(f"**Email:** [{EMAIL}](mailto:{EMAIL})")
        else:
            st.caption("Add your professional email in app.py to display it here.")
        st.markdown("</div>", unsafe_allow_html=True)
    with b:
        st.markdown('<div class="soft-panel"><div class="section-kicker">LINKEDIN</div><h3>Connect professionally.</h3>', unsafe_allow_html=True)
        if LINKEDIN_URL:
            st.link_button("View my LinkedIn profile", LINKEDIN_URL)
        else:
            st.caption("Add your LinkedIn profile URL in app.py to display it here.")
        st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="footer">© Mahak Sahu · Personal E-Portfolio · Built with Streamlit</div>', unsafe_allow_html=True)
