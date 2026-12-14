
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import chromadb

from rag import split_text, create_embeddings


# 1. Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)


# 2. Read TXT file
with open("company_policy.txt", "r", encoding="utf-8") as file:
    document_text = file.read()

if not document_text.strip():
    raise ValueError("No text found in TXT file!")

print("TXT file loaded successfully!")


# 3. Split document into chunks
chunks = split_text(document_text)

print("Total chunks:", len(chunks))


# 4. Generate document embeddings
embeddings = create_embeddings(client, chunks)

print("Total embeddings:", len(embeddings))

if len(chunks) != len(embeddings):
    raise ValueError("Mismatch between chunks and embeddings!")


# 5. Initialize persistent ChromaDB
chroma_client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = chroma_client.get_or_create_collection(
    name="company_policies",
    metadata={"hnsw:space": "cosine"}
)


# 6. Store chunks and embeddings
collection.upsert(
    ids=[
        f"company_policy_chunk_{i}"
        for i in range(len(chunks))
    ],
    documents=chunks,
    embeddings=embeddings,
    metadatas=[
        {
            "source": "company_policy.txt",
            "chunk": i
        }
        for i in range(len(chunks))
    ]
)

print("Documents stored in ChromaDB!")
print("Total stored chunks:", collection.count())


# 7. Ask a semantic search question
question = "How many vacation days can employees take?"


# 8. Convert question into an embedding
query_result = client.models.embed_content(
    model="gemini-embedding-001",
    contents=question,
    config=types.EmbedContentConfig(
        task_type="RETRIEVAL_QUERY"
    )
)

query_embedding = query_result.embeddings[0].values


# 9. Search ChromaDB
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=min(3, collection.count())
)


# 10. Display retrieved information
print("\nUser question:", question)
print("\nRetrieved information:")

for document, metadata, distance in zip(
    results["documents"][0],
    results["metadatas"][0],
    results["distances"][0]
):
    print("\nDocument:", document)
    print("Metadata:", metadata)
    print("Distance:", distance)

print("\nSemantic search completed!")
