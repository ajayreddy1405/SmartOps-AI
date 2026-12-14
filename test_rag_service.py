from rag_service import search_company_document

question = "How many annual leaves are available?"

collection_name = "company_policies"

result = search_company_document(
    question,
    collection_name
)

print("\nUser Question:", question)
print("\nRetrieved Information:\n")
print(result)