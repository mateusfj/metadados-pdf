from PyPDF2 import PdfReader

reader = PdfReader("curriculos-gerados/mateus-fullstack-dbccompany.pdf")
metadata = reader.metadata

print("Metadados do PDF:")
for chave, valor in metadata.items():
    print(f"{chave}: {valor}")
