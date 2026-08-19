import streamlit as st
from agent import build_agent, ask

st.set_page_config(
    page_title="ResearchMate AI",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Styling ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #050505;
    --panel: #0b0b0d;
    --panel2: #101012;
    --line: #242428;
    --red: #ff1f3d;
    --red2: #b8001f;
    --text: #f5f5f5;
    --muted: #85858f;
}

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 50% -10%, rgba(255,31,61,.14), transparent 30%),
        radial-gradient(circle at 100% 50%, rgba(255,31,61,.045), transparent 28%),
        #050505;
    color: var(--text);
}

/* subtle AI scan grid */
.stApp:before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    opacity: .18;
    background-image:
        linear-gradient(rgba(255,255,255,.025) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,.025) 1px, transparent 1px);
    background-size: 42px 42px;
    mask-image: linear-gradient(to bottom, black, transparent 85%);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #080809;
    border-right: 1px solid #1c1c20;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.4rem;
}

.sidebar-logo {
    display:flex;
    align-items:center;
    gap:11px;
    padding: 4px 4px 18px;
}

.logo-orb {
    width:36px;
    height:36px;
    border-radius:10px;
    background: #0d0d0f;
    border:1px solid rgba(255,31,61,.7);
    box-shadow: 0 0 22px rgba(255,31,61,.22), inset 0 0 16px rgba(255,31,61,.08);
    display:flex;
    align-items:center;
    justify-content:center;
    color:#ff1f3d;
    font-family:'JetBrains Mono';
    font-weight:700;
}

.sidebar-title {
    font-weight:700;
    letter-spacing:-.3px;
}

.sidebar-sub {
    color:#6e6e77;
    font-size:11px;
    font-family:'JetBrains Mono';
}

