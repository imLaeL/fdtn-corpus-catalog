"""Refaz os recortes da TIC Kids Online Brasil 2025 citados no artigo.

Uso (o arquivo deve ficar na pasta scripts/ do repositório):
    pip install openpyxl
    python scripts/recortes_tic_kids.py

O script:
1. lê as planilhas do Cetic.br arquivadas no repositório;
2. calcula cada percentual do artigo, com a margem de erro;
3. compara com o valor escrito na minuta;
4. compara a planilha de pais com o portal oficial do Cetic.br;
5. grava tudo em recortes_tic_kids.csv.
"""
import csv
import glob
import os
import sys
from functools import lru_cache

import openpyxl

# Vai para a raiz do repositório, de onde quer que o script seja chamado
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TOTAL, RURAL = "Total", "Rural"
IDADES = ["De 9 a 10 anos", "De 11 a 12 anos", "De 13 a 14 anos", "De 15 a 17 anos"]
SAIDA = "recortes_tic_kids.csv"
FREQUENTE = ["Sempre", "Quase sempre"]

# (descrição, unidade, tabela, item, respostas, {grupo: valor na minuta})
SEGURO = "C1 Uso seguro, segundo os pais"
FILTRO = "F Pais usam bloqueio ou filtro de sites"
RECORTES = [
    ("B3 Usa IA generativa para procurar informações", "criancas", "B3",
     "Procurar informações", ["Sim"], {IDADES[0]: 17.4, IDADES[3]: 60.4}),
    ("E3A Pais ensinam jeitos seguros (sempre/quase sempre)", "criancas", "E3A",
     "Ensinam jeitos de usar a Internet com segurança", FREQUENTE,
     {IDADES[0]: 72.2, IDADES[3]: 41.2}),
    ("E3A Sentam junto, sem participar (sempre/quase sempre)", "criancas", "E3A",
     "Sentam junto enquanto usa a Internet, mas sem participar", FREQUENTE, {TOTAL: 35.5}),
    ("E3A Sentam junto, participando (sempre/quase sempre)", "criancas", "E3A",
     "Sentam junto enquanto usa a Internet, falando ou participando", FREQUENTE, {TOTAL: 25.1}),
    ("E1 Pais não sabem nada das atividades on-line", "criancas", "E1",
     "Nada", ["Nada"], {IDADES[3]: 17.5}),
    ("G11 Já pediram foto ou vídeo sem roupa", "criancas", "G11",
     "Já me pediram na Internet uma foto", None, {IDADES[3]: 8.6}),
    ("D4 Primeiro resultado é sempre a melhor fonte", "criancas", "D4",
     "O primeiro resultado de uma pesquisa", ["Concorda"], {TOTAL: 43.0}),
    (SEGURO + ": sim", "pais", "C1", "Sim", ["Sim"], {TOTAL: 78.9}),
    (SEGURO + ": não", "pais", "C1", "Não", ["Não"], {TOTAL: 17.8, RURAL: 34.3}),
    (FILTRO, "pais", "F", "Recurso para bloquear ou filtrar", ["Sim"], {IDADES[3]: 13.4}),
    ("D5 Fonte: familiares ou amigos", "pais", "D5", "Familiares ou amigos", ["Sim"], {TOTAL: 54.4}),
    ("D5 Fonte: mídia tradicional", "pais", "D5", "Televisão, rádio", ["Sim"], {TOTAL: 44.0}),
    ("D5 Fonte: a própria criança ou adolescente", "pais", "D5",
     "Por meio da própria criança", ["Sim"], {TOTAL: 43.6}),
    ("D5 Fonte: governo", "pais", "D5", "Governo ou autoridades", ["Sim"], {TOTAL: 22.6}),
    ("D5 Fonte: organizações da sociedade civil", "pais", "D5",
     "Organizações não governamentais", ["Sim"], {TOTAL: 16.7}),
]

# Valores do portal do Cetic.br, sem casas decimais, consultados em 28/12/2026:
# https://cetic.br/pt/tics/kidsonline/2025/pais/ (C1, D5 e F)
PORTAL = {
    (SEGURO + ": sim", TOTAL): 76,
    (SEGURO + ": não", TOTAL): 21,
    (SEGURO + ": não", RURAL): 26,
    (FILTRO, TOTAL): 33,
    (FILTRO, IDADES[0]): 47,
    (FILTRO, IDADES[1]): 44,
    (FILTRO, IDADES[2]): 36,
    (FILTRO, IDADES[3]): 16,
    ("D5 Fonte: familiares ou amigos", TOTAL): 48,
    ("D5 Fonte: mídia tradicional", TOTAL): 42,
    ("D5 Fonte: a própria criança ou adolescente", TOTAL): 50,
    ("D5 Fonte: governo", TOTAL): 25,
    ("D5 Fonte: organizações da sociedade civil", TOTAL): 19,
}


