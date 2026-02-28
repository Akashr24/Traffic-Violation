from fastapi import FastAPI
from backend.database import Session, Violation
from ai_prediction.predict import predict_congestion
from genai_rag.rag_chat import ask_question

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Smart Traffic AI Running"}

@app.post("/violation")
def add_violation(plate: str, type: str):
    session = Session()
    v = Violation(plate=plate, type=type, fine="1000")
    session.add(v)
    session.commit()
    return {"status": "saved"}

@app.get("/predict")
def predict():
    sample = [10,15,20,18,25,30,35,40,45,50]
    result = predict_congestion(sample)
    return {"congestion": result}

@app.get("/chat")
def chat(q: str):
    return {"response": ask_question(q)}
