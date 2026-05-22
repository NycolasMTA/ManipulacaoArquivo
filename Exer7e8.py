xml = """<?xml version="1.0" encoding="UTF-8"?>
<elementos>
    <elemento>
        <nome>Hidrogênio</nome>
    </elemento>

    <elemento>
        <nome>Oxigênio</nome>
    </elemento>
</elementos>
"""

arquivo = open("elementos.xml", "w", encoding="utf-8")

arquivo.write(xml)

arquivo.close()

arquivo = open("elementos.xml", "r", encoding="utf-8")

conteudo = arquivo.read()

print("\nConteúdo do XML:")
print(conteudo)

arquivo.close()
