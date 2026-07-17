# 📄 Intelligent Document Extractor

[![FastAPI](https://img.shields.io/badge/FastAPI-0.138.1-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.36.0-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io)
[![Groq](https://img.shields.io/badge/Groq-Llama_3.3_70B-FF6B00)](https://groq.com)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)](https://docker.com)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

AI-powered document extraction tool yang **mengekstrak data terstruktur dari PDF invoice** menggunakan Groq AI (Llama 3.3 70B) dan menampilkan hasil di **Streamlit dashboard**.

Sempurna untuk: **Accounting automation**, **Invoice processing**, **Data entry elimination**.

## 🎬 Quick Demo

```
📤 Upload PDF Invoice
        ↓
🤖 AI Processing (Groq Llama 3.3)
        ↓
✅ Extracted Data (structured JSON)
        ↓
📊 Interactive Dashboard (Streamlit)
        ↓
📥 Download CSV
```

**Result Example:**
```
Invoice Number: INV-2026-001234
Date: 2026-07-17
Vendor: PT Teknologi Indonesia
Total Amount: Rp 5,500,000
Items:
  - Web Development: Rp 3,500,000
  - Maintenance: Rp 2,000,000
Status: PAID
```

## ✨ Features

| Feature | Detail |
|---------|--------|
| 📄 **PDF Extraction** | Extract text dari PDF invoice dengan `pdfplumber` |
| 🤖 **AI-Powered** | Parse unstructured text ke structured data menggunakan Groq Llama 3.3 (70B) |
| 📊 **Interactive Dashboard** | Beautiful Streamlit UI untuk upload, extract, visualisasi |
| 📥 **Export to CSV** | Download extracted data untuk analisis lebih lanjut |
| 🏥 **Health Check** | Built-in endpoint untuk monitoring & alerting |
| 🐳 **Docker Ready** | Containerized untuk easy deployment |
| ⚡ **Fast Processing** | Rata-rata 2-3 detik per invoice |
| 🔄 **Batch Processing** | Process multiple files sekaligus |

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Backend API** | FastAPI + Uvicorn | High-performance async API |
| **AI Model** | Groq Llama 3.3 (70B) | Advanced text understanding & extraction |
| **PDF Processing** | pdfplumber | Reliable PDF text extraction |
| **Frontend** | Streamlit | Beautiful, responsive UI |
| **HTTP Client** | httpx | Async HTTP requests |
| **Environment** | python-dotenv | Configuration management |

## 📊 Sample Output

**Input PDF:** `invoice_sample.pdf`

**Extracted Data:**

| Field | Value |
|-------|-------|
| **Invoice Number** | INV-2026-001234 |
| **Date** | 2026-07-17 |
| **Vendor** | PT Teknologi Indonesia |
| **Customer** | PT Retail Modern |
| **Total Amount** | Rp 5,500,000 |
| **Currency** | IDR |
| **Items** | Web Development (Rp 3,500,000), Maintenance (Rp 2,000,000) |
| **Tax** | Rp 550,000 |
| **Payment Status** | PAID |
| **Due Date** | 2026-08-17 |

**Telegram Export:**
```
📋 Invoice Extracted!
Invoice ID: INV-2026-001234
Vendor: PT Teknologi Indonesia
Amount: Rp 5,500,000
Status: PAID
✅ Download CSV
```

## 🚀 Quick Start (5 minutes)

### 1. Clone Repository

```bash
git clone https://github.com/wannTech/document-extractor.git
cd document-extractor
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables

```bash
cp .env.example .env
nano .env
```

**Required:**
```env
# Groq API
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxx
GROQ_MODEL=llama-3.3-70b-versatile

# Optional: Telegram notifications
TELEGRAM_BOT_TOKEN=123456789:ABCDefGhijKlmnOpqrstuVwxyz
TELEGRAM_CHAT_ID=987654321
```

Get free Groq API key: https://console.groq.com

### 5. Run Services

**Terminal 1 - FastAPI Backend:**
```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 - Streamlit Dashboard:**
```bash
streamlit run streamlit_app.py
```

### 6. Open Browser

```
http://localhost:8501
```

Upload a PDF invoice and click **Extract!**

## 📡 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Server status |
| `/health` | GET | Health check |
| `/extract` | POST | Upload PDF & extract |
| `/history` | GET | Get extraction history |
| `/export` | GET | Export results as CSV |

### Example: Extract Invoice

```bash
curl -X POST http://localhost:8000/extract \
  -F "file=@invoice.pdf"
```

**Response:**
```json
{
  "status": "success",
  "extraction_id": "ext_2026_001",
  "data": {
    "invoice_number": "INV-2026-001234",
    "date": "2026-07-17",
    "vendor": "PT Teknologi Indonesia",
    "total_amount": 5500000,
    "currency": "IDR",
    "items": [
      {
        "description": "Web Development",
        "quantity": 1,
        "unit_price": 3500000,
        "total": 3500000
      },
      {
        "description": "Maintenance",
        "quantity": 1,
        "unit_price": 2000000,
        "total": 2000000
      }
    ],
    "tax": 550000,
    "payment_status": "PAID"
  },
  "processing_time_ms": 2345,
  "model_used": "llama-3.3-70b-versatile"
}
```

## 🐳 Docker Deployment

### Build Image

```bash
docker build -t document-extractor .
```

### Run Container

```bash
docker run -d \
  -p 8000:8000 \
  -p 8501:8501 \
  --env-file .env \
  --name doc-extractor \
  document-extractor
```

### Check Status

```bash
docker logs -f doc-extractor
```

### Docker Compose

```bash
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

## ☁️ Deploy to Railway

```bash
# 1. Push to GitHub
git add .
git commit -m "Deploy document extractor"
git push origin main

# 2. Connect Railway
# Visit: railway.app → New Project → GitHub

# 3. Add environment variables
# GROQ_API_KEY=...
# TELEGRAM_BOT_TOKEN=...

# 4. Deploy!
# Railway auto-deploys on push
```

## 🔧 Customization

### Change AI Model

Edit `app.py`:
```python
# Switch to faster model
GROQ_MODEL = "llama-3-8b-8192"  # Faster, cheaper

# Or more powerful model
GROQ_MODEL = "mixtral-8x7b-32768"  # Multimodal capable
```

### Add Custom Extraction Fields

Edit `prompts.py`:
```python
EXTRACTION_PROMPT = """
Extract the following fields from invoice:
- Invoice Number
- Date
- Vendor Name
- Customer Name
- Total Amount
- Currency
- Items (description, quantity, price)
- Tax
- Payment Status
- [ADD YOUR CUSTOM FIELDS HERE]
"""
```

### Enable Telegram Notifications

Edit `app.py`:
```python
from telegram import Bot

async def send_extraction_alert(data):
    bot = Bot(token=os.getenv("TELEGRAM_BOT_TOKEN"))
    message = f"✅ Invoice extracted: {data['invoice_number']}"
    await bot.send_message(
        chat_id=os.getenv("TELEGRAM_CHAT_ID"),
        text=message
    )
```

## 📈 Performance Metrics

```
PDF Processing: ~1-2 seconds
AI Extraction: ~1-2 seconds  
Total per invoice: ~2-3 seconds
Batch processing (10 files): ~25-30 seconds
Memory usage: ~200MB (FastAPI + Groq)
Max file size: 50MB
Concurrent requests: 10+ (async)
```

## 📁 Project Structure

```
document-extractor/
│
├── app.py                 # FastAPI backend
├── streamlit_app.py       # Streamlit dashboard
│
├── extraction/
│   ├── groq_client.py     # Groq API wrapper
│   ├── pdf_processor.py   # PDF extraction logic
│   ├── prompts.py         # AI prompts
│   └── schemas.py         # Data models
│
├── utils/
│   ├── validators.py      # Input validation
│   ├── formatters.py      # Output formatting
│   └── logger.py          # Logging setup
│
├── tests/
│   ├── test_extraction.py
│   ├── test_api.py
│   └── test_pdf.py
│
├── uploads/               # Temporary PDF storage (gitignored)
├── exports/               # CSV exports (gitignored)
│
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
│
├── .env.example
├── requirements.txt
├── .gitignore
└── README.md
```

## 🧪 Testing

```bash
# Run unit tests
pytest tests/ -v

# Test API endpoints
pytest tests/test_api.py -v

# Test PDF extraction
pytest tests/test_extraction.py -v

# Coverage report
pytest --cov=. tests/
```

## 🚀 Production Checklist

- [ ] Get Groq API key from console.groq.com
- [ ] Setup `.env` file
- [ ] Test locally (API + Streamlit)
- [ ] Run tests: `pytest tests/`
- [ ] Build Docker image: `docker build -t doc-extractor .`
- [ ] Test Docker image
- [ ] Push to GitHub
- [ ] Connect Railway/Docker Hub
- [ ] Set environment variables
- [ ] Deploy & monitor logs
- [ ] ✅ Production ready!

## 🆘 Troubleshooting

### Error: "Groq API key not found"
```bash
# Check .env file exists
cat .env

# Verify GROQ_API_KEY is set
export GROQ_API_KEY="gsk_..."
```

### Error: "PDF extraction failed"
```
Possible causes:
1. PDF file is corrupted
2. PDF is scanned image (not text-based)
3. File size > 50MB

Solution:
- Try converting PDF to text first
- Use OCR if scanned image
- Split large PDFs
```

### Streamlit connection refused
```bash
# Check if port 8501 is in use
lsof -i :8501

# Run on different port
streamlit run streamlit_app.py --server.port 8502
```

### Groq API rate limit exceeded
```
Free tier limit: 30 requests/minute

Solution:
- Upgrade to paid plan
- Add request throttling
- Use smaller batch size
```

## 📚 Documentation

| Doc | Purpose |
|-----|---------|
| [SETUP.md](docs/SETUP.md) | Detailed setup guide |
| [API_DOCS.md](docs/API_DOCS.md) | API reference |
| [GROQ_GUIDE.md](docs/GROQ_GUIDE.md) | Groq AI setup |
| [DEPLOYMENT.md](docs/DEPLOYMENT.md) | Production deployment |

## 🤝 Contributing

Found a bug? Want to improve extraction accuracy?
- Open issue on GitHub
- Submit PR with improvements
- Share feedback

## 📞 Contact & Support

- **GitHub Issues:** [Report bugs](https://github.com/wannTech/document-extractor/issues)
- **Email:** hermawan170303@gmail.com
- **LinkedIn:** [Hermawan](https://linkedin.com/in/hermawan-h-0a2bab356)

## 📄 License

MIT License — Free to use and modify.

---

**Built with ❤️ by [Hermawan](https://wanntech.github.io)**  
*AI Specialist | Python Developer | Open Source Enthusiast*

⭐ If this helped your project, please star!
