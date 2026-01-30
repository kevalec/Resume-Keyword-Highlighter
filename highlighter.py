import fitz  # PyMuPDF
import re

# Extract text from PDF
def extract_text_from_pdf(path):
    doc = fitz.open(path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

# Highlight keywords using <mark>
def highlight_keywords(text, keywords):
    for kw in keywords:
        pattern = r'(?i)\\b' + re.escape(kw) + r'\\b'
        text = re.sub(pattern, f'<mark>{kw}</mark>', text, flags=re.IGNORECASE)
    return text

# Read keywords
with open("keywords.txt", "r", encoding="utf-8") as f:
    keywords = [line.strip() for line in f if line.strip()]

# Extract resume text
resume_text = extract_text_from_pdf("resume.pdf")

# Highlight
highlighted = highlight_keywords(resume_text, keywords)

# Save as HTML
with open("highlighted_resume.html", "w", encoding="utf-8") as f:
    f.write(f"<html><body><pre>{highlighted}</pre></body></html>")

print("✅ Resume highlighting complete! Open 'highlighted_resume.html' in your browser.")