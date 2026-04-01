from pypdf import PdfWriter, PdfReader


writer = PdfWriter()

arquivos =  ["capacidade_carga_01.pdf", "capacidade_carga_02.pdf", "capacidade_carga_03.pdf", "capacidade_carga_04.pdf","capacidade_carga_05.pdf","capacidade_carga_06.pdf","capacidade_carga_07.pdf" ]

for arquivo in arquivos:
    reader = PdfReader(arquivo)
    for page in reader.pages:
        writer.add_page(page)

with open("Capacidade_carga.pdf", "wb") as f:
    writer.write(f)




