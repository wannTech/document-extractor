# 📄 Intelligent Document Extractor

AI-powered document extraction tool that extracts structured data from PDF invoices using Groq AI (Llama 3) and displays results in a beautiful Streamlit dashboard.

![FastAPI](https://img.shields.io/badge/FastAPI-0.138.1-009688?logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.36.0-FF4B4B?logo=streamlit)
![Groq](https://img.shields.io/badge/Groq-API-FF6B00?logo=groq)

---

## ✨ Features

- 📄 **PDF Text Extraction** — Extract text from PDF invoices using `pdfplumber`
- 🤖 **AI-Powered Parsing** — Parse unstructured text into structured data using Groq Llama 3
- 📊 **Interactive Dashboard** — Upload, extract, and visualize results with Streamlit
- 📥 **Export to CSV** — Download extracted data as CSV
- 🏥 **Health Check** — Built-in endpoint to verify API status
- 🐳 **Docker Ready** — Containerized for easy deployment

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **Backend API** | FastAPI + Uvicorn |
| **AI Model** | Groq Llama 3.3 (70B) |
| **PDF Extraction** | pdfplumber |
| **Dashboard** | Streamlit |
| **HTTP Client** | httpx |
| **Environment** | python-dotenv |

---

## 📊 Sample Output

| Field | Value |
|-------|-------|
| **Invoice Number** | INV-3337 |
| **Date** | 2016-01-25 |
| **Vendor** | DEMO - Sliced Invoices |
| **Total** | USD 93.5 |
| **Items** | Web Design (qty: 1, price: 85) |

---

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/wannTech/document-extractor.git
cd document-extractor
2. Create virtual environment
bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
3. Install dependencies
bash
pip install -r requirements.txt
4. Set up environment variables
bash
cp .env.example .env
# Edit .env and add your Groq API key
Get your API key at console.groq.com

5. Run the FastAPI server
bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
6. Run the Streamlit dashboard (in a new terminal)
bash
streamlit run streamlit_app.py
7. Open browser
text
http://localhost:8501
Upload a PDF invoice and click Extract!

📁 Project Structure
text
document-extractor/
├── app.py                 # FastAPI backend
├── streamlit_app.py       # Streamlit dashboard
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── uploads/              # Uploaded files (gitignored)
└── README.md             # This file
📡 API Endpoints
Method	Endpoint	Description
GET	/health	Health check
GET	/	Server status
POST	/extract	Upload PDF and extract data
Example Request
bash
curl -X POST http://localhost:8000/extract \
  -F "file=@invoice.pdf"
Example Response
json
{
  "status": "success",
  "data": {
    "invoice_number": "INV-3337",
    "date": "2016-01-25",
    "vendor": "DEMO - Sliced Invoices",
    "total_amount": 93.5,
    "currency": "USD",
    "items": [
      {"name": "Web Design", "qty": 1, "price": 85}
    ]
  }
}
🐳 Docker Deployment
bash
docker build -t document-extractor .
docker run -d -p 8000:8000 --env-file .env document-extractor
📄 License
MIT — feel free to use, modify, and distribute.

🤝 Connect with Me
GitHub

LinkedIn

Portfolio

⭐ If this project helped you, please give it a star!

text

---

## 📤 Push UPDATE

```cmd
notepad README.md