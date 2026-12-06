import streamlit as st
from groq import Groq

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Varzhh AI Interview Assistant",
    page_icon="🤖",
    layout="wide"
)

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
   REAL CHESS BOARD SQUARE BACKGROUND
===================================== */

/* DARK MODE */

html[data-theme="dark"] [data-testid="stAppViewContainer"] {
    background-color: #211C18 !important;

    background-image:
        linear-gradient(
            45deg,
            #302923 25%,
            transparent 25%,
            transparent 75%,
            #302923 75%,
            #302923
        ),
        linear-gradient(
            45deg,
            #302923 25%,
            transparent 25%,
            transparent 75%,
            #302923 75%,
            #302923
        ) !important;

    background-size: 90px 90px !important;
    background-position: 0 0, 45px 45px !important;
    background-attachment: fixed !important;
}


/* LIGHT MODE */

html[data-theme="light"] [data-testid="stAppViewContainer"] {
    background-color: #F5EADF !important;

    background-image:
        linear-gradient(
            45deg,
            #E8DCCE 25%,
            transparent 25%,
            transparent 75%,
            #E8DCCE 75%,
            #E8DCCE
        ),
        linear-gradient(
            45deg,
            #E8DCCE 25%,
            transparent 25%,
            transparent 75%,
            #E8DCCE 75%,
            #E8DCCE
        ) !important;

    background-size: 90px 90px !important;
    background-position: 0 0, 45px 45px !important;
    background-attachment: fixed !important;
}


/* MAIN CONTENT TRANSPARENT */

[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
.stApp {
    background: transparent !important;
}


/* ===================================
   AI THINKING ANIMATION
=================================== */

.ai-loading-card {
    background: linear-gradient(135deg, #321D1B, #171411);
    border: 1px solid #C9A46A;
    border-radius: 22px;
    padding: 35px 20px;
    text-align: center;
    margin: 20px 0;
    box-shadow: 0 0 25px rgba(212,175,55,0.18);
}

.ai-orb {
    width: 90px;
    height: 90px;
    margin: 15px auto 25px;
    border-radius: 50%;
    background: radial-gradient(
        circle,
        #FFF2B0 0%,
        #D4AF37 35%,
        #80521D 70%,
        #321D1B 100%
    );
    box-shadow:
        0 0 15px #D4AF37,
        0 0 35px rgba(212,175,55,0.7),
        0 0 65px rgba(212,175,55,0.3);
    animation: aiPulse 1.8s ease-in-out infinite;
}

@keyframes aiPulse {
    0%, 100% {
        transform: scale(0.85);
        box-shadow: 0 0 15px #D4AF37;
    }
    50% {
        transform: scale(1.08);
        box-shadow: 0 0 45px #D4AF37;
    }
}

.ai-loading-title {
    color: #D4AF37 !important;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: 1px;
}

.ai-loading-subtitle {
    color: #F5E6C8 !important;
    font-size: 15px;
}

.ai-dots span {
    display: inline-block;
    color: #D4AF37;
    font-size: 30px;
    animation: dotBounce 1.2s infinite;
}

.ai-dots span:nth-child(2) {
    animation-delay: 0.2s;
}

.ai-dots span:nth-child(3) {
    animation-delay: 0.4s;
}

@keyframes dotBounce {
    0%, 60%, 100% {
        transform: translateY(0);
        opacity: 0.4;
    }
    30% {
        transform: translateY(-10px);
        opacity: 1;
    }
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

with st.sidebar.expander("📂 Project Description"):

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
