from ingestion.loader import GATEMaterialLoader
from ingestion.chunker import GATEMaterialChunker

loader = GATEMaterialLoader()
chunker = GATEMaterialChunker()

text = loader.load("pdfs/CS12025.pdf")
chunks = chunker.chunk(text)

print(f"Total chunks: {len(chunks)}")
# print(text)
print(f"\nFrist chunk:\n{chunks[0]}")
print(f"\nLast chunk: \n{chunks[-2]}")
