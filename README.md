Resume Generator

An open-source, AI-powered web application that generates professional, ATS-friendly resumes from structured user input.
Built with Streamlit and Google Gemini API, the project emphasizes ethical AI usage, prompt engineering, and clean, role-specific resume generation without fabricated content.

📌 Project Overview

This project demonstrates the practical application of generative AI in building a real-world tool.
The system converts user-provided details into a structured resume using carefully designed prompts and returns the output in Markdown format for easy customization.

✨ Features

ATS-friendly resume generation

Role-specific content using prompt engineering

Placeholder-based generation to prevent hallucinated data

Markdown-formatted output

Live resume preview and download

Simple and intuitive Streamlit UI

🛠 Tech Stack

Python

Streamlit

Google Gemini API

Prompt Engineering

Markdown

Git

📂 Project Structure
resume-generator/
│
├── app.py
├── prompts/
├── utils/
├── requirements.txt
└── README.md

⚙️ Installation
git clone https://github.com/your-username/resume-generator.git
cd resume-generator
pip install -r requirements.txt

🔑 Environment Variable

Set your Google Gemini API key:

export GEMINI_API_KEY="your_api_key_here"


Windows:

set GEMINI_API_KEY=your_api_key_here

▶️ Run the Application
streamlit run app.py

🔍 How It Works

User enters structured resume details.

Input is processed through predefined prompt templates.

Gemini API generates role-specific resume content.

Output is returned in Markdown format.

User previews and downloads the resume.

🛡 Ethical AI Design

No personal data is stored

No fake experience or skills are generated

User-controlled, transparent output

🎯 Use Cases

Internship and placement resume creation

Resume customization for different job roles

Learning prompt engineering and AI application development

🌱 Future Enhancements

PDF and DOCX export

Multiple resume templates

Cover letter generation

Resume scoring against job descriptions
