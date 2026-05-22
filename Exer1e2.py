arquivo = open("aula.txt", "w", encoding="utf-8")

arquivo.write("Python é legal!\n")
arquivo.write("Aprendendo manipulação de arquivos.")

arquivo.close()

arquivo = open("aula.txt", "r", encoding="utf-8")

conteudo = arquivo.read()

print(conteudo)

arquivo.close()