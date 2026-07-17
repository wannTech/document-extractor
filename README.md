# 📄 Intelligent Document Extractor

AI-powered document extraction tool that extracts structured data from PDF invoices using Groq AI (Llama 3) and displays results in a beautiful Streamlit dashboard.

[![FastAPI](https://img.shields.io/badge/FastAPI-0.138.1-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python)](https://python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.36.0-FF4B4B?logo=streamlit)](https://streamlit.io/)
[![Groq](https://img.shields.io/badge/Groq-API-FF6B00?logo=groq)](https://groq.com/)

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