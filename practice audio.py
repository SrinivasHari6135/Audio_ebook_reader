from pypdf import PdfReader
import os

reader = PdfReader(r"C:\\practice\\abook\\filedocument\\filehandlingebook.pdf")
first_page = reader.pages[0].extract_text()
print(first_page)