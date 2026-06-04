import pymupdf

class GATEMaterialLoader:
    def load(self, pdf_path) -> str:
        p = ""
        pno = 0

        qp = pymupdf.open(pdf_path)

        for page in qp: 
            p += (page.get_text())
        
        cleaned_p = p.replace("\n", "\\n")
        return p