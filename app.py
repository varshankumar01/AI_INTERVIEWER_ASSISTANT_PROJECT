
import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI Interview Assistant 💪")

st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Varshan Kumar")

role = st.selectbox(
    "Job role",
    ["Python Developer", "Java Developer",
     "Data Analyst", "Full Stack Developer",
     "AI Developer"]
)

key = st.secrets["GROQ_API_KEY"]
import hashlib

st.write(
    "Key fingerprint:",
    hashlib.sha256(key.encode()).hexdigest()[:10]
)
client = Groq(api_key=key)

prompt = "Generate 5 interview questions for the role of " + role

if st.button("Generate response"):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a technical interviewer with 10 years of experience."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    output = response.choices[0].message.content

    st.write(output)

  
    
