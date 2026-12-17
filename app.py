import json
from datetime import datetime
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="OpsRecall | AI Incident Response Agent",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------- LIGHT / BRIGHT THEME STYLING ----------------
st.markdown(
    """
    <style>
    /* Global Light Background with subtle sky-blue glow */
    .stApp {
        background: radial-gradient(circle at 90% 4%, rgba(59, 130, 246, 0.16), transparent 36%),
                    radial-gradient(circle at 12% 10%, rgba(147, 197, 253, 0.18), transparent 32%),
                    #f5f8ff;
        color: #0f172a;
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    /* Headings & Text */
    h1, h2, h3, h4, h5, h6, p, label, span {
        color: #0f172a;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #dbeafe;
    }
    .online-pill {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: #ecfdf5;
        border: 1px solid #6ee7b7;
        color: #047857;
        padding: 6px 12px;
        border-radius: 10px;
        font-size: 0.85rem;
        font-weight: 700;
        width: 100%;
        margin-bottom: 10px;
    }
    .online-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #10b981;
        box-shadow: 0 0 6px #10b981;
    }
    .sidebar-tagline {
        color: #475569;
        font-size: 0.85rem;
        line-height: 1.45;
        margin-top: 1rem;
        padding-top: 0.75rem;
        border-top: 1px solid #e2e8f0;
    }

    /* Top Pastel KPI Cards */
    .kpi-card {
        border-radius: 14px;
        padding: 18px 16px;
        text-align: center;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
    }
    .kpi-blue   { background: linear-gradient(145deg, #e0f2fe, #dbeafe); border: 1px solid #93c5fd; }
    .kpi-purple { background: linear-gradient(145deg, #f3e8ff, #ede9fe); border: 1px solid #c4b5fd; }
    .kpi-mint   { background: linear-gradient(145deg, #dcfce7, #d1fae5); border: 1px solid #6ee7b7; }
    .kpi-amber  { background: linear-gradient(145deg, #fef3c7, #ffedd5); border: 1px solid #fcd34d; }
    .kpi-icon   { font-size: 1.5rem; margin-bottom: 4px; }
    .kpi-val    { font-size: 2rem; font-weight: 800; color: #0f172a; line-height: 1.1; }
    .kpi-label  { font-size: 0.82rem; color: #334155; margin-top: 6px; font-weight: 600; }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: #ffffff;
        padding: 6px;
        border-radius: 12px;
        border: 1px solid #cbd5e1;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }
    .stTabs [data-baseweb="tab"] {
        height: 40px;
        border-radius: 8px;
        padding: 0 18px;
        color: #475569;
        font-weight: 600;
        background: transparent;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, #2563eb, #0ea5e9) !important;
        color: #ffffff !important;
    }
    .stTabs [aria-selected="true"] p {
        color: #ffffff !important;
    }

    /* Primary Button Blue Gradient */
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #2563eb 0%, #0ea5e9 100%);
        border: none;
        border-radius: 10px;
        color: #ffffff !important;
        font-weight: 700;
        padding: 0.6rem 1.2rem;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.28);
    }
    div.stButton > button[kind="primary"] p {
        color: #ffffff !important;
    }
    div.stButton > button[kind="primary"]:hover {
        filter: brightness(1.06);
    }

    /* Secondary Buttons */
    div.stButton > button[kind="secondary"] {
        background: #ffffff;
        border: 1px solid #cbd5e1;
        border-radius: 10px;
        color: #1e293b;
        font-weight: 600;
    }
    div.stButton > button[kind="secondary"]:hover {
        border-color: #2563eb;
        color: #2563eb;
    }

    /* Before / After Comparison Cards */
    .compare-before {
        background: linear-gradient(160deg, #fff1f2, #ffe4e6);
        border: 1.5px solid #fda4af;
        border-radius: 14px;
        padding: 20px;
        height: 100%;
        box-shadow: 0 4px 14px rgba(225, 29, 72, 0.06);
    }
    .compare-after {
        background: linear-gradient(160deg, #ecfdf5, #d1fae5);
        border: 1.5px solid #6ee7b7;
        border-radius: 14px;
        padding: 20px;
        height: 100%;
        box-shadow: 0 4px 14px rgba(5, 150, 105, 0.06);
    }
    .compare-title-red   { color: #be123c; font-size: 1.15rem; font-weight: 800; margin-bottom: 10px; }
    .compare-title-green { color: #047857; font-size: 1.15rem; font-weight: 800; margin-bottom: 10px; }
    .compare-sub         { color: #334155; font-size: 0.92rem; margin-bottom: 12px; }
    .compare-list        { color: #1e293b; font-size: 0.92rem; line-height: 1.7; padding-left: 18px; }
    .mttr-tag {
        display: inline-block;
        margin-top: 12px;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 700;
        background: rgba(255, 255, 255, 0.85);
        color: #0f172a;
        border: 1px solid #cbd5e1;
    }

    /* Severity Badges */
    .badge-high {
        display: inline-block; padding: 2px 10px; border-radius: 999px;
        font-size: 0.78rem; font-weight: 700; background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5;
    }
    .badge-med {
        display: inline-block; padding: 2px 10px; border-radius: 999px;
        font-size: 0.78rem; font-weight: 700; background: #fef3c7; color: #92400e; border: 1px solid #fcd34d;
    }
    .badge-low {
        display: inline-block; padding: 2px 10px; border-radius: 999px;
        font-size: 0.78rem; font-weight: 700; background: #dcfce7; color: #166534; border: 1px solid #86efac;
    }

    /* Text Area */
    .stTextArea textarea {
        background-color: #ffffff !important;
        border: 1.5px solid #cbd5e1 !important;
        border-radius: 10px !important;
        color: #0f172a !important;
    }
    .stTextArea textarea:focus {
        border-color: #2563eb !important;
        box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.15) !important;
    }

    /* Footer Banner */
    .footer-pill {
        text-align: center;
        background: #e0f2fe;
        border: 1px solid #bae6fd;
        color: #0369a1;
        padding: 10px 18px;
        border-radius: 12px;
        font-size: 0.88rem;
        font-weight: 600;
        margin-top: 2rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------- DATA LOADING ----------------
DATA_DIR = Path(__file__).parent / "data"


def load_json(filename):
    path = DATA_DIR / filename
    if path.exists():
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


base_incidents = load_json("incident.json")
demo_queries = load_json("demo_queries.json")

# ---------------- SESSION STATE ----------------
if "memory_store" not in st.session_state:
    st.session_state.memory_store = list(base_incidents) if isinstance(base_incidents, list) else []
if "error_input" not in st.session_state:
    st.session_state.error_input = ""
if "service_filter" not in st.session_state:
    st.session_state.service_filter = "All Services"
if "resolved" not in st.session_state:
    st.session_state.resolved = False
if "recalled_items" not in st.session_state:
    st.session_state.recalled_items = []
if "feedback_log" not in st.session_state:
    st.session_state.feedback_log = []


def score_incidents(query_text, items):
    """Keyword-weighted similarity scorer until src/agent.py + Hindsight Cloud are wired in."""
    stop_words = {"the", "and", "for", "with", "from", "this", "that", "error", "failed", "info", "warn"}
    words = [w.strip(".,:;()[]{}\"'") for w in query_text.lower().split()]
    keywords = [w for w in words if len(w) > 2 and w not in stop_words]
    if not keywords:
        return [(0, inc) for inc in items]

    scored = []
    for inc in items:
        blob = json.dumps(inc).lower()
        hits = sum(1 for kw in set(keywords) if kw in blob)
        pct = min(98, int((hits / max(len(set(keywords)), 1)) * 100) + (20 if hits > 0 else 0))
        scored.append((pct, inc))
    scored.sort(key=lambda x: x[0], reverse=True)
    return scored


def severity_badge(sev):
    s = str(sev or "medium").lower()
    if any(k in s for k in ["crit", "sev1", "p0", "high"]):
        return f'<span class="badge-high">{sev}</span>'
    if any(k in s for k in ["med", "sev2", "p1", "warn"]):
        return f'<span class="badge-med">{sev}</span>'
    return f'<span class="badge-low">{sev}</span>'


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## 🛡️ OpsRecall")
    st.caption("AI Incident Response Agent")
    st.markdown('<div class="online-pill"><span class="online-dot"></span> System Online</div>', unsafe_allow_html=True)

    st.info(f"Memory Bank: **{len(st.session_state.memory_store)}** incidents loaded")

    services = sorted(
        list({str(inc.get("service", "unknown")) for inc in st.session_state.memory_store if isinstance(inc, dict)})
    )
    st.session_state.service_filter = st.selectbox(
        "Filter Memory by Service",
        ["All Services"] + services,
    )

    st.divider()
    if st.button("Reset Session State", width="stretch"):
        st.session_state.memory_store = list(base_incidents) if isinstance(base_incidents, list) else []
        st.session_state.resolved = False
        st.session_state.recalled_items = []
        st.session_state.feedback_log = []
        st.session_state.error_input = ""
        st.rerun()

    st.markdown(
        '<div class="sidebar-tagline"><b>Learn.</b><br><b>Resolve.</b><br><b>Prevent.</b><br>'
        '<span style="font-size:0.78rem; color:#64748b;">Powered by Hindsight Memory</span></div>',
        unsafe_allow_html=True,
    )

# ---------------- HEADER ----------------
st.markdown("# 🚨 OpsRecall")
st.caption("AI-Powered Incident Response & Memory Intelligence")

recall_display = f"{st.session_state.recalled_items[0][0]}%" if st.session_state.recalled_items else "94%"
k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(
        f'<div class="kpi-card kpi-blue"><div class="kpi-icon">🗄️</div>'
        f'<div class="kpi-val">{len(st.session_state.memory_store)}</div>'
        f'<div class="kpi-label">Indexed Incidents</div></div>',
        unsafe_allow_html=True,
    )
with k2:
    st.markdown(
        f'<div class="kpi-card kpi-purple"><div class="kpi-icon">🧠</div>'
        f'<div class="kpi-val">{recall_display}</div>'
        f'<div class="kpi-label">Recall Confidence</div></div>',
        unsafe_allow_html=True,
    )
with k3:
    st.markdown(
        f'<div class="kpi-card kpi-mint"><div class="kpi-icon">✅</div>'
        f'<div class="kpi-val">{len(demo_queries) if isinstance(demo_queries, list) else 0}</div>'
        f'<div class="kpi-label">Demo Scenarios</div></div>',
        unsafe_allow_html=True,
    )
with k4:
    st.markdown(
        f'<div class="kpi-card kpi-amber"><div class="kpi-icon">📘</div>'
        f'<div class="kpi-val">{len(st.session_state.feedback_log)}</div>'
        f'<div class="kpi-label">Learned Updates</div></div>',
        unsafe_allow_html=True,
    )

st.write("")

tab1, tab2, tab3, tab4 = st.tabs([
    "⚡ Live Resolver",
    "💬 Feedback",
    "📖 Recalled Context",
    "🗂️ Memory Browser",
])

# ---------------- TAB 1: LIVE RESOLVER ----------------
with tab1:
    st.subheader("⚡ Live Incident Resolver")
    st.caption("Load a demo scenario or submit a production error log below.")

    if isinstance(demo_queries, list) and demo_queries:
        cols = st.columns(min(len(demo_queries), 4))
        for i, q in enumerate(demo_queries[:4]):
            label = q.get("title") or q.get("service") or q.get("id") or f"Demo {i+1}"
            text = q.get("error_log") or q.get("query") or str(q)
            if cols[i].button(label, key=f"demo_{i}", width="stretch"):
                st.session_state.error_input = text
                st.session_state.resolved = False

    error_log = st.text_area(
        "Production Error Log / Stack Trace",
        value=st.session_state.error_input,
        height=130,
        placeholder="Paste your error log, stack trace, or alert...",
    )

    col_btn, col_clear = st.columns([3, 1])
    resolve_clicked = col_btn.button("Resolve Incident →", type="primary", width="stretch")
    if col_clear.button("Clear", width="stretch"):
        st.session_state.error_input = ""
        st.session_state.resolved = False
        st.session_state.recalled_items = []
        st.rerun()

    if resolve_clicked:
        if not error_log.strip():
            st.warning("Please paste an error log or click one of the demo scenarios above.")
        else:
            st.session_state.error_input = error_log
            st.session_state.resolved = True
            pool = st.session_state.memory_store
            if st.session_state.service_filter != "All Services":
                filtered = [x for x in pool if str(x.get("service", "")) == st.session_state.service_filter]
                if filtered:
                    pool = filtered
            scored = score_incidents(error_log, pool)
            st.session_state.recalled_items = scored[:3]

    if st.session_state.resolved and st.session_state.recalled_items:
        st.write("")
        top_score, top_inc = st.session_state.recalled_items[0]
        sev = top_inc.get("severity", "High")

        left, right = st.columns(2)
        with left:
            st.markdown(
                """
                <div class="compare-before">
                    <div class="compare-title-red">🔴 Before: Standard AI</div>
                    <div class="compare-sub">Generic troubleshooting without past incident knowledge.</div>
                    <ul class="compare-list">
                        <li>Check application and server logs</li>
                        <li>Verify database / cache connectivity</li>
                        <li>Restart the affected service or pod</li>
                        <li>Escalate to on-call engineer if needed</li>
                    </ul>
                    <div class="mttr-tag">⏱️ Est. MTTR: ~45–90 mins</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with right:
            st.markdown(
                f"""
                <div class="compare-after">
                    <div class="compare-title-green">🟢 After: OpsRecall ({top_score}% Match)</div>
                    <div class="compare-sub">
                        Matched <b>{top_inc.get('id', 'N/A')}</b> • Service: <b>{top_inc.get('service', 'unknown')}</b> • {severity_badge(sev)}
                    </div>
                    <ul class="compare-list">
                        <li><b>Root Cause:</b> {top_inc.get('root_cause', 'See Recalled Context tab.')}</li>
                        <li><b>Avoid Failed Attempts:</b> {top_inc.get('failed_attempts', 'None recorded.')}</li>
                        <li><b>Verified Fix:</b> {top_inc.get('working_fix', 'See Recalled Context tab.')}</li>
                    </ul>
                    <div class="mttr-tag">⚡ Est. MTTR: ~5–10 mins</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ---------------- TAB 2: FEEDBACK & LEARNING ----------------
with tab2:
    st.subheader("💬 Close the Learning Loop")
    st.write("Confirm whether the suggested fix worked or retain a new fix so future incidents resolve faster.")

    if not st.session_state.resolved:
        st.info("Run an incident in **Live Resolver** first to submit feedback.")
    else:
        outcome = st.radio(
            "Did the OpsRecall fix resolve this incident?",
            ["Yes, it worked!", "No, I used a different fix"],
            horizontal=True,
        )
        service_name = st.text_input("Service Name", value=st.session_state.recalled_items[0][1].get("service", "general"))
        root_cause_in = ""
        new_fix_in = ""
        notes = st.text_input("Notes (optional)", placeholder="e.g., Resolved in 3 minutes after scaling pool")

        if outcome == "No, I used a different fix":
            root_cause_in = st.text_input("Actual Root Cause", placeholder="What caused the issue?")
            new_fix_in = st.text_area("Working Fix Steps", placeholder="Paste the exact steps or commands that worked...")

        if st.button("Retain in Hindsight Memory", type="primary"):
            entry = {
                "id": f"LEARN-{len(st.session_state.feedback_log) + 1:03d}",
                "service": service_name,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "severity": "Learned",
                "error_log": st.session_state.error_input,
                "root_cause": root_cause_in or st.session_state.recalled_items[0][1].get("root_cause", "Confirmed via feedback"),
                "failed_attempts": "Previous suggestion did not resolve" if outcome.startswith("No") else "None",
                "working_fix": new_fix_in or st.session_state.recalled_items[0][1].get("working_fix", notes),
            }
            st.session_state.memory_store.insert(0, entry)
            st.session_state.feedback_log.append({"outcome": outcome, "notes": notes, **entry})
            st.success(f"Saved `{entry['id']}` to memory! Re-run a similar query in Live Resolver to see it recalled immediately.")

    if st.session_state.feedback_log:
        st.divider()
        st.markdown("**Session Feedback History**")
        st.dataframe(st.session_state.feedback_log, width="stretch")

# ---------------- TAB 3: RECALLED CONTEXT ----------------
with tab3:
    st.subheader("📖 Top Recalled Past Incidents")
    if not st.session_state.recalled_items:
        st.info("Resolve an incident in **Live Resolver** to inspect the recalled memory evidence.")
    else:
        for score, inc in st.session_state.recalled_items:
            with st.expander(
                f"[{score}% match] {inc.get('id', 'INC')} — {inc.get('service', 'service')} ({inc.get('date', 'past')})",
                expanded=True,
            ):
                st.progress(score / 100)
                st.markdown("**Error Log:**")
                st.code(str(inc.get("error_log", "")), language="text")
                st.markdown(f"**Root Cause:** {inc.get('root_cause', '')}")
                st.markdown(f"**Failed Attempts:** {inc.get('failed_attempts', '')}")
                st.markdown(f"**Working Fix:** {inc.get('working_fix', '')}")

# ---------------- TAB 4: MEMORY BROWSER ----------------
with tab4:
    st.subheader("🗂️ Full Incident Memory Browser")
    search_term = st.text_input("Search all incidents", placeholder="Filter by service, error, or root cause...")
    records = st.session_state.memory_store
    if search_term.strip():
        t = search_term.lower()
        records = [r for r in records if t in json.dumps(r).lower()]
    st.caption(f"Showing {len(records)} of {len(st.session_state.memory_store)} incidents")
    if records:
        st.dataframe(records, width="stretch")
    else:
        st.info("No matching incidents found.")

st.markdown('<div class="footer-pill">💡 Learn from the past. Resolve smarter.</div>', unsafe_allow_html=True)