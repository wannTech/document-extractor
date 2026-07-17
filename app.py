from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
import os
import shutil
import pdfplumber
import json
import httpx
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def extract_text_from_pdf(pdf_path):
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text
    except:
        return ""

async def parse_with_groq(text):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return {"error": "GROQ_API_KEY not set"}
    
    prompt = f"""
    Ekstrak data dari teks invoice ini. Kembalikan dalam bentuk JSON.
    Field yang harus diekstrak:
    - invoice_number (string)
    - date (string, format YYYY-MM-DD)
    - vendor (string)
    - client (string)
    - total_amount (number)
    - tax_amount (number)
    - currency (string)
    - items (array of objects with fields: name, qty, price)

    Jika field tidak ditemukan, isi dengan null.

    Teks invoice:
    {text[:3000]}
    """
    
    async with httpx.AsyncClient(timeout=60.0) as client:
        response = await client.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "system", "content": "Kamu adalah asisten AI yang ahli dalam ekstraksi data dari dokumen invoice."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.1,
                "response_format": {"type": "json_object"}
            }
        )
        return response.json()

@app.post("/extract")
async def extract(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    
    raw_text = extract_text_from_pdf(file_path)
    if not raw_text:
        return JSONResponse(status_code=400, content={"error": "Tidak bisa baca PDF"})
    
    try:
        result = await parse_with_groq(raw_text)
        if "choices" in result:
            content = result["choices"][0]["message"]["content"]
            data = json.loads(content)
            return {"status": "success", "data": data}
        else:
            return {"status": "error", "detail": result}
    except Exception as e:
        return {"status": "error", "detail": str(e)}

@app.get("/health")
async def health():
    return {"status": "ok", "groq_set": bool(os.getenv("GROQ_API_KEY"))}