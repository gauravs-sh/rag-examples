from fastapi import FastAPI, UploadFile, File
from embeddings import embed_pdf_text, search_query
import uuid
import os
from PyPDF2 import PdfReader

app = FastAPI(title="FastAPI RAG Chatbot")


@app.post("/upload-pdf")
async def upload_pdf(pdf: UploadFile = File(...)):
    file_path = f"data/{uuid.uuid4()}_{pdf.filename}"
    with open(file_path, "wb") as f:
        f.write(await pdf.read())

    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""

    chunk_count = embed_pdf_text(text)
    return {"status": "success", "chunks_created": chunk_count}


@app.get("/ask")
def ask_question(query: str):
    context = search_query(query)
    answer = f"Answer based on document context:\n\n{context}"
    return {"query": query, "response": answer}
