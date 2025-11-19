import streamlit as st
import re
import nltk
from nltk.corpus import stopwords

# Run this only once in your system (download stopwords)
nltk.download('stopwords')

# ------------------ Resume Cleaning Function ------------------
stop_words = set(stopwords.words('english'))

def cleanResume(text):
    text = re.sub(r'http\S+|www.\S+', ' ', text)     # Remove URLs
    text = text.encode('ascii', 'ignore').decode()    # Remove special unicode chars
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)       # Remove punctuation/symbols
    text = text.lower()                               # Lowercase
    text = re.sub(r'\s+', ' ', text).strip()          # Remove extra spaces
    text = ' '.join([word for word in text.split() if word not in stop_words])  # Remove stopwords
    return text

# ------------------ Streamlit UI ------------------
st.title("📄 Resume Cleaner - Test App")
st.write("Upload resume file (txt, pdf, docx) to check if backend is working properly.")

uploaded_file = st.file_uploader("Upload your resume", type=["txt", "pdf", "docx"])

if uploaded_file is not None:
    try:
        # Read text from file
        if uploaded_file.type == "text/plain":
            text = uploaded_file.read().decode("utf-8")
        elif uploaded_file.type == "application/pdf":
            import PyPDF2
            reader = PyPDF2.PdfReader(uploaded_file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
        elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            import docx
            doc = docx.Document(uploaded_file)
            text = "\n".join([p.text for p in doc.paragraphs])
        else:
            st.error("Unsupported file type")
            text = None
        
        if text:
            st.subheader("✅ Raw Text Extracted from Resume:")
            st.text_area("Raw Resume Text", text, height=200)

            # Clean resume
            cleaned_text = cleanResume(text)
            st.subheader("✅ Cleaned Resume Text:")
            st.text_area("Cleaned Text", cleaned_text, height=200)

    except Exception as e:
        st.error(f"Error while processing file: {e}")
