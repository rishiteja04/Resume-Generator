import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# ---------------- LOAD ENV ---------------- #
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    st.error("❌ GOOGLE_API_KEY not found ")
    st.stop()

# ---------------- GEMINI CLIENT ---------------- #
client = genai.Client(api_key=API_KEY)

# ---------------- UI ---------------- #
st.set_page_config(page_title="Resume Generator", page_icon="📄")
st.title("📄 Resume Generator")
st.write("Generate a clean, ATS-friendly resume template")

name = st.text_input("Enter your full name")
role = st.text_input("Enter your job title")

# ---------------- GENERATE RESUME ---------------- #
if st.button("Generate Resume"):
    if not name or not role:
        st.warning("Please enter both Name and Job Role")
    else:
        prompt = f"""
Generate a professional, ATS-friendly resume using ONLY generic and placeholder content.

Candidate Name: {name}
Target Job Role: {role}

IMPORTANT RULES (STRICT):
- Do NOT assume years of experience
- Do NOT invent real company names
- Do NOT invent real universities
- Use placeholders like [Company Name], [Start Date], [End Date]
- Use dummy but relevant projects
- Professional tone
- Bullet points only
- NO emojis
- Clean formatting
- Output in Markdown
- Do NOT add explanations or introductions

RESUME STRUCTURE (FOLLOW EXACTLY):

# {name}
## {role}

Contact:
[Your Email Address] | [Your Phone Number] | [LinkedIn Profile URL (Optional)]

## Summary
Short professional summary relevant to the role.

## Experience
[Company Name], [City, State] – {role}  
[Start Date] – [End Date]
- Worked on machine learning models relevant to business problems
- Assisted in data preprocessing, feature engineering, and model evaluation
- Collaborated with team members to integrate models into applications

## Projects
[Project Title]
- Developed a machine learning solution related to {role}
- Used tools such as Python, Scikit-learn, or TensorFlow
- Improved understanding of model training and evaluation

[Project Title]
- Built a data-driven project addressing a real-world problem
- Applied machine learning techniques and visualization
- Documented results and insights

## Skills
Programming Languages: Python, SQL  
Machine Learning: Regression, Classification, Clustering, Deep Learning  
Libraries/Frameworks: TensorFlow, PyTorch, Scikit-learn, Pandas, NumPy  
Tools: Git, Jupyter Notebook, Docker  
Cloud: AWS / GCP (Basic)

## Education
[Your University Name], [City, State]  
[Degree] in [Major] – [Graduation Year]
"""

        with st.spinner("Generating resume..."):
            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

                resume_text = response.text

                st.success("✅ Resume Generated Successfully")

                st.text_area(
                    "Generated Resume",
                    resume_text,
                    height=500
                )

                st.download_button(
                    label="⬇ Download Resume",
                    data=resume_text,
                    file_name="resume.md",
                    mime="text/markdown"
                )

            except Exception as e:
                st.error(f"❌ Error generating resume: {e}")
