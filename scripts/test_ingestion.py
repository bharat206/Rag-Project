from backend.app.services.ingestion import load_pdf, recursive_chunk_text

file_path = "data/uploads/sample.pdf"

text = load_pdf(file_path)
chunks = recursive_chunk_text(text)

print("Total characters:", len(text))
print("Number of chunks:", len(chunks))
print("\nFirst chunk:\n")
print(chunks[0])