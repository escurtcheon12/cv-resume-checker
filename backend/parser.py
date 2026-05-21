import io
import re
import pdfplumber
import docx

def clean_text(text: str) -> str:
    """Membersihkan whitespace ekstra dan karakter non-ASCII untuk menghemat token."""
    if not text:
        return ""
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def extract_text_from_pdf(file_stream: bytes) -> str:
    """Ekstrak teks dari file PDF langsung di memori."""
    text = []
    try:
        with pdfplumber.open(io.BytesIO(file_stream)) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text.append(extracted)
    except Exception as e:
        raise ValueError(f"Gagal membaca PDF: {str(e)}")
    return clean_text(" ".join(text))

def extract_text_from_docx(file_stream: bytes) -> str:
    """Ekstrak teks dari file DOCX langsung di memori."""
    text = []
    try:
        doc = docx.Document(io.BytesIO(file_stream))
        for para in doc.paragraphs:
            text.append(para.text)
    except Exception as e:
        raise ValueError(f"Gagal membaca DOCX: {str(e)}")
    return clean_text(" ".join(text))

def extract_text(file_stream: bytes, filename: str) -> str:
    """Helper utama untuk mengekstrak teks berdasarkan ekstensi file."""
    ext = filename.lower().split('.')[-1]
    
    if ext == 'pdf':
        return extract_text_from_pdf(file_stream)
    elif ext in ['doc', 'docx']:
        return extract_text_from_docx(file_stream)
    else:
        raise ValueError("Format file tidak didukung. Hanya menerima PDF atau DOCX.")
