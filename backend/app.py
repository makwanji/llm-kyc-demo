from fastapi import FastAPI, File, UploadFile
from transformers import pipeline
import tempfile

app = FastAPI()

# Load a Named Entity Recognition (NER) pipeline for financial docs
nlp = pipeline("ner", model="dslim/bert-base-NER")

@app.post("/extract")
async def extract_entities(file: UploadFile = File(...)):
    # Save uploaded file temporarily
    contents = await file.read()
    with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as tmp:
        tmp.write(contents)
        text_path = tmp.name

    # In real case: run OCR first, here assuming it's plain text
    with open(text_path, "r", encoding="utf-8") as f:
        text = f.read()

    result = nlp(text)
    return {"entities": result}
