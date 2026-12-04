
import streamlit as st
from groq import Groq

# Page Configuration
st.set_page_config(
    page_title="Varzhh AI Interview Assistant",
    page_icon="💼",
    layout="wide"
)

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


  
    
