import csv
import json
import os
from jsonschema import Draft202012Validator

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

with open("catalogo_fontes.csv", encoding="utf-8-sig", newline="") as f:
    fontes = list(csv.DictReader(f))
with open("schema/document.schema.json", encoding="utf-8") as f:
    esquema = json.load(f)


def lista(texto):
    return [item.strip() for item in texto.split(";") if item.strip()]


def contar(nome, grupo):
    pais = [x for x in grupo if "pais" in lista(x["audience"])]
    pt = [x for x in pais if any(i.split()[0] == "pt" for i in lista(x["language"]))]
    ia = [x for x in pais if x["ai_specific"] == "sim"]
    pt_ia = [x for x in pt if x["ai_specific"] == "sim"]
    print(f"\n{nome}")
    print("  Total de fontes:", len(grupo))
    print("  Para pais:", len(pais))
    print("  Para pais, em português:", len(pt))
    print("  Para pais, sobre IA:", len(ia))
    print("  Para pais, em português e sobre IA:", len(pt_ia))
    print("   ", [x["document_id"] for x in pt_ia])


# Validação: todos os campos seguem o esquema?
validador = Draft202012Validator(esquema)
erros = 0
for x in fontes:
    registro = {}
    for campo, valor in x.items():
        if valor == "" and campo not in esquema["required"]:
            continue
        tipo = esquema["properties"].get(campo, {}).get("type")
        registro[campo] = lista(valor) if tipo == "array" else valor
    for erro in validador.iter_errors(registro):
        erros += 1
        print("ERRO", x["document_id"], list(erro.path), erro.message)
ids = [x["document_id"] for x in fontes]
for repetido in sorted({i for i in ids if ids.count(i) > 1}):
    erros += 1
    print("ERRO document_id repetido:", repetido)
print("Erros de validação:", erros)

contar("Todas as fontes", fontes)
contar("Só corpus_usuario", [x for x in fontes if x["finalidade"] == "corpus_usuario"])