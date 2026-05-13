from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
from dotenv import load_dotenv
import os
import PyPDF2
from docx import Document

# Load environment variables
load_dotenv()

# Create Flask app
app = Flask(__name__)
CORS(app)

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash-lite")

# Upload folder
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Home route
@app.route('/')
def home():
    return "AI Resume Analyzer Backend Running"

# Analyze route
@app.route('/analyze', methods=['POST'])
def analyze_resume():

    try:
        file = request.files['resume']

        filepath = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        file.save(filepath)

        text = ""

        # PDF Support
        if file.filename.endswith('.pdf'):

            with open(filepath, 'rb') as pdf_file:

                reader = PyPDF2.PdfReader(pdf_file)

                for page in reader.pages:
                    extracted = page.extract_text()

                    if extracted:
                        text += extracted

        # DOCX Support
        elif file.filename.endswith('.docx'):

            doc = Document(filepath)

            for para in doc.paragraphs:
                text += para.text + "\n"

        else:
            return jsonify({
                "error": "Only PDF and DOCX files supported"
            })

        prompt = f"""
        Analyze this resume.

        Give:
        1. Resume Summary
        2. Skills Found
        3. Missing Skills
        4. ATS Score out of 100
        5. Improvement Suggestions

        Resume:
        {text}
        """

        response = model.generate_content(prompt)

        return jsonify({
            "analysis": response.text
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        })

# Run app
if __name__ == '__main__':
    app.run(debug=True)