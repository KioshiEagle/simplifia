import json, os
from typing import List, Dict

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from pathlib import Path


load_dotenv()

# =========================
# CONFIG
# =========================
JSONL_PATH = "./back/src/index_data/files"

CHUNK_SIZE = 800
CHUNK_OVERLAP = 150

CHROMA_DB_PATH = "./back/assets/chroma_db"
COLLECTION_NAME = "rag_collection"

EMBEDDING_MODEL = "text-embedding-3-large"
KEY = os.getenv("OPENAI_API_KEY")


# =========================
# INIT EMBEDDINGS
# =========================
embeddings = OpenAIEmbeddings(model="text-embedding-3-large")


# =========================
# TEXT SPLITTER
# =========================
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
)


# =========================
# LOAD JSONL
# =========================
def load_jsonl(path: str) -> List[Dict]:
    data = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                data.append(json.loads(line))
    return data


# =========================
# BUILD TEXT
# =========================
def build_text(doc: Dict) -> str:
    base = doc.get("contenu_pour_indexation") or doc.get("contenu")

    header = f"""
Source: {doc.get('source')}
Type: {doc.get('source_type')}
Categorie: {doc.get('categorie')}
Question: {doc.get('question')}
Themes: {', '.join(doc.get('themes', []))}
URL: {doc.get('url')}
"""

    return header.strip() + "\n\n" + base.strip()


# =========================
# CREATE DOCUMENTS
# =========================
def create_documents(data: List[Dict]) -> List[Document]:
    documents = []

    for doc in data:
        text = build_text(doc)

        base_metadata = {
            "document_id": doc.get("document_id"),
            "source": doc.get("source"),
            "source_type": doc.get("source_type"),
            "url": doc.get("url"),
            "categorie": doc.get("categorie"),
            "themes": ",".join(doc.get("themes", [])),
        }

        chunks = text_splitter.split_text(text)

        for i, chunk in enumerate(chunks):
            metadata = base_metadata.copy()
            metadata.update({
                "chunk_index": i,
                "chunk_count": len(chunks),
                "id": f"{doc.get('id')}-chunk-{i}"
            })

            documents.append(
                Document(
                    page_content=chunk,
                    metadata=metadata
                )
            )

    return documents


# =========================
# CREATE OR LOAD VECTOR DB
# =========================
def get_vectorstore():
    """
    Initialise la base Chroma.
    Si elle existe déjà → chargement
    Sinon → création vide
    """

    os.makedirs(CHROMA_DB_PATH, exist_ok=True)

    vectordb = Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_DB_PATH,
        embedding_function=embeddings
    )

    return vectordb


# =========================
# INGESTION
# =========================
def ingest(vectordb: Chroma):
    import os
    import glob

    jsonl_files = glob.glob(os.path.join(JSONL_PATH, "*.jsonl"))

    if not jsonl_files:
        print(f"Aucun fichier .jsonl trouvé dans {JSONL_PATH}")
        return

    all_documents = []

    for file_path in jsonl_files:
        data = load_jsonl(file_path)

        print(f"Loaded {len(data)} documents from {file_path}")

        documents = create_documents(data)

        print(f" -> {len(documents)} chunks generated")

        all_documents.extend(documents)

    print(f"Total chunks to add (all files): {len(all_documents)}")

    batch_size = 500

    for i in range(0, len(all_documents), batch_size):
        batch = all_documents[i:i + batch_size]

        vectordb.add_documents(batch)

        print(f"Added batch {i} → {i + len(batch)}")

    vectordb.persist()

    print("Ingestion terminée 🚀")


# =========================
# MAIN
# =========================
def main():
    vectordb = get_vectorstore()

    # Si base vide → ingestion
    if vectordb._collection.count() == 0:
        print("Vector DB vide → ingestion initiale")
        ingest(vectordb)
    else:
        print(f"Vector DB déjà existante ({vectordb._collection.count()} vecteurs)")
        print("Skip ingestion")


if __name__ == "__main__":
    main()