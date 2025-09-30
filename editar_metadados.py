from PyPDF2 import PdfReader, PdfWriter

# Nome do PDF original e de saída
input_pdf = "cv.pdf"     # seu arquivo original
output_pdf = "mateus-fullstack-dbccompany.pdf"  # arquivo com metadados

# Abrir PDF original
reader = PdfReader(input_pdf)
writer = PdfWriter()

# Copiar todas as páginas
for page in reader.pages:
    writer.add_page(page)

# Inserir os metadados
writer.add_metadata({
    "/Title": "Desenvolvedor Full Stack | React | NestJS | SQL",
    "/Author": "Mateus França Sousa",
    "/Keywords": "React, NestJS, NodeJS, SQL, TypeScript, APIs RESTful, Scrum, Kanban, Git, Testes, Full Stack",
    "/Subject": "Desenvolvedor Full Stack com sólida experiência em React... e NestJS... Sólidos conhecimentos em SQL...",
    "/Category": "currículo"
})

# Salvar PDF final
with open(output_pdf, "wb") as f:
    writer.write(f)

print("✅ Metadados adicionados com sucesso ao PDF:", output_pdf)
