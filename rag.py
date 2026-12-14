
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types


# 1. Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)


# 2. Text Chunking Function
def split_text(text, chunk_size=800, overlap=150):

    if chunk_size <= overlap:
        raise ValueError("Chunk size must be greater than overlap.")

    chunks = []
    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        if end < len(text):
            boundary = text.rfind(" ", start, end)

            if boundary > start:
                end = boundary

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        start = end - overlap

    return chunks


# 3. Embedding Generation Function
def create_embeddings(client, chunks):

    all_embeddings = []

    for i in range(0, len(chunks), 16):

        batch = chunks[i:i + 16]

        result = client.models.embed_content(
            model="gemini-embedding-001",
            contents=batch,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_DOCUMENT"
            )
        )

        for embedding in result.embeddings:
            all_embeddings.append(embedding.values)

    return all_embeddings


# 4. Main Execution
if __name__ == "__main__":

    document = """
    Company Name: SmartTech Solutions.

    Working Hours:
    Employees should work from 9 AM to 6 PM.

    Leave Policy:
    Employees receive 20 paid leaves annually.

    Remote Work:
    Employees can work remotely twice a week.
    """

    # Split document
    chunks = split_text(document)

    print("\nTotal chunks:", len(chunks))

    for i, chunk in enumerate(chunks):
        print(f"\nChunk {i + 1}:")
        print(chunk)

    # Generate embeddings
    embeddings = create_embeddings(client, chunks)

    print("\nTotal embeddings:", len(embeddings))

    if embeddings:
        print("Embedding dimensions:", len(embeddings[0]))

    print("\nRAG embedding generation completed!")
