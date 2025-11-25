import fitz
#pip install PyMuPDF

doc = fitz.open("./sample.pdf")

text = doc.get_page_text()

print(text)

