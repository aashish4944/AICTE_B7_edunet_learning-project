import streamlit as st
import requests



st.set_page_config(page_title="AI Resume Builder", layout="centered")

st.title("🧠 AI Resume & Portfolio Builder")
st.write("Generate ATS-optimized resumes using real AI (Hugging Face LLM).")

# ---------------- API TOKEN ----------------
api_token = st.text_input("Enter your Hugging Face API Token", type="password")

if api_token:
    name = st.text_input("Full Name")
    education = st.text_area("Education Details")
    skills = st.text_area("Technical Skills (comma separated)")
    projects = st.text_area("Project Description (raw input)")
    experience = st.text_area("Experience (if any)")
    target_role = st.text_input("Target Job Role")

    if st.button("Generate AI Resume"):
        if not name or not skills or not projects:
            st.error("Please fill all required fields.")
        else:
            prompt = f"""
You are a senior HR resume writer.

Rewrite the following raw student input into a PROFESSIONAL, ATS-OPTIMIZED resume.
DO NOT repeat the input text.
Rewrite everything with strong action verbs.

Raw project description:
{projects}

Generate ONLY resume-ready content.

Return output strictly in this format:

PROJECTS
- Bullet point 1
- Bullet point 2
- Bullet point 3
- Bullet point 4
"""

            headers = {
                "Authorization": f"Bearer {api_token}",
                "Content-Type": "application/json"
            }

            API_URL = "https://api-inference.huggingface.co/models/google/gemma-2b-it"

            payload = {
                "inputs": prompt,
                "parameters": {
                    "max_new_tokens": 300,
                    "temperature": 0.7,
                    "top_p": 0.9
                }
            }

            with st.spinner("AI is rewriting your project description..."):
                response = requests.post(API_URL, headers=headers, json=payload)

                if response.status_code == 200:
                    result = response.json()

                    # Mistral returns plain generated text
                    resume_text = result[0]["generated_text"]

                    st.success("AI Resume Generated Successfully!")
                    st.subheader("📄 AI-Rewritten Resume Content")
                    st.write(resume_text)

                    st.download_button(
                        "Download Resume Section",
                        resume_text,
                        "AI_Resume.txt",
                        "text/plain"
                    )
                else:
                    st.error("Model is loading or rate-limited. Try again in 30 seconds.")
else:
    st.warning("Please enter your Hugging Face API Token to continue.")