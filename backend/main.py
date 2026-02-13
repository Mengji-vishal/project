from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from inference import engine
import uvicorn

app = FastAPI(title="Fake Content Detection API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextRequest(BaseModel):
    text: str

class UrlRequest(BaseModel):
    url: str

@app.get("/")
def read_root():
    return {"status": "Detector API is running"}

@app.post("/predict/text")
def predict_text(request: TextRequest):
    result = engine.analyze_text(request.text)
    return result

@app.post("/predict/url")
def predict_url(request: UrlRequest):
    result = engine.analyze_url(request.url)
    return result

@app.post("/predict/image")
async def predict_image(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    result = engine.analyze_media(file.filename, file.content_type)
    return result

@app.post("/predict/video")
async def predict_video(file: UploadFile = File(...)):
    if not file.content_type.startswith("video/"):
        raise HTTPException(status_code=400, detail="File must be a video")
    
    result = engine.analyze_media(file.filename, file.content_type)
    return result

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
