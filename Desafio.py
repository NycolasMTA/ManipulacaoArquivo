arquivo = open("criptografado.txt", "w", encoding="utf-8")

arquivo.write("Khoor Pxqgr\n")

arquivo.close()

arquivo = open("criptografado.txt", "r", encoding="utf-8")

mensagem = arquivo.read()

arquivo.close()


texto_original = ""


for letra in mensagem:

    if letra >= 'A' and letra <= 'Z':

        posicao = ord(letra) - ord('A')

        nova_posicao = (posicao - 3) % 26

        nova_letra = chr(nova_posicao + ord('A'))

        texto_original += nova_letra


    elif letra >= 'a' and letra <= 'z':

        posicao = ord(letra) - ord('a')

        nova_posicao = (posicao - 3) % 26

        nova_letra = chr(nova_posicao + ord('a'))

        texto_original += nova_letra


    else:

        texto_original += letra


print("Mensagem descriptografada:")
print(texto_original)