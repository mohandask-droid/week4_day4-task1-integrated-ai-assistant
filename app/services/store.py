import chromadb

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("documents")


def list_documents() -> list[dict]:
    data = collection.get(include=["metadatas"])
    seen = {}
    for meta in data["metadatas"]:
        seen.setdefault(meta["doc_id"], meta["file_name"])
    return [{"id": i, "name": n} for i, n in seen.items()]


def next_id() -> str:
    return f"d{len(list_documents()) + 1}"


def add_document(doc_id: str, name: str, chunks: list[str]) -> None:
    collection.add(
        ids=[f"{doc_id}-{i}" for i in range(len(chunks))],
        documents=chunks,  # Chroma embeds these automatically
        metadatas=[
            {"doc_id": doc_id, "file_name": name, "chunk_index": i}
            for i in range(len(chunks))
        ],
    )