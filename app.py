import streamlit as st
from groq import Groq
import base64
import os


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Varzhh AI Interview Assistant",
    page_icon="🤖",
    layout="wide"
)

# ==========================================
# HANGING SWING CHARACTER
# ==========================================

def get_base64_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

if os.path.exists("spiderman.png"):

    img64 = get_base64_image("spiderman.png")

    st.markdown(f"""
<div class="hanger">
<div class="swinger" tabindex="0">
<div class="hang-thread"></div>
<img class="hang-img" src="data:image/png;base64,{img64}">
</div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# PREMIUM UI - BURGUNDY GOLD THEME
# ==========================================

st.markdown("""
<style>

/* =================================
   COLOUR VARIABLES
================================= */

:root {
    --gold: #D6A84B;
    --burgundy: #3B1722;
    --cream: #F5EADF;
    --light-card: #FFF8F0;
    --dark-card: #291D20;
    --border: #D6A84B;
    --black: #000000;
    --bold_charcoal: #171717;
}

/* =================================
   MAIN CONTENT
================================= */

.block-container {
    padding-top: 2.5rem !important;
    padding-bottom: 3rem !important;
    max-width: 1400px !important;
}

/* =================================
   GOLD TEXT WITH BLACK OUTLINE
================================= */

h1, h2, h3, h4 {
    color: #D6A84B !important;
    -webkit-text-stroke: 0.5px #000000 !important;
    text-shadow: 1px 1px 1px rgba(0,0,0,0.5) !important;
    font-family: Georgia, serif !important;
    font-weight: 900 !important;
}

/* MAIN TITLE */
h1 {
    font-size: 2.8rem !important;
}

/* =================================
   CAPTION
================================= */

.stCaption {
    color: #9B7950 !important;
}

/* =================================
   SIDEBAR
================================= */

[data-testid="stSidebar"] {
    background-color: #3B1722 !important;
    border-right: 1px solid #D6A84B !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h4 {
    color: #D6A84B !important;
    -webkit-text-stroke: 0.4px #000000 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stMarkdown {
    color: #F5EADF !important;
}

/* Sidebar bold text */
[data-testid="stSidebar"] strong {
    color: #D6A84B !important;
    -webkit-text-stroke: 0.3px #000000;
}

/* Sidebar Expanders */
[data-testid="stSidebar"] [data-testid="stExpander"] {
    background-color: #45252A !important;
    border: 1px solid #98734B !important;
    border-radius: 14px !important;
}

[data-testid="stSidebar"] h1 {
    font-size: 1.65rem !important;
}
/* =================================
   MAIN TEXT
================================= */

html[data-theme="light"] .stApp p,
html[data-theme="light"] .stApp li {
    color: #3B1722;
}

html[data-theme="dark"] .stApp p,
html[data-theme="dark"] .stApp li {
    color: #F5EADF;
}

/* =================================
   GOLD LABELS WITH BLACK OUTLINE
================================= */

.stSelectbox label,
.stTextInput label,
.stTextArea label {
    color: #D6A84B !important;
    -webkit-text-stroke: 0.35px #000000 !important;
    font-weight: 800 !important;
    text-shadow: 0.5px 0.5px 1px rgba(0,0,0,0.4);
}

.stRadio label {
    color: #171717 !important;
    -webkit-text-stroke: 0.35px #000000 !important;
    font-weight: 800 !important;
    text-shadow: 0.5px 0.5px 1px rgba(0,0,0,0.4);
}

/* =================================
   DROPDOWN
================================= */

.stSelectbox div[data-baseweb="select"] > div {
    background-color: #FFF8F0 !important;
    border: 1px solid #C9A46A !important;
    border-radius: 10px !important;
}

.stSelectbox div[data-baseweb="select"] span {
    color: #3B1722 !important;
    font-weight: 600 !important;
}

/* Dropdown options */
[data-baseweb="popover"] {
    background-color: #FFF8F0 !important;
}

[data-baseweb="menu"] {
    background-color: #FFF8F0 !important;
}

[data-baseweb="menu"] * {
    color: #3B1722 !important;
}

/* =================================
   AI MODEL SELECTION
================================= */

[data-testid="stRadio"] {
    background-color: #FFF8F0 !important;
    border: 1px solid #D6A84B !important;
    border-radius: 15px !important;
    padding: 15px !important;
}

/* Model option text */
[data-testid="stRadio"] label p {
    color: #171717 !important;
    -webkit-text-stroke: 0.4px #000000 !important;
    font-weight: 800 !important;
    text-shadow: 0.5px 0.5px 1px rgba(0,0,0,0.5);
}

/* Radio accent */
[data-testid="stRadio"] input {
    accent-color: #D6A84B !important;
}


/* =================================
   PREMIUM CREATIVE BUTTONS
================================= */

.stButton > button {
    background: linear-gradient(
        135deg,
        #3B1722 0%,
        #572536 50%,
        #3B1722 100%
    ) !important;

    color: #F5EADF !important;

    border: 1.5px solid #D6A84B !important;
    border-radius: 14px !important;

    padding: 13px 26px !important;

    font-weight: 800 !important;
    letter-spacing: 0.5px !important;

    box-shadow:
        0 4px 12px rgba(59,23,34,0.25),
        inset 0 1px 2px rgba(255,255,255,0.12);

    transition: all 0.3s ease !important;
}

/* HOVER EFFECT */

.stButton > button:hover {
    background: linear-gradient(
        135deg,
        #D6A84B,
        #F5D58A,
        #D6A84B
    ) !important;

    color: #3B1722 !important;

    border: 1.5px solid #3B1722 !important;

    transform: translateY(-4px) scale(1.02);

    box-shadow:
        0 8px 22px rgba(214,168,75,0.35),
        0 0 12px rgba(214,168,75,0.25);
}

/* CLICK EFFECT */

.stButton > button:active {
    transform: scale(0.97);
}

/* FOCUS EFFECT */

.stButton > button:focus {
    outline: 2px solid #D6A84B !important;
    outline-offset: 3px !important;
}

/* =================================
   SUCCESS / ERROR MESSAGES
================================= */

[data-testid="stAlert"] {
    border-radius: 12px !important;
}

/* =================================
   GENERATED QUESTIONS
================================= */

[data-testid="stMarkdownContainer"] strong {
    color: #D6A84B !important;
    -webkit-text-stroke: 0.3px #000000;
}

/* =================================
   DIVIDERS
================================= */

hr {
    border-color: #D6A84B !important;
}

/* =================================
   TEXT INPUT
================================= */

.stTextInput input,
.stTextArea textarea {
    border: 1px solid #D6A84B !important;
    border-radius: 10px !important;
}

/* =================================
   RESPONSIVE
================================= */

@media (max-width: 768px) {
    h1 {
        font-size: 1.8rem !important;
    }

    .block-container {
        padding-top: 1.5rem !important;
    }
}

/* =====================================
   CHESS BOARD BACKGROUND
   Big squares + faded bottom
   (Auto light / dark mode)
===================================== */

/* Colour variables - LIGHT MODE (default) */
:root {
    --bg-base: #F5EADF;
    --bg-square: #E8DCCE;
    --square-tile: 240px;     /* 240px tile = 120px per square */
}

/* Colour variables - DARK MODE */
@media (prefers-color-scheme: dark) {
    :root {
        --bg-base: #211C18;
        --bg-square: #302923;
    }
}

/* Base colour */
.stApp {
    background-color: var(--bg-base) !important;
    isolation: isolate;
}

/* Chess squares layer (sits behind all content) */
.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    z-index: -1;
    pointer-events: none;

    background-image: conic-gradient(
        var(--bg-square) 25%,
        transparent 0 50%,
        var(--bg-square) 0 75%,
        transparent 0
    );
    background-size: var(--square-tile) var(--square-tile);

    /* Fade out towards the bottom */
    -webkit-mask-image: linear-gradient(to bottom, #000 0%, #000 35%, transparent 100%);
    mask-image: linear-gradient(to bottom, #000 0%, #000 35%, transparent 100%);
}

/* Inner containers transparent so the squares show through */
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
[data-testid="stHeader"] {
    background: transparent !important;
}
/* ===================================
   AI THINKING LOADER (Neural Orb)
=================================== */

.ai-loader {
    position: relative;
    width: 100%;
    height: 300px;
    margin: 20px 0;
    border-radius: 22px;
    overflow: hidden;
    background: radial-gradient(circle at center, #0B1F5C 0%, #071033 55%, #030617 100%);
    border: 1px solid rgba(120,160,255,0.35);
    box-shadow: 0 0 30px rgba(80,120,255,0.25);
}

/* ---------- ORB ---------- */
.ai-loader .orb {
    position: absolute;
    top: 46%;
    left: 50%;
    width: 150px;
    height: 150px;
    transform: translate(-50%, -50%);
}

.ai-loader .orb-glow {
    position: absolute;
    inset: -45px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(0,255,230,0.35) 0%, rgba(90,80,255,0.2) 45%, transparent 70%);
    animation: orbPulse 2.4s ease-in-out infinite;
}

.ai-loader .orb-core {
    position: absolute;
    top: 50%;
    left: 50%;
    width: 38px;
    height: 38px;
    transform: translate(-50%, -50%);
    border-radius: 50%;
    background: radial-gradient(circle, #FFFFFF 0%, #7CF3FF 40%, #2E7BFF 100%);
    box-shadow: 0 0 20px #7CF3FF, 0 0 45px #2E7BFF, 0 0 80px rgba(46,123,255,0.6);
    animation: orbPulse 1.6s ease-in-out infinite;
}

.ai-loader .ring {
    position: absolute;
    inset: 0;
    border-radius: 50%;
    border: 1.5px solid rgba(0,255,230,0.8);
    box-shadow: 0 0 10px rgba(0,255,230,0.5), inset 0 0 10px rgba(0,255,230,0.3);
    animation: ringSpin 5s linear infinite;
}

.ai-loader .ring::after {
    content: "";
    position: absolute;
    top: -4px;
    left: 50%;
    width: 8px;
    height: 8px;
    margin-left: -4px;
    border-radius: 50%;
    background: #FFFFFF;
    box-shadow: 0 0 10px #7CF3FF, 0 0 20px #00FFE6;
}

.ai-loader .r1 { --tilt: 0deg; }

.ai-loader .r2 {
    --tilt: 60deg;
    border-color: rgba(160,110,255,0.85);
    box-shadow: 0 0 10px rgba(160,110,255,0.6), inset 0 0 10px rgba(160,110,255,0.3);
    animation-duration: 7s;
}

.ai-loader .r3 {
    --tilt: 120deg;
    animation-duration: 9s;
}

.ai-loader .r4 {
    inset: -12px;
    border: 1.5px dotted rgba(160,110,255,0.8);
    box-shadow: none;
    animation: flatSpin 14s linear infinite;
}

.ai-loader .r4::after { display: none; }

@keyframes ringSpin {
    from { transform: rotateZ(var(--tilt)) rotateY(0deg); }
    to   { transform: rotateZ(var(--tilt)) rotateY(360deg); }
}

@keyframes flatSpin {
    from { transform: rotate(0deg); }
    to   { transform: rotate(360deg); }
}

@keyframes orbPulse {
    0%, 100% { transform: translate(-50%, -50%) scale(0.9); opacity: 0.8; }
    50%      { transform: translate(-50%, -50%) scale(1.12); opacity: 1; }
}

.ai-loader .orb-glow { transform: none; }

.ai-loader .orb-glow {
    animation: glowPulse 2.4s ease-in-out infinite;
}

@keyframes glowPulse {
    0%, 100% { transform: scale(0.9); opacity: 0.7; }
    50%      { transform: scale(1.1); opacity: 1; }
}

/* ---------- FLOWING WAVES ---------- */
.ai-loader .wave {
    position: absolute;
    top: 46%;
    width: 36%;
    height: 110px;
    transform: translateY(-50%);
}

.ai-loader .wave-left  { left: 0; }
.ai-loader .wave-right { right: 0; }

.ai-loader .wave span {
    position: absolute;
    left: 0;
    right: 0;
    height: 2px;
    border-radius: 2px;
    animation: waveMove 3.2s ease-in-out infinite;
}

.ai-loader .wave-left span {
    background: linear-gradient(90deg, transparent, #7C4DFF 40%, #4DA3FF 85%, transparent);
}

.ai-loader .wave-right span {
    background: linear-gradient(270deg, transparent, #7C4DFF 40%, #4DA3FF 85%, transparent);
}

.ai-loader .wave span:nth-child(1) { top: 10%; animation-delay: 0s; }
.ai-loader .wave span:nth-child(2) { top: 26%; animation-delay: 0.3s; }
.ai-loader .wave span:nth-child(3) { top: 42%; animation-delay: 0.6s; }
.ai-loader .wave span:nth-child(4) { top: 58%; animation-delay: 0.9s; }
.ai-loader .wave span:nth-child(5) { top: 74%; animation-delay: 1.2s; }
.ai-loader .wave span:nth-child(6) { top: 90%; animation-delay: 1.5s; }

@keyframes waveMove {
    0%, 100% { transform: translateY(0) scaleY(1); opacity: 0.5; }
    25%      { transform: translateY(-14px) rotate(-1.5deg); opacity: 1; }
    75%      { transform: translateY(14px) rotate(1.5deg); opacity: 1; }
}

/* ---------- TEXT ---------- */
.ai-loader .ai-text {
    position: absolute;
    bottom: 18px;
    left: 0;
    right: 0;
    text-align: center;
}

.ai-loader .ai-title {
    color: #7CF3FF;
    font-size: 20px;
    font-weight: 800;
    letter-spacing: 3px;
    text-shadow: 0 0 12px rgba(0,255,230,0.7);
}

.ai-loader .ai-sub {
    color: #B9C8FF;
    font-size: 13px;
    margin-top: 4px;
}

.ai-loader .ai-dots span {
    display: inline-block;
    color: #7CF3FF;
    font-size: 16px;
    animation: dotBounce 1.2s infinite;
}

.ai-loader .ai-dots span:nth-child(2) { animation-delay: 0.2s; }
.ai-loader .ai-dots span:nth-child(3) { animation-delay: 0.4s; }

@keyframes dotBounce {
    0%, 60%, 100% { transform: translateY(0); opacity: 0.4; }
    30%           { transform: translateY(-8px); opacity: 1; }
}

/* ===================================
   MODEL SELECTION CARDS
=================================== */

[data-testid="stRadio"] label {
    background: #F5EADF !important;
    border: 1px solid #C9A46A !important;
    border-radius: 12px !important;
    padding: 12px !important;
    transition: all 0.3s ease !important;
}

[data-testid="stRadio"] label:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 15px rgba(212,175,55,0.4);
    border-color: #D4AF37 !important;
}

[data-testid="stRadio"] label:has(input:checked) {
    border: 2px solid #D4AF37 !important;
    box-shadow: 0 0 18px rgba(212,175,55,0.55);
}

/* ===================================
   BUTTON HOVER ANIMATION
=================================== */

.stButton > button {
    transition: all 0.3s ease !important;
}

.stButton > button:hover {
    transform: translateY(-3px) scale(1.02) !important;
    box-shadow: 0 0 20px rgba(212,175,55,0.45) !important;
}

/* ===================================
   HANGING SWING CHARACTER
=================================== */

.hanger {
    position: fixed;
    top: 0;
    right: 90px;
    width: 0;
    height: 0;
    z-index: 999999;
}

.swinger {
    position: absolute;
    top: 0;
    left: -60px;
    width: 120px;
    transform-origin: top center;   /* thread-oda top-la irundhu swing aagum */
    cursor: pointer;
    animation: idleSway 4s ease-in-out infinite;
}

/* TOUCH / HOVER -> big swing */
.swinger:hover,
.swinger:active,
.swinger:focus {
    animation: bigSwing 2.6s ease-out 1;
}

.hang-thread {
    width: 2px;
    height: 90px;
    margin: 0 auto;
    background: linear-gradient(#FFFFFF, #CFCFCF);
    box-shadow: 0 0 4px rgba(255,255,255,0.6);
}

.hang-img {
    width: 110px;
    display: block;
    margin: -6px auto 0;
    filter: drop-shadow(0 6px 8px rgba(0,0,0,0.5));
}

@keyframes idleSway {
    0%, 100% { transform: rotate(-3deg); }
    50%      { transform: rotate(3deg); }
}

@keyframes bigSwing {
    0%   { transform: rotate(0deg); }
    15%  { transform: rotate(-35deg); }
    30%  { transform: rotate(28deg); }
    45%  { transform: rotate(-20deg); }
    60%  { transform: rotate(14deg); }
    75%  { transform: rotate(-8deg); }
    90%  { transform: rotate(4deg); }
    100% { transform: rotate(0deg); }
}

@media (max-width: 768px) {
    .hanger { right: 50px; }
    .hang-img { width: 80px; }
    .swinger { width: 90px; left: -45px; }
    .hang-thread { height: 60px; }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# MAIN HEADING
# ==========================================

st.title("VARZHH AI INTERVIEW ASSISTANT")

st.caption("Created by Varshan Kumar")


# ==========================================
# SIDEBAR - PORTFOLIO
# ==========================================

# SIDEBAR AI LOGO

st.sidebar.image("ai_logo.png", width=110)

st.sidebar.title("MY PORTFOLIO")

st.sidebar.caption("Personal Profile & Project Details")


# MY PROFILE

with st.sidebar.expander("👤 My Profile", expanded=True):

    st.write("### Varshan Kumar V G")

    st.write("**Year:** Pre-Final Year")

    st.write("**College:**")

    st.write("Sethu Institute of Technology")

    st.write("**Self Introduction:**")

    st.write(
        "I am an Artificial Intelligence and Data Science "
        "student passionate about Machine Learning, AI projects "
        "and emerging technologies. I enjoy exploring new ideas "
        "and building innovative solutions."
    )


# PROJECT DESCRIPTION

with st.sidebar.expander("<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-folder-kanban preview-icon"><path d="M4 20h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.93a2 2 0 0 1-1.66-.9l-.82-1.2A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13c0 1.1.9 2 2 2"/><path d="M8 10v4"/><path d="M12 10v2"/><path d="M16 10v6"/></svg> Project Description"):

    st.write("### Varzhh AI Interview Assistant")

    st.write(
        "An intelligent web application that generates "
        "personalized interview questions based on job role "
        "and difficulty level, helping users improve their "
        "technical knowledge and interview preparation."
    )


# ==========================================
# GROQ API CONFIGURATION
# ==========================================

try:
    key = st.secrets["GROQ_API_KEY"]
except Exception:
    st.error(
        "GROQ_API_KEY not found. Please add it in "
        ".streamlit/secrets.toml or Streamlit Cloud Secrets."
    )
    st.stop()

client = Groq(api_key=key)


# ==========================================
# JOB ROLE SELECTION
# ==========================================

role = st.selectbox(
    "Select Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "Full Stack Developer",
        "AI Developer"
    ]
)


# ==========================================
# DIFFICULTY SELECTION
# ==========================================

difficulty = st.selectbox(
    "Select Difficulty Level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)


# ==========================================
# AI MODEL SELECTION
# ==========================================

model_options = {
    "OpenAI GPT-OSS 120B": "openai/gpt-oss-120b",
    "OpenAI GPT-OSS 20B": "openai/gpt-oss-20b",
    "Qwen 3.8 27B": "qwen/qwen3.8-27b"
}

selected_model = st.radio(
    "Choose AI Model",
    list(model_options.keys())
)


# ==========================================
# GENERATE INTERVIEW QUESTIONS
# ==========================================

if st.button("Generate Interview Questions"):

    prompt = f"""
    Generate 5 interview questions for the role of {role}.

    Difficulty Level: {difficulty}

    Instructions:

    1. Generate questions based on the selected job role.
    2. Beginner: Basic conceptual questions each question maximum 5 lines.
    3. Intermediate: Practical and technical questions each question maximum 10 lines.
    4. Advanced: Complex, scenario-based, diagram-based and real-world questions, comparison, distinguish between and each question has maximum 20 lines.
    5. Questions should match the selected difficulty.
    6. Display the questions in a numbered list.
    7. Do not generate answers.
    """

    try:

        with st.spinner(
            "AI is thinking... Generating interview questions..."
        ):

            response = client.chat.completions.create(

                model=model_options[selected_model],

                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are an experienced technical "
                            "interviewer with 10 years of experience."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0.7
            )

            output = response.choices[0].message.content

        st.success(
            "Interview Questions Generated Successfully!"
        )

        st.subheader(f"{difficulty} — Your Interview Questions")

        st.write(output)

    except Exception as e:

        st.error(f"Error generating questions: {e}")
