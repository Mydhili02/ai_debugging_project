from fastapi import FastAPI, UploadFile, File
import shutil
from database import collection
from pipeline import process_pipeline

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Server working"}

@app.post("/upload")
async def upload(file:UploadFile = File(...)):
    path = f"uploads/{file.filename}"
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    collection.insert_one({
        "filename": file.filename,
        "status": "uploaded"
    })
    return {"message": "File uploaded & saved in DB"}
@app.get("/process/{filename}")
def process(filename: str):
    input_path = f"uploads/{filename}"
    output_path = f"outputs/{filename}"
    text, translated = process_pipeline(input_path, output_path)
    return {
        "original_text": text,
        "translated_text": translated,
        "output_video": output_path
    }