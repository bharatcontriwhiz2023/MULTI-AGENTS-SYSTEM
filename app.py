import streamlit as st
import time
from pipeline import run_research_pipeline

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchMind · Multi-Agent AI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=JetBrains+Mono:wght@300;400;500&display=swap');

/* ── Root palette ── */
:root {
    --bg:        #09090f;
    --surface:   #111120;
    --border:    #1e1e3a;
    --accent1:   #6c63ff;
    --accent2:   #ff6584;
    --accent3:   #43e97b;
    --text:      #e8e8f0;
    --muted:     #6b6b8a;
    --card-glow: rgba(108, 99, 255, 0.12);
}

/* ── Global reset ── */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'JetBrains Mono', monospace !important;
}

[data-testid="stHeader"] { background: transparent !important; }

/* ── Main container ── */
.block-container {
    max-width: 960px !important;
    padding: 2rem 2rem !important;
}

/* ── Hero title ── */
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.2rem, 5vw, 3.6rem);
    font-weight: 800;
    line-height: 1.1;
    letter-spacing: -0.03em;
    background: linear-gradient(135deg, #6c63ff 0%, #ff6584 50%, #43e97b 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.25rem;
}

.hero-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    color: var(--muted);
    letter-spacing: 0.18em;
    text-transform: uppercase;
    margin-bottom: 2.5rem;
}

/* ── Input box ── */
[data-testid="stTextInput"] input {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.9rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s ease;
}
[data-testid="stTextInput"] input:focus {
    border-color: var(--accent1) !important;
    box-shadow: 0 0 0 3px rgba(108,99,255,0.15) !important;
    outline: none !important;
}
[data-testid="stTextInput"] label {
    color: var(--muted) !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
}

/* ── Primary button ── */
[data-testid="stButton"] > button {
    background: linear-gradient(135deg, var(--accent1), #9b59b6) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    padding: 0.65rem 2rem !important;
    letter-spacing: 0.05em !important;
    cursor: pointer !important;
    transition: opacity 0.2s ease, transform 0.15s ease !important;
}
[data-testid="stButton"] > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}

/* ── Step cards ── */
.step-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.25rem 1.5rem;
    margin-bottom: 1rem;
    position: relative;
    transition: border-color 0.3s ease, box-shadow 0.3s ease;
}
.step-card.active {
    border-color: var(--accent1);
    box-shadow: 0 0 24px var(--card-glow);
}
.step-card.done {
    border-color: var(--accent3);
    box-shadow: 0 0 16px rgba(67,233,123,0.08);
}
.step-badge {
    display: inline-block;
    font-family: 'Syne', sans-serif;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 3px 10px;
    border-radius: 20px;
    margin-bottom: 0.5rem;
}
.badge-pending  { background: rgba(107,107,138,0.15); color: var(--muted); }
.badge-active   { background: rgba(108,99,255,0.18);  color: var(--accent1); }
.badge-done     { background: rgba(67,233,123,0.15);  color: var(--accent3); }
.step-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1rem;
    margin: 0 0 0.25rem;
}
.step-desc {
    font-size: 0.78rem;
    color: var(--muted);
    margin: 0;
}

/* ── Output panels ── */
.output-panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.4rem 1.6rem;
    margin-top: 0.5rem;
}
.output-label {
    font-family: 'Syne', sans-serif;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--accent1);
    margin-bottom: 0.6rem;
}
.output-text {
    font-size: 0.82rem;
    color: #c8c8e0;
    line-height: 1.7;
    white-space: pre-wrap;
    word-break: break-word;
}

/* ── Divider ── */
.fancy-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--border), transparent);
    margin: 2rem 0;
}

/* ── Streamlit expander tweaks ── */
[data-testid="stExpander"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
}
[data-testid="stExpander"] summary {
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    color: var(--text) !important;
}

/* ── Spinner / progress ── */
[data-testid="stSpinner"] { color: var(--accent1) !important; }

/* ── Hide Streamlit branding ── */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ── Helpers ──────────────────────────────────────────────────────────────────
def step_card(number: int, title: str, desc: str, status: str = "pending"):
    badge_cls = f"badge-{status}"
    card_cls  = "active" if status == "active" else ("done" if status == "done" else "")
    label     = {"pending": "Waiting", "active": "Running…", "done": "✓ Done"}[status]
    st.markdown(f"""
    <div class="step-card {card_cls}">
        <span class="step-badge {badge_cls}">{label}</span>
        <p class="step-title">{number}. {title}</p>
        <p class="step-desc">{desc}</p>
    </div>
    """, unsafe_allow_html=True)


