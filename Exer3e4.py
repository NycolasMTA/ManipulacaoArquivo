arquivo = open("alunos.csv", "w", encoding="utf-8")

arquivo.write("Nome,Idade\n")
arquivo.write("João,20\n")
arquivo.write("Maria,22\n")

arquivo.close()

arquivo = open("alunos.csv", "r", encoding="utf-8")

conteudo = arquivo.read()

print("\nConteúdo do CSV:")
print(conteudo)

arquivo.close()