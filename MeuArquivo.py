with open ("meu_arquivo.txt", "w") as arquivo:
    arquivo.write("Olá mundo!\n")
    arquivo.write("Aprendendo Python\n")

with open ("meu_arquivo.txt", "r") as arquivo:
    print(arquivo.read())