@lru_cache(maxsize=None)
def livro(unidade, tipo):
    achados = glob.glob(f"tic_kids_online_brasil_2025_{unidade}_*/*_{tipo}_v1.0.xlsx")
    if len(achados) != 1:
        sys.exit(f"Planilha não encontrada: {unidade}, {tipo}. O script deve ficar na pasta scripts/.")
    return openpyxl.load_workbook(achados[0], read_only=True)


@lru_cache(maxsize=None)
def tabela(unidade, tipo, codigo):
    aba = livro(unidade, tipo)[codigo]
    aba.reset_dimensions()
    return list(aba.iter_rows(values_only=True))


def limpo(valor):
    return " ".join(str(valor or "").split())


def linha(linhas, grupo):
    achadas = [l for l in linhas[4:] if len(l) > 2 and limpo(l[1]) == grupo]
    if len(achadas) != 1:
        sys.exit(f"Grupo ambíguo ou ausente: {grupo}")
    return achadas[0]


def colunas(linhas, item, respostas):
    """Localiza as colunas pelo rótulo, nunca pela posição."""
    itens, opcoes = linhas[2], linhas[3]
    certas = [j for j in range(2, len(itens)) if limpo(itens[j]).startswith(item)]
    if respostas:
        certas = [j for j in certas if limpo(opcoes[j]) in respostas]
    if len(certas) != (len(respostas) if respostas else 1):
        sys.exit(f"Colunas inesperadas para: {item}")
    return certas


def valores(unidade, tipo, codigo, item, respostas, grupo):
    linhas = tabela(unidade, tipo, codigo)
    dados = linha(linhas, grupo)
    return [dados[j] for j in colunas(linhas, item, respostas)]


def base(unidade, codigo):
    """Total de usuários de 9 a 17 anos em uma tabela de resposta única."""
    dados = linha(tabela(unidade, "tabela_total", codigo), TOTAL)
    return sum(v for v in dados[2:] if isinstance(v, (int, float)))


def numero(valor):
    return "" if valor is None else f"{valor:.1f}".replace(".", ",")


def ponto(valor):
    """Número com ponto decimal, para o CSV."""
    return "" if valor is None else f"{valor:.1f}"


saida, erros_minuta, divergencias = [], 0, 0
print("Quando o indicador soma duas respostas, a margem é um limite máximo.\n")
for descricao, unidade, codigo, item, respostas, minuta in RECORTES:
    print(descricao)
    for grupo in [TOTAL, RURAL] + IDADES:
        partes = valores(unidade, "tabela_proporcao", codigo, item, respostas, grupo)
        if not all(isinstance(v, (int, float)) for v in partes):
            continue  # pergunta não aplicada a esse grupo
        erros = valores(unidade, "tabela_margem_de_erro", codigo, item, respostas, grupo)
        valor, margem = sum(partes), sum(erros)
        texto, oficial = minuta.get(grupo), PORTAL.get((descricao, grupo))
        avisos = []
        if texto is not None:
            igual = abs(valor - texto) <= 0.051
            erros_minuta += not igual
            avisos.append("minuta OK" if igual else f"MINUTA DIFERENTE: {numero(texto)}")
        if oficial is not None:
            igual = abs(valor - oficial) <= 0.501
            divergencias += not igual
            avisos.append("portal OK" if igual else f"PORTAL DIFERENTE: {oficial}")
        print(f"  {grupo:16} {numero(valor):>5}%  ± {numero(margem):>4}  {'; '.join(avisos)}")
        saida.append([descricao, unidade, grupo, ponto(valor), ponto(margem),
                      "limite máximo" if len(partes) > 1 else "planilha",
                      ponto(texto), "" if oficial is None else oficial, "; ".join(avisos)])

print("\nBase de usuários de 9 a 17 anos")
for unidade, codigo in [("criancas", "E1"), ("pais", "C1")]:
    print(f"  planilha de {unidade}: {base(unidade, codigo) / 1e6:.2f} milhões".replace(".", ","))

with open(SAIDA, "w", encoding="utf-8", newline="") as arquivo:
    escritor = csv.writer(arquivo, lineterminator="\n")
    escritor.writerow(["indicador", "unidade", "grupo", "percentual", "margem_pp",
                       "tipo_margem", "minuta", "portal_cetic", "situacao"])
    escritor.writerows(saida)

print(f"\nValores da minuta diferentes da planilha: {erros_minuta}")
print(f"Valores da planilha de pais diferentes do portal: {divergencias}")
if divergencias:
    print("ATENÇÃO: não cite a planilha de pais antes de resolver essa diferença.")
print(f"Resultados gravados em {SAIDA}")