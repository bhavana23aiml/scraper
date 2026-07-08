import fitz  # PyMuPDF


class PDFExtractor:

    def __init__(self, pdf_path):
        self.pdf_path = pdf_path

    def extract(self):

        doc = fitz.open(self.pdf_path)

        text = ""

        for page in doc:
            text += page.get_text()

        doc.close()

        # Save extracted text for debugging
        with open(
            "downloads/pdf_text.txt",
            "w",
            encoding="utf-8"
        ) as f:
            f.write(text)

        print("\n✅ PDF text saved to downloads/pdf_text.txt")

        return text