from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from engine import analyze,save
app=FastAPI(title='TestIntel AI')
class Diagnostic(BaseModel):
 name:str
 text:str=Field(max_length=30000)
 use_ai:bool=False
@app.post('/analyze')
def run(d:Diagnostic):
 try: r=analyze(d.name,d.text,d.use_ai); save(r); return r
 except Exception: raise HTTPException(503,'Analysis unavailable; retry with use_ai=false')


@app.get("/")
def home():
    return {
        "application": "TestIntel AI",
        "version": "1.0.0",
        "status": "running",
        "description": "AI-powered failure analysis agent",
        "documentation": "/docs",
        "health": "/health"
    }


@app.get("/health")
def health_check():
    return {"status": "UP"}
