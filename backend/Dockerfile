FROM huggingface/transformers-pytorch-gpu:4.35.2

WORKDIR /app
RUN pip install fastapi uvicorn[standard] python-multipart

COPY app.py /app

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
