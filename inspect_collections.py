
import chromadb

client = chromadb.PersistentClient(path="chroma_db")

for item in client.list_collections():

    name = item.name if hasattr(item, "name") else item

    collection = client.get_collection(name=name)

    print("\nCollection:", name)
    print("Total chunks:", collection.count())

    data = collection.peek(limit=1)

    if data["documents"]:
        print("Sample document:", data["documents"][0])
        print("Metadata:", data["metadatas"][0])
