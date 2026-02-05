import csv
from pathlib import Path

ROOT_PATH = Path(__file__).parent

#criação
""" try:
    with open(ROOT_PATH / "usuarios.csv", "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["id", "nome"])
        escritor.writerow(["1", "Maria"])
        escritor.writerow(["2", "João"])
except IOError as exc:
    print(f"Erro ao criar o arquivo. {exc}") """


#leitura
""" try:
    with open(ROOT_PATH / "usuarios.csv", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        for row in leitor:
            print(row)
except IOError as exc:
    print(f"Erro ao criar o arquivo. {exc}") """

#leitura como Dicionario
try:
    with open(ROOT_PATH / "usuarios.csv", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for row in leitor:
            print(row['id'], row['nome'])
except IOError as exc:
    print(f"Erro ao criar o arquivo. {exc}")