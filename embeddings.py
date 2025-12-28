import chromadb
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import uuid
import os

model = SentenceTransformer("all-MiniLM-L6-v2")

# Create / load persistent Chroma DB
chroma_client = chromadb.PersistentClient(path="vectordb")
collection = chroma_client.get_or_create_collection("pdf_vectors")


def embed_pdf_text(text: str):
    chunks = RecursiveCharacterTextSplitter(
        chunk_size=100,
        chunk_overlap=20,
        length_function=len,
        is_separator_regex=False
    ).split_text(text)

    embeddings = model.encode(chunks).tolist()

    ids = [str(uuid.uuid4()) for _ in chunks]

    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=ids
    )

    return len(chunks)


def search_query(query: str):
    query_emb = model.encode([query]).tolist()[0]

    result = collection.query(
        query_embeddings=[query_emb],
        n_results=3
    )

    if result and result["documents"]:
        return "\n".join(result["documents"][0])

    return "No relevant context found."
