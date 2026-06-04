from ingestion.loader import GATEMaterialLoader
from ingestion.chunker import GATEMaterialChunker
from ingestion.embedder import GATEMaterialEmbedder

loader = GATEMaterialLoader()
chunker = GATEMaterialChunker()
embedder = GATEMaterialEmbedder()

text = loader.load("pdfs/CS12025.pdf")
chunks = chunker.chunk(text)
response = embedder.embed_batch(chunks[:3])

print(f"Length of embeddings: {len(response)}")
print(f"Dimensions of embeddings: {len(response[0].embeddings[0].values)}")
print(f"First 5 values of first embeddings: {response[0].embeddings[0].values[:5]}")