/* Hero */
.hero {
    position:relative;
    overflow:hidden;
    padding: 30px 32px;
    border-radius: 20px;
    background:
        linear-gradient(135deg, rgba(255,31,61,.13), transparent 42%),
        linear-gradient(135deg, #0d0d0f, #09090a);
    border:1px solid #28282d;
    box-shadow: 0 20px 65px rgba(0,0,0,.55);
    margin-bottom:22px;
}

.hero:after {
    content:"";
    position:absolute;
    width:220px;
    height:220px;
    right:-70px;
    top:-100px;
    border:1px solid rgba(255,31,61,.28);
    border-radius:50%;
    box-shadow:0 0 0 24px rgba(255,31,61,.025), 0 0 0 48px rgba(255,31,61,.018);
}

.hero h1 {
    margin:0;
    font-size:36px;
    font-weight:700;
    letter-spacing:-1.5px;
}

.hero h1 span { color:var(--red); }

.hero p {
    margin:9px 0 0;
    color:#9999a2;
    font-size:14px;
}

.status-line {
    display:flex;
    align-items:center;
    gap:8px;
    margin-top:16px;
    font-family:'JetBrains Mono';
    font-size:11px;
    color:#9a9aa3;
}

.status-dot {
    width:7px;
    height:7px;
    border-radius:50%;
    background:#ff1f3d;
    box-shadow:0 0 12px #ff1f3d;
}

/* Cards */
.feature-card {
    position:relative;
    padding:18px;
    border:1px solid #242428;
    border-radius:16px;
    background:linear-gradient(145deg,#0d0d0f,#09090a);
    min-height:125px;
    box-shadow:0 12px 30px rgba(0,0,0,.25);
    transition:.2s ease;
}

.feature-card:hover {
    transform:translateY(-2px);
    border-color:rgba(255,31,61,.55);
    box-shadow:0 0 25px rgba(255,31,61,.08);
}

.feature-icon {
    color:var(--red);
    font-family:'JetBrains Mono';
    font-size:13px;
    margin-bottom:10px;
}

.feature-card b { font-size:14px; }
.feature-card p {
    color:#707079;
    font-size:12px;
    line-height:1.55;
}

/* Chat */
div[data-testid="stChatMessage"] {
    border:1px solid #202024;
    border-radius:16px;
    background:rgba(11,11,13,.86);
    box-shadow:0 8px 30px rgba(0,0,0,.22);
    margin-bottom:10px;
}

div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
    border-left:2px solid var(--red);
}

[data-testid="stChatInput"] {
    background:#0b0b0d !important;
    border:1px solid #2b2b30 !important;
    border-radius:16px !important;
    box-shadow:0 0 30px rgba(255,31,61,.05);
}

[data-testid="stChatInput"]:focus-within {
    border-color:rgba(255,31,61,.65) !important;
    box-shadow:0 0 25px rgba(255,31,61,.12) !important;
}

textarea {
    color:#f5f5f5 !important;
}

/* Buttons */
.stButton > button {
    background:#0d0d0f;
    color:#e8e8ea;
    border:1px solid #2a2a2e;
    border-radius:10px;
    transition:.2s;
}

.stButton > button:hover {
    color:#fff;
    border-color:var(--red);
    box-shadow:0 0 18px rgba(255,31,61,.12);
}

/* Code/model panel */
code, pre {
    font-family:'JetBrains Mono', monospace !important;
}

[data-testid="stSidebar"] code {
    background:#050505;
    border:1px solid #222227;
    color:#ff5369;
}

/* headings */
h2, h3 {
    letter-spacing:-.5px;
}

/* robotic telemetry */
.telemetry {
    margin-top:18px;
    padding:12px 14px;
    border:1px solid #1f1f23;
    background:#08080a;
    border-radius:10px;
    font-family:'JetBrains Mono';
    font-size:10px;
    color:#65656d;
}

.telemetry b { color:#ff334d; }

/* footer */
.small-muted {
    color:#55555d;
    font-family:'JetBrains Mono';
    font-size:10px;
}
</style>
""", unsafe_allow_html=True)

# ---------- State ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent" not in st.session_state:
    st.session_state.agent = None

if "agent_ready" not in st.session_state:
    st.session_state.agent_ready = False

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("""
<div class="sidebar-logo">
    <div class="logo-orb">R</div>
    <div>
        <div class="sidebar-title">RESEARCHMATE</div>
        <div class="sidebar-sub">AI RESEARCH CORE v1.0</div>
    </div>
</div>
""", unsafe_allow_html=True)
    st.markdown('<div class="telemetry"><b>● ONLINE</b><br>LOCAL INFERENCE ACTIVE<br>MEMORY BUFFER READY</div>', unsafe_allow_html=True)

    st.divider()

    st.markdown("### SYSTEM MODULES")
    st.markdown(
        "• 💬 Natural conversation & greetings  \n"
        "• 📚 Wikipedia research  \n"
        "• 🧪 Arxiv academic papers  \n"
        "• 💻 DSA & coding research  \n"
        "• 🧠 Conversation memory"
    )

    st.divider()

    if st.button("🗑️ New conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("### MODEL CORE")
    st.code("llama3.1", language="text")
    st.caption("Local AI powered by Ollama")

    st.divider()
    st.markdown(
        '<span class="small-muted">Privacy-friendly local inference • Built with LangChain</span>',
        unsafe_allow_html=True,
    )

# ---------- Header ----------
st.markdown("""
<div class="hero">
    <h1>Research<span>Mate</span> <span style="font-size:15px;color:#777">/ AI CORE</span></h1>
    <p>Intelligent research. Natural conversation. Local inference.</p>
    <div class="status-line">
        <span class="status-dot"></span>
        SYSTEM ONLINE &nbsp;•&nbsp; OLLAMA / LLAMA3.1 &nbsp;•&nbsp; RESEARCH ENGINE READY
    </div>
</div>
""", unsafe_allow_html=True)

# ---------- Welcome cards ----------
if not st.session_state.messages:
    st.markdown("### What can I help you with?")
    cols = st.columns(4)

    cards = [
        ("01", "RESEARCH CORE", "Explore topics and build clear answers from trusted knowledge."),
        ("02", "CODE ENGINE", "DSA, algorithms, debugging and programming explanations."),
        ("03", "PAPER SCANNER", "Search and explain academic research through Arxiv."),
        ("04", "CHAT CORE", "Natural greetings, follow-ups, brainstorming and everyday questions."),
    ]

    for col, (num, title, desc) in zip(cols, cards):
        with col:
            st.markdown(
                f'<div class="feature-card"><div class="feature-icon">[{num}]</div>'
                f'<b>{title}</b><p>{desc}</p></div>',
                unsafe_allow_html=True,
            )

        st.markdown("<br>", unsafe_allow_html=True)

# ---------- Conversation ----------
for message in st.session_state.messages:
    if message["role"] in ("user", "assistant"):
        with st.chat_message(
            "user" if message["role"] == "user" else "assistant",
            avatar="🧑" if message["role"] == "user" else "🔎",
        ):
            st.markdown(message["content"])

# ---------- Input ----------
question = st.chat_input("Ask ResearchMate anything...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("user", avatar="🧑"):
        st.markdown(question)

    with st.chat_message("assistant", avatar="🔎"):
        if st.session_state.agent is None:
            with st.status("Warming up ResearchMate...", expanded=False) as status:
                try:
                    st.session_state.agent = build_agent(
                        progress_callback=lambda x: status.update(label=x)
                    )
                    st.session_state.agent_ready = True
                    status.update(label="ResearchMate is ready", state="complete")
                except Exception as exc:
                    status.update(label="Could not start ResearchMate", state="error")
                    st.error(f"{exc}")
                    st.stop()

        try:
            # The visible history is kept separately from the LangChain message history.
            # Build a compact internal history on first use.
            if "lc_messages" not in st.session_state:
                st.session_state.lc_messages = []

            answer = ask(
                st.session_state.agent,
                st.session_state.lc_messages,
                question,
            )

            st.markdown(answer)
            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )

        except Exception as exc:
            st.error(f"Something went wrong: {exc}")

# ---------- Footer ----------
st.markdown(
    '<div style="text-align:center;color:#4e4e56;font-family:JetBrains Mono;font-size:10px;margin-top:35px;">RESEARCHMATE AI // LOCAL INTELLIGENCE CORE // VERIFY CRITICAL INFORMATION</div>',
    unsafe_allow_html=True,
)
