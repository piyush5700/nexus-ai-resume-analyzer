

from pypdf import PdfReader
import io

def extract_resume_text(uploaded_file):

    pdf_bytes = uploaded_file.getvalue()

    pdf = PdfReader(io.BytesIO(pdf_bytes))

    resume_text = ""

    for page in pdf.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    return resume_text
