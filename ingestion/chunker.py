class GATEMaterialChunker:
    def chunk(self, text: str) -> list[str]:
        chunks = text.split("\n \n \n")
        return chunks
# TODO: Strip header metadata (institute name, page info) 
# before chunking — currently bleeds into first content chunk