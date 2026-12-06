
import streamlit as st
from groq import Groq

# Page Configuration
st.set_page_config(
    page_title="Varzhh AI Interview Assistant",
    page_icon="💼",
    layout="wide"
)


# --------------------------------
# PREMIUM UI - CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #F5EEE6;
    background-image:
        repeating-conic-gradient(
            rgba(85, 55, 43, 0.055) 0% 25%,
            transparent 0% 50%
        );
    background-size: 180px 180px;
    color: #49372A;
}

/* Main Content */
.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #321D1B;
    border-right: 1px solid #BFA68B;
}

[data-testid="stSidebar"] * {
    color: #F5EEE6;
}

/* Main Headings */
h1, h2, h3 {
    color: #3B2924 !important;
    font-family: Georgia, serif;
    font-weight: 700;
}

/* Paragraph Text */
p, label {
    color: #49372A;
}

/* Buttons */
.stButton > button {
    background: #C9A46A;
    color: #321D1B;
    border: none;
    border-radius: 12px;
    padding: 12px 26px;
    font-weight: 700;
    transition: all 0.3s ease;
}

/* Button Hover */
.stButton > button:hover {
    background: #B76E45;
    color: #FFFFFF;
    transform: translateY(-3px);
    box-shadow: 0 6px 18px rgba(75, 42, 30, 0.20);
}

/* Dropdown */
[data-baseweb="select"] > div {
    background-color: #FFF9F2;
    border: 1px solid #C9B49D;
    border-radius: 10px;
}

/* Radio Buttons */
[data-testid="stRadio"] {
    background-color: #F8F1E8;
    border-radius: 12px;
    padding: 12px;
}

/* Expandable Sidebar Sections */
[data-testid="stSidebar"] [data-testid="stExpander"] {
    background-color: #452C29;
    border: 1px solid #8C705C;
    border-radius: 12px;
}

/* Success Message */
[data-testid="stAlert"] {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# READABILITY & OUTPUT COLOR FIX
# --------------------------------

st.markdown("""
<style>

/* Main text readability */
.stApp,
.stApp p,
.stApp label,
.stApp li,
.stApp span {
    color: #49372A;
}

/* Main headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #321D1B !important;
}

/* Dropdown background and text */
[data-baseweb="select"] > div {
    background-color: #FFF9F2 !important;
    border: 1px solid #BFA68B !important;
}

[data-baseweb="select"] * {
    color: #321D1B !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"] {
    background-color: #FFF9F2 !important;
}

[role="option"] {
    color: #321D1B !important;
}

/* AI Model selection */
[data-testid="stRadio"] {
    background-color: #FFF9F2 !important;
    border: 1px solid #D6C2AA;
    border-radius: 14px;
    padding: 16px;
}

[data-testid="stRadio"] label,
[data-testid="stRadio"] p {
    color: #49372A !important;
}

/* Success message */
[data-testid="stAlert"] {
    background-color: #F4E9D8 !important;
    border: 1px solid #C9A46A !important;
    border-left: 5px solid #B76E45 !important;
    border-radius: 12px;
}

[data-testid="stAlert"] * {
    color: #321D1B !important;
}

/* Generated interview questions */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] strong {
    color: #49372A !important;
}

[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    color: #321D1B !important;
}

/* Output code blocks */
.stCode,
.stCode pre {
    background-color: #EFE3D5 !important;
    color: #321D1B !important;
}

/* Buttons */
.stButton > button {
    background-color: #C9A46A !important;
    color: #321D1B !important;
    border: 1px solid #A98552 !important;
}

.stButton > button:hover {
    background-color: #B76E45 !important;
    color: #FFFFFF !important;
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: #F5EEE6;
}

</style>
""", unsafe_allow_html=True)



# Main Heading
st.title("VARZHH AI INTERVIEW ASSISTANT")
st.caption("Created by Varshan Kumar")

# --------------------------------
# SIDEBAR - PORTFOLIO
# --------------------------------

st.sidebar.title("PORTFOLIO")
st.sidebar.caption("Personal Profile & Project Details")

# Tab 1 - My Profile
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

# Tab 2 - Project Description
with st.sidebar.expander("📂 Project Description"):

    st.write("### Varzhh AI Interview Assistant")

    st.write(
        "An intelligent web application that generates "
        "personalized interview questions based on job role "
        "and difficulty level, helping users improve their "
        "technical knowledge and interview preparation."
    )

# --------------------------------
# GROQ API CONFIGURATION
# --------------------------------

key = st.secrets["GROQ_API_KEY"]

client = Groq(api_key=key)

# --------------------------------
# JOB ROLE SELECTION
# --------------------------------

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

# --------------------------------
# DIFFICULTY SELECTION
# --------------------------------

difficulty = st.selectbox(
    "Select Difficulty Level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

# --------------------------------
# AI MODEL SELECTION
# --------------------------------

model_options = {
    "OpenAI GPT-OSS 120B": "openai/gpt-oss-120b",
    "OpenAI GPT-OSS 20B": "openai/gpt-oss-20b",
    "Qwen 3.8 27B": "qwen/qwen3.8-27b"
}

selected_model = st.radio(
    "Choose AI Model",
    list(model_options.keys())
)

# --------------------------------
# GENERATE INTERVIEW QUESTIONS
# --------------------------------

if st.button("Generate Interview Questions"):

    prompt = f"""
    Generate 5 interview questions for the role of {role}.

    Difficulty Level: {difficulty}

    Instructions:

    1. Generate questions based on the selected job role.
    2. Beginner: Basic conceptual questions.
    3. Intermediate: Practical and technical questions.
    4. Advanced: Complex and scenario-based questions and diagramatic real world.
    5. Questions should match the selected difficulty.
    6. Display the questions in a numbered list.
    7. Do not generate answers.
    """

    try:

        with st.spinner("AI is thinking... Generating interview questions..."):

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

        st.success("Interview Questions Generated Successfully!")

        st.subheader(difficulty," Your Interview Questions")

        st.write(output)

    except Exception as e:

        st.error(f"Error generating questions: {e}")


  
    
