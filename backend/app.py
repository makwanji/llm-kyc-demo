from fastapi import FastAPI, File, UploadFile
from fastapi.encoders import jsonable_encoder
from transformers import pipeline
import tempfile
import numpy as np

app = FastAPI()

# Load a Named Entity Recognition (NER) pipeline for financial docs
nlp = pipeline("ner", model="dslim/bert-base-NER")

@app.post("/extract")
async def extract(file: UploadFile = File(...)):
    text = await file.read()
    result = model.process(text)  # can contain np.float32, np.ndarray

    # Convert NumPy types to Python-native types
    safe_result = jsonable_encoder(result, custom_encoder={np.float32: float, np.float64: float,
                                                           np.int32: int, np.int64: int})

    return safe_result

# async def extract_entities(file: UploadFile = File(...)):
#     # Save uploaded file temporarily
#     contents = await file.read()
#     with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as tmp:
#         tmp.write(contents)
#         text_path = tmp.name

#     # In real case: run OCR first, here assuming it's plain text
#     with open(text_path, "r", encoding="utf-8") as f:
#         text = f.read()

#     result = nlp(text)
#     return {"entities": result}
