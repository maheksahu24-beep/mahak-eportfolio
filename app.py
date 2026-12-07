from pathlib import Path
import base64
import streamlit as st

# ----------------------------
# Mahak Sahu | E-Portfolio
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

# Editorial-modern visual theme
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.stApp {
    background: radial-gradient(circle at top right, #EFECE3 0%, #F7F5F0 45%, #F2EFE8 100%);
    color: #162232;
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    color: #142336;
}

h1, h2 {
    font-family: 'Fraunces', serif;
    letter-spacing: -0.02em;
}

.hero {
    background: linear-gradient(135deg, #102033 0%, #1E3A56 62%, #2D4E6E 100%);
    border-radius: 24px;
    padding: 2.35rem 2.4rem;
    color: #F8F7F3;
    border: 1px solid rgba(255, 255, 255, 0.10);
    box-shadow: 0 18px 40px -24px rgba(16, 32, 51, 0.45);
}

.hero h1 {
    color: #FFFFFF;
    font-size: clamp(2.3rem, 4.8vw, 3.55rem);
    margin: 0.25rem 0 0.5rem 0;
    line-height: 1.08;
}

.hero .tagline {
    color: #F3D5A5;
    font-weight: 600;
    font-size: 1.02rem;
    margin-bottom: 0.85rem;
}

.hero p {
    color: #DCE5EE;
    font-size: 1.02rem;
    line-height: 1.62;
    max-width: 690px;
    margin: 0;
}

.eyebrow {
    color: #E3B874;
    text-transform: uppercase;
    letter-spacing: 0.16em;
    font-size: 0.72rem;
    font-weight: 700;
}

.pill {
    display: inline-block;
    background: #FFFFFF;
    border: 1px solid #DDD9CE;
    color: #2B3B4E;
    border-radius: 999px;
    padding: 0.34rem 0.8rem;
    font-size: 0.8rem;
    font-weight: 500;
    margin: 0.2rem 0.35rem 0.2rem 0;
    box-shadow: 0 2px 6px rgba(20, 35, 54, 0.04);
}

.pill-accent {
    display: inline-block;
    background: #FDF3EC;
    border: 1px solid #F1C9B0;
    color: #9A3F1D;
    border-radius: 999px;
    padding: 0.28rem 0.72rem;
    font-size: 0.76rem;
    font-weight: 600;
    margin: 0.15rem 0.3rem 0.15rem 0;
}

.panel {
    background: #FFFFFF;
    border: 1px solid #E5E1D6;
    border-top: 4px solid #C85A32;
    border-radius: 20px;
    padding: 1.35rem 1.45rem;
    height: 100%;
    box-shadow: 0 10px 26px -22px rgba(20, 35, 54, 0.35);
}

.panel-gold { border-top-color: #C4933F; }
.panel-navy { border-top-color: #1E3A56; }

.panel h3 {
    margin-top: 0.35rem;
    margin-bottom: 0.45rem;
    font-size: 1.18rem;
}

/* Individual Certificate Plaque Styling */
.cert-plaque {
    background: linear-gradient(180deg, #FFFFFF 0%, #FCFBF7 100%);
    border: 1.5px solid #DED8C8;
    border-top: 6px solid #0A66C2;
    border-radius: 20px;
    padding: 1.65rem 1.8rem;
    margin-bottom: 1.4rem;
    box-shadow: 0 14px 30px -22px rgba(20, 35, 54, 0.35);
    position: relative;
}

.cert-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.65rem;
}

.cert-issuer-badge {
    background: #EEF5FC;
    color: #0A66C2;
    border: 1px solid #CFE2F7;
    font-weight: 700;
    font-size: 0.76rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 0.28rem 0.75rem;
    border-radius: 999px;
}

.cert-num {
    color: #8A7E6A;
    font-weight: 700;
    font-size: 0.82rem;
    letter-spacing: 0.12em;
}

.cert-title {
    font-family: 'Fraunces', serif;
    font-size: 1.4rem;
    font-weight: 700;
    color: #142336;
    margin: 0.25rem 0 0.45rem 0;
}

.cert-recipient {
    color: #2B3B4E;
    font-size: 0.95rem;
    margin-bottom: 0.35rem;
}

.cert-meta {
    color: #5C6C7E;
    font-size: 0.86rem;
    margin-bottom: 0.8rem;
}

.cert-footer {
    margin-top: 0.85rem;
    padding-top: 0.75rem;
    border-top: 1px dashed #DFD9CA;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 0.5rem;
    align-items: center;
}

.cert-id {
    font-family: monospace;
    font-size: 0.75rem;
    background: #F4F1E8;
    color: #3E4E60;
    padding: 0.25rem 0.6rem;
    border-radius: 8px;
    border: 1px solid #E3DFD3;
    word-break: break-all;
}

.muted {
    color: #607082;
    font-size: 0.9rem;
}

.stat-card {
    background: #FFFFFF;
    border: 1px solid #E5E1D6;
    border-radius: 16px;
    padding: 1rem 1.15rem;
    text-align: left;
    box-shadow: 0 6px 18px -18px rgba(20, 35, 54, 0.3);
}

.stat-card strong {
    display: block;
    font-family: 'Fraunces', serif;
    font-size: 1.65rem;
    color: #142336;
    line-height: 1.15;
}

.stat-card span {
    color: #627285;
    font-size: 0.82rem;
    font-weight: 500;
}

.section-kicker {
    color: #B84A27;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    font-size: 0.72rem;
}

hr { border-color: #E3DFD5; }

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #E8E4DA 0%, #DFDBD0 100%);
    border-right: 1px solid #D5D0C3;
}

[data-testid="stSidebar"] h1 {
    font-family: 'Fraunces', serif;
    font-size: 1.3rem;
}

a {
    color: #B84A27 !important;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# Profile & Certifications Data
# ----------------------------
NAME = "Mahak Sahu"
TAGLINE = "PGDM Student · Finance, Business Research & Applied AI Workflows"
INTRO = (
    "I am a PGDM student at the Fortune Institute of International Business (FIIB), "
    "combining financial analysis, structured business research, and applied generative AI "
    "workflows to solve practical business and operational problems."
)
EMAIL = ""
LINKEDIN_URL = ""
RESUME_FILE = DOCS / "Mahak_Sahu_Resume.pdf"

# Displayed one-by-one directly on the Certifications page (no folder required)
CERTIFICATIONS = [
    {
        "title": "Build with AI: LLM-Powered Applications with Streamlit",
        "issuer": "LinkedIn Learning",
        "completed": "Nov 29, 2026 · 07:57 PM UTC",
        "duration": "3 hours 16 minutes",
        "instructor": "Shea Hanson, Head of Learning Content Strategy",
        "skills": ["AI Software Development", "Streamlit", "Artificial Intelligence (AI)"],
        "credential_id": "9561f26b2d1de013e794523c80cc506783114ceecf0653a8cf155a36e8500963",
        "file": "cert_1.png",
    },
    {
        "title": "Hands-On AI: Build Automated Workflows in Google Workspace Studio",
        "issuer": "LinkedIn Learning",
        "completed": "Nov 30, 2026 · 04:25 AM UTC",
        "duration": "37 minutes",
        "instructor": "Shea Hanson, Head of Learning Content Strategy",
        "skills": ["Vibe Coding", "Google Workspace", "Artificial Intelligence (AI)"],
        "credential_id": "b88c413c53d98c2919ca483bf699e2b93b65caf9c3e36e6692056b6e34d2df3c",
        "file": "cert_2.png",
    },
    {
        "title": "GitHub Essential Training: 1 The Basics",
        "issuer": "LinkedIn Learning",
        "completed": "Nov 30, 2026 · 05:36 AM UTC",
        "duration": "1 hour 2 minutes",
        "instructor": "Shea Hanson, Head of Learning Content Strategy",
        "skills": ["GitHub"],
        "credential_id": "f77d8e43c3e6b9b2eb536d50d21f039743f6138cbb297b6594a3023c7797fa81",
        "file": "cert_3.png",
    },
    {
        "title": "Supabase Essential Training",
        "issuer": "LinkedIn Learning",
        "completed": "Nov 30, 2026 · 10:36 AM UTC",
        "duration": "3 hours 52 minutes",
        "instructor": "Shea Hanson, Head of Learning Content Strategy",
        "skills": ["Realtime Programming", "PostgreSQL"],
        "credential_id": "aa5eb53f3f332f05eccc30ea5eb3206ec0ae9da37e00b418c2acea574a048e8d",
        "file": "cert_4.png",
    },
]

PROJECTS = [
    {
        "title": "B+L SmartGuide: AI-Powered Customer Discovery Assistant",
        "category": "AI & Future of Work",
        "type": "Group Capstone Proposal & Prototype · Bausch + Lomb India",
        "stage": "WIP 3 · Solution Design, Architecture & Prototype Testing",
        "accent": "",
        "problem": (
            "First-time eye-care shoppers face an information-interpretation gap rather than "
            "an information-access gap: technical terms (hydrophilic, presbyopia, multifocal, "
            "modality), category-led navigation, split domains (bausch.in and bauschandlomb.in), "
            "thin care instructions, and an email-only reseller lookup create friction during discovery."
        ),
        "summary": (
            "Designed B+L SmartGuide—a grounded conversational assistant concept and interactive "
            "HTML/CSS/JS rule-based prototype that translates eye-care terminology into plain language, "
            "navigates users to official product pages, and enforces strict clinical safety boundaries."
        ),
        "focus": [
            "Public website audit & end-to-end customer journey mapping across B+L India web properties",
            "Structured elimination matrix separating AI value-add from static FAQ/navigation fixes",
            "Proposed Retrieval-Augmented Generation (RAG) & Microsoft Azure integration architecture (Entra ID, API Management, Azure AI Search, Azure OpenAI)",
            "Built a standalone interactive prototype (HTML5/CSS/JS) with clinical-intent guardrails and a non-uploaded prescription companion demo",
            "Executed 6 scripted functional test scenarios and defined 8 pilot KPIs and validation evidence requirements",
        ],
        "learning": (
            "Demonstrated that an AI interface cannot compensate for unverified or incomplete source "
            "content—grounding responses in approved brand/medical documents and enforcing non-negotiable "
            "escalation to eye-care professionals are essential before deploying generative AI."
        ),
        "callout_text": (
            "Prototype & Governance Highlight: Tested across 6 functional scenarios (general info, "
            "modality terminology, personal lens safety boundary, lens care, reseller lookup, and "
            "unknown material specs) with zero clinical diagnosis or unverified guessing."
        ),
        "evidence": "BL_SmartGuide_WIP3 (2).pptx",
        "evidence_label": "Download B+L SmartGuide WIP 3 deck",
    },
    {
        "title": "Automated OD & Attendance Query Responder (Gmail + Custom Gem)",
        "category": "AI & Future of Work",
        "type": "Applied Generative AI Workflow · Academic Operations",
        "stage": "Functional Workflow Automation",
        "accent": "panel-gold",
        "problem": (
            "Students and coordinators frequently exchange repetitive emails regarding On-Duty (OD) "
            "approvals, eligibility rules, documentation requirements, and attendance queries—leading "
            "to response delays, inconsistent policy explanations, and manual inbox overhead."
        ),
        "summary": (
            "Built an automated generative AI email-response workflow combining a custom Gemini Gem "
            "(trained on institutional OD and attendance guidelines) with Gmail workflow automation "
            "to classify incoming queries and generate policy-aligned replies."
        ),
        "focus": [
            "Configured a dedicated Gemini Gem grounded in institutional OD and attendance policy rules",
            "Connected Gmail workflow triggers to detect incoming student queries on OD status and attendance",
            "Structured prompt guardrails to separate standard policy queries from edge cases requiring manual coordinator escalation",
            "Standardized clear, polite email response templates with required next steps and documentation checklists",
        ],
        "learning": (
            "Learned how lightweight generative AI agents (Gems) paired with everyday workspace "
            "triggers eliminate repetitive administrative bottlenecks while maintaining accuracy through "
            "clear policy grounding and human escalation rules."
        ),
        "callout_text": (
            "Workflow Impact: Automates first-line responses for routine OD and attendance queries "
            "while flagging non-standard exceptions for human review."
        ),
        "evidence": "",
        "evidence_label": "",
    },
    {
        "title": "Financial Health Analysis: Decoding HUL’s Annual Report",
        "category": "Finance",
        "type": "Individual academic project",
        "stage": "Foundational learning project",
        "accent": "panel-navy",
        "problem": (
            "Understanding how headline accounting profit translates into actual cash generation "
            "and balance-sheet strength requires reading across all three financial statements together."
        ),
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
        "type": "Competition project · Two-member team",
        "stage": "Reached Round 3 (one of eight selected teams)",
        "accent": "",
        "problem": (
            "Electric two-wheeler manufacturers face acute single-source disruption risks in "
            "rare-earth magnets, requiring a quantified trade-off between inventory holding costs "
            "and production stoppage losses."
        ),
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
        "callout_text": (
            "Competition: Exelerai Delhi (shared through the Amistop app). Journey: cleared Round 1 "
            "and Round 2; selected among eight teams for Round 3 and presented the solution."
        ),
        "callout_caption": (
            "Model details in the submitted presentation: 140 buffer portfolios considered, "
            "84 feasible portfolios ranked, and 4,000 simulated years per portfolio."
        ),
        "evidence": "ThinkTank_Supply_Chain_Resilience.pptx",
        "evidence_label": "Download ThinkTank presentation",
    },
]

# Sidebar navigation
with st.sidebar:
    st.markdown("## MAHAK SAHU")
    st.caption("PERSONAL E-PORTFOLIO · FIIB")
    page = st.radio(
        "Explore",
        ["Home", "About", "Projects", "Certifications", "Learning & Skills", "Contact"],
        label_visibility="collapsed",
    )
    st.divider()
    st.markdown(f"**{len(PROJECTS)}** Projects & Case Studies  \n**{len(CERTIFICATIONS)}** Verified Certificates")
    if LINKEDIN_URL:
        st.link_button("LinkedIn profile", LINKEDIN_URL, use_container_width=True)

# ----------------------------
# Pages
# ----------------------------
if page == "Home":
    left, right = st.columns([1.68, 1], gap="large")
    with left:
        st.markdown(
            f"""<div class="hero">
            <div class="eyebrow">PORTFOLIO · FINANCE · RESEARCH · APPLIED AI</div>
            <h1>{NAME}</h1>
            <div class="tagline">{TAGLINE}</div>
            <p>{INTRO}</p>
            </div>""",
            unsafe_allow_html=True,
        )
        st.write("")
        m1, m2, m3 = st.columns(3)
        with m1:
            st.markdown(f'<div class="stat-card"><strong>0{len(PROJECTS)}</strong><span>Core Projects & Prototypes</span></div>', unsafe_allow_html=True)
        with m2:
            st.markdown(f'<div class="stat-card"><strong>0{len(CERTIFICATIONS)}</strong><span>AI & Tech Certifications</span></div>', unsafe_allow_html=True)
        with m3:
            st.markdown('<div class="stat-card"><strong>Top 8</strong><span>Exelerai Round 3 Finalist</span></div>', unsafe_allow_html=True)

        st.write("")
        st.markdown("### Focus areas")
        for label in [
            "AI & Future of Work",
            "Workflow Automation",
            "Finance & Financial Analysis",
            "Business Research",
            "Strategic Problem-Solving",
        ]:
            st.markdown(f'<span class="pill">{label}</span>', unsafe_allow_html=True)

    with right:
        photo = ASSETS / "profile.jpeg"
        if photo.exists():
            st.image(str(photo), use_container_width=True)
        else:
            st.markdown(
                '<div class="panel panel-navy"><h3>Profile photograph</h3>'
                '<p class="muted">Add your portrait at <code>assets/profile.jpeg</code> to display it here.</p></div>',
                unsafe_allow_html=True,
            )
        if RESUME_FILE.exists():
            st.download_button("Download my resume", RESUME_FILE.read_bytes(), file_name=RESUME_FILE.name, use_container_width=True)

    st.write("")
    st.markdown("### Featured work")
    for i in range(0, len(PROJECTS), 2):
        cols = st.columns(2, gap="large")
        for col, project in zip(cols, PROJECTS[i:i+2]):
            with col:
                st.markdown(f"""
                <div class="panel {project.get('accent', '')}">
                  <div class="section-kicker">{project['category']}</div>
                  <h3>{project['title']}</h3>
                  <p class="muted">{project['type']}</p>
                  <p>{project['summary']}</p>
                </div>""", unsafe_allow_html=True)
        st.write("")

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
        "Applied generative AI (RAG architecture, AI workflow automation, custom Gems), "
        "finance, financial statement analysis, business research, and evidence-based decision-making."
    )

elif page == "Projects":
    st.markdown('<div class="section-kicker">SELECTED WORK</div>', unsafe_allow_html=True)
    st.title("Projects, Prototypes & Competition")
    st.write("Structured across Problem Statement, Process & Solution Design, and Key Learnings.")
    for idx, project in enumerate(PROJECTS, start=1):
        st.markdown(f"### {idx:02d} · {project['title']}")
        st.markdown(
            f'<span class="pill-accent">{project["category"]}</span>'
            f'<span class="pill">{project["type"]}</span>'
            f'<span class="pill">{project["stage"]}</span>',
            unsafe_allow_html=True,
        )
        if project.get("problem"):
            st.markdown("**Problem statement**")
            st.write(project["problem"])
        st.markdown("**Solution overview**")
        st.write(project["summary"])
        st.markdown("**Process & execution**")
        for item in project["focus"]:
            st.markdown(f"- {item}")
        st.markdown("**Key learning / outcome**")
        st.write(project["learning"])

        if project.get("callout_text"):
            st.info(project["callout_text"])
        if project.get("callout_caption"):
            st.caption(project["callout_caption"])

        if project.get("evidence"):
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

elif page == "Certifications":
    st.markdown('<div class="section-kicker">VERIFIED CREDENTIALS</div>', unsafe_allow_html=True)
    st.title("Certifications")
    st.write("Individual course completion certificates across AI applications, Google Workspace automation, GitHub, and PostgreSQL/Supabase.")

    # Render each of the 4 certificates one by one directly on the page
    for idx, cert in enumerate(CERTIFICATIONS, start=1):
        skill_pills = "".join(f'<span class="pill">{s}</span>' for s in cert["skills"])
        st.markdown(f"""
        <div class="cert-plaque">
          <div class="cert-header">
            <span class="cert-issuer-badge">✓ {cert['issuer']} · Course Completion</span>
            <span class="cert-num">CERTIFICATE 0{idx} / 0{len(CERTIFICATIONS)}</span>
          </div>
          <div class="cert-title">{cert['title']}</div>
          <div class="cert-recipient">Awarded to <b>{NAME}</b></div>
          <div class="cert-meta">
            Completed on <b>{cert['completed']}</b> · Duration: <b>{cert['duration']}</b> · Signed by {cert['instructor']}
          </div>
          <div>{skill_pills}</div>
          <div class="cert-footer">
            <span class="cert-id">Credential ID: {cert['credential_id']}</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

        # Optional: if you upload cert_1.png .. cert_4.png directly into the main GitHub repo root, it renders right below its plaque
        cert_img = ROOT / cert["file"]
        if cert_img.exists():
            st.image(str(cert_img), use_container_width=True)
            st.write("")

elif page == "Learning & Skills":
    st.markdown('<div class="section-kicker">CONTINUOUS LEARNING</div>', unsafe_allow_html=True)
    st.title("Learning & Skills")
    st.write("A developing skill set shaped by coursework, prototypes, certifications, and projects.")
    a, b, c = st.columns(3, gap="large")
    with a:
        st.markdown(
            '<div class="panel"><h3>AI & Automation</h3><p>'
            'LLM & Streamlit Apps<br>RAG & Knowledge Grounding<br>Google Workspace & Gems<br>'
            'AI Safety & Guardrails<br>Rapid HTML/JS Prototyping</p></div>',
            unsafe_allow_html=True,
        )
    with b:
        st.markdown(
            '<div class="panel panel-gold"><h3>Finance & Business</h3><p>'
            'Financial statement reading<br>Financial health interpretation<br>Business research<br>'
            'Customer journey auditing</p></div>',
            unsafe_allow_html=True,
        )
    with c:
        st.markdown(
            '<div class="panel panel-navy"><h3>Tools & Databases</h3><p>'
            'GitHub & Version Control<br>Supabase & PostgreSQL<br>Python & Streamlit<br>'
            'Excel, SQL & Power BI</p></div>',
            unsafe_allow_html=True,
        )
    st.caption("Skill levels are intentionally not rated here. This section is updated as practical experience grows.")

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