def output_block(label: str, content: str):
    st.markdown(f"""
    <div class="output-panel">
        <div class="output-label">{label}</div>
        <div class="output-text">{content}</div>
    </div>
    """, unsafe_allow_html=True)


# ── Header ───────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-title">ResearchMind</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Multi-Agent AI Research Pipeline</div>', unsafe_allow_html=True)

# ── Input row ────────────────────────────────────────────────────────────────
col_input, col_btn = st.columns([5, 1], vertical_alignment="bottom")
with col_input:
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Quantum computing breakthroughs in 2025",
        label_visibility="visible",
    )
with col_btn:
    run = st.button("Run →", use_container_width=True)

st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

# ── Pipeline execution ────────────────────────────────────────────────────────
STEPS = [
    ("Search Agent",  "Queries the web for recent, reliable information on the topic."),
    ("Reader Agent",  "Picks the most relevant URL and scrapes its full content."),
    ("Writer Chain",  "Synthesises search + scraped data into a structured report."),
    ("Critic Chain",  "Reviews the draft report and returns detailed feedback."),
]

if run:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
        st.stop()

    # ── Status placeholders ──────────────────────────────────────────────────
    status_cols = st.columns(2)
    step_slots  = []
    for i, (title, desc) in enumerate(STEPS):
        with status_cols[i % 2]:
            step_slots.append(st.empty())

    def render_steps(current: int):
        for i, (title, desc) in enumerate(STEPS):
            if i < current:
                s = "done"
            elif i == current:
                s = "active"
            else:
                s = "pending"
            with step_slots[i]:
                step_card(i + 1, title, desc, status=s)

    render_steps(0)

    # ── Run pipeline step-by-step ────────────────────────────────────────────
    progress_bar = st.progress(0, text="Initialising pipeline…")

    # We monkey-patch pipeline by running it and streaming intermediate
    # state via a custom approach: run each agent separately here so we
    # can update the UI incrementally.
    from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

    state = {}

    # STEP 1 – Search
    render_steps(0)
    progress_bar.progress(5, text="Step 1 / 4 — Search Agent scanning the web…")
    with st.spinner(""):
        sa = build_search_agent()
        sr = sa.invoke({"messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]})
        state["search_results"] = sr["messages"][-1].content
    render_steps(1)
    progress_bar.progress(28, text="Step 2 / 4 — Reader Agent scraping top resources…")

    # STEP 2 – Reader
    with st.spinner(""):
        ra = build_reader_agent()
        rr = ra.invoke({"messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
        )]})
        state["scraped_content"] = rr["messages"][-1].content
    render_steps(2)
    progress_bar.progress(55, text="Step 3 / 4 — Writer drafting the report…")

    # STEP 3 – Writer
    research_combined = (
        f"SEARCH RESULTS:\n{state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
    )
    with st.spinner(""):
        state["report"] = writer_chain.invoke({"topic": topic, "research": research_combined})
    render_steps(3)
    progress_bar.progress(80, text="Step 4 / 4 — Critic reviewing the report…")

    # STEP 4 – Critic
    with st.spinner(""):
        state["feedback"] = critic_chain.invoke({"report": state["report"]})
    render_steps(4)
    progress_bar.progress(100, text="Pipeline complete ✓")
    time.sleep(0.4)
    progress_bar.empty()

    # ── Results ──────────────────────────────────────────────────────────────
    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div style="font-family:Syne,sans-serif;font-size:1.35rem;font-weight:800;margin-bottom:1.2rem;">Results</div>', unsafe_allow_html=True)

    tab_report, tab_feedback, tab_raw = st.tabs(["📄 Final Report", "🔍 Critic Feedback", "🗃️ Raw Data"])

    with tab_report:
        report_text = state["report"].content if hasattr(state["report"], "content") else str(state["report"])
        output_block("Generated Report", report_text)

    with tab_feedback:
        feedback_text = state["feedback"].content if hasattr(state["feedback"], "content") else str(state["feedback"])
        output_block("Critic Analysis", feedback_text)

    with tab_raw:
        with st.expander("Search Results"):
            st.code(state["search_results"], language=None)
        with st.expander("Scraped Content"):
            st.code(state["scraped_content"], language=None)

else:
    # ── Idle state: show all steps as pending ────────────────────────────────
    cols = st.columns(2)
    for i, (title, desc) in enumerate(STEPS):
        with cols[i % 2]:
            step_card(i + 1, title, desc, "pending")

    st.markdown("""
    <div style="text-align:center;margin-top:2.5rem;color:#6b6b8a;font-size:0.78rem;letter-spacing:0.08em;">
        Enter a topic above and hit <strong style="color:#6c63ff">Run →</strong> to start the pipeline.
    </div>
    """, unsafe_allow_html=True)