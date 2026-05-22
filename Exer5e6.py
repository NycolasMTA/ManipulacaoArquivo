import json

animais = {
    "animal1": {
        "nome": "Felix",
        "tipo": "gato"
    },
    "animal2": {
        "nome": "Rex",
        "tipo": "cachorro"
    }
}

arquivo = open("info.json", "w", encoding="utf-8")

json.dump(animais, arquivo, ensure_ascii=False, indent=4)

arquivo.close()

arquivo = open("info.json", "r", encoding="utf-8")

dados = json.load(arquivo)

print("\nConteúdo do JSON:")
print(dados)

arquivo.close()