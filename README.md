# 🚦 AI Smart Traffic & Violation Monitoring System

A production-ready MVP combining Computer Vision, AI/ML, GenAI/RAG, and FastAPI backend.

## 📁 Project Structure

```
smart-traffic-ai/
├── cv_engine/
│   ├── detect.py          # YOLO Vehicle Detection
│   ├── ocr.py             # License Plate Recognition
│   └── violation_logic.py # Red Light Violation Logic
├── ai_prediction/
│   ├── train_lstm.py      # LSTM Traffic Prediction Training
│   └── predict.py         # Congestion Prediction
├── genai_rag/
│   ├── ingest.py          # RAG Vector Store Ingestion
│   └── rag_chat.py        # RAG Chat Interface
├── backend/
│   ├── main.py            # FastAPI Application
│   └── database.py        # SQLAlchemy ORM
├── requirements.txt       # Dependencies
└── README.md             # Documentation
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Train LSTM Model

```bash
python ai_prediction/train_lstm.py
```

### 3. Setup RAG Vector Store

```bash
python genai_rag/ingest.py
```

### 4. Start Backend API

```bash
uvicorn backend.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

Access Swagger UI: `http://127.0.0.1:8000/docs`

## 🎯 API Endpoints

- `GET /` - Health check
- `POST /violation` - Report a violation (plate, type)
- `GET /predict` - Get traffic congestion prediction
- `GET /chat` - Ask traffic-related questions via RAG

## 🔥 Key Features

✔ **Computer Vision** - YOLO-based vehicle and license plate detection  
✔ **OCR** - EasyOCR for license plate text extraction  
✔ **LSTM Prediction** - TensorFlow LSTM for traffic congestion forecasting  
✔ **GenAI + RAG** - LangChain vector embeddings with GenAI chat  
✔ **FastAPI Backend** - Production-ready REST API  
✔ **Database** - SQLAlchemy with SQLite for violations storage  

## 📊 System Flow

1. Video stream → YOLO detection
2. Detected vehicles → Violation logic check
3. Plates → OCR extraction
4. Violations → Database storage
5. Traffic data → LSTM prediction
6. User queries → RAG + GenAI responses

## 🎓 Next Steps

- React Dashboard for visualization
- Docker deployment configuration
- AWS cloud deployment guide
- Advanced YOLO fine-tuning
- Research paper draft

---

**Status:** MVP Ready | Production-Ready Architecture
