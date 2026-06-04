import pymupdf

class GATEMaterialLoader:
    def load(self, pdf_path) -> str:
        p = []
        pno = 0

        qp = pymupdf.open(pdf_path)

        for page in qp: 
            p.append(page.get_text())
        
        return p
            

obj = GATEMaterialLoader()
print(obj.load("/home/surya/pyq-tracking-system/pdfs/CS12025.pdf"))
