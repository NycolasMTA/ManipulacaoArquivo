import csv

with open ("produtos.csv", "w", newline="") as f:
    writer= csv.writer(f, delimiter = ";")
    writer.writerow(["nome", "Preço"])

    writer.writerow(["Livro", 20])
    writer.writerow(["Lampada", 100])
    writer.writerow(["Caneta", 10])
    writer.writerow(["Caderno", 50])
    writer.writerow(["Bola", 70])
    writer.writerow(["Camisa", 40])

with open ("produtos.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)