# Como usar os scripts



1. Instalar biblioteca
   No windows

```bash
python -m venv venv
venv/Scripts/Activate.ps1
pip install jsonschema
pip install openpyxl
```

       No Linux / Mac

```bash
python -m venv venv
source venv/bin/activate
pip install jsonschema
pip install openpyxl
```

2. Executar o script conferir_catalogo.py

```bash
python conferir_catalogo.py
```

3. Executar o script recortes_tic_kids.py

```bash
python recortes_tic_kids.py
```



4. Para sair do venv

```
deactivate
```

5. Saída esperada

- conferir_catalogo.py
```bash
Todas as fontes Total de fontes: 70 Para pais: 30 Para pais, em português: 23 Para pais, sobre IA: 6 Para pais, em português e sobre IA: 4 ['br-cert-cartilha', 'br-cert-fasciculos', 'br-secom-guia-telas', 'br-mjsp-guia-ia']
Erros de validação: 0

Só corpus_usuario Total de fontes: 29 Para pais: 25 Para pais, em português: 21 Para pais, sobre IA: 4 Para pais, em português e sobre IA: 4 ['br-cert-cartilha', 'br-cert-fasciculos', 'br-secom-guia-telas', 'br-mjsp-guia-ia']
```
- recortes_tic_kids.py
```bash
Quando o indicador soma duas respostas, a margem é um limite máximo.

B3 Usa IA generativa para procurar informações
  Total             42,4%  ±  3,9
  Rural             34,3%  ±  9,8
  De 9 a 10 anos    17,4%  ±  7,8  minuta OK
  De 11 a 12 anos   33,3%  ±  8,7
  De 13 a 14 anos   47,6%  ±  7,7
  De 15 a 17 anos   60,4%  ±  8,2  minuta OK
E3A Pais ensinam jeitos seguros (sempre/quase sempre)
  Total             55,4%  ±  8,6
  Rural             53,4%  ± 18,8
  De 9 a 10 anos    72,2%  ± 19,2  minuta OK
  De 11 a 12 anos   59,5%  ± 15,9
  De 13 a 14 anos   56,9%  ± 13,4
  De 15 a 17 anos   41,2%  ± 15,4  minuta OK
E3A Sentam junto, sem participar (sempre/quase sempre)
  Total             35,5%  ±  7,0  minuta OK
  Rural             34,6%  ± 12,1
  De 9 a 10 anos    34,5%  ± 13,8
  De 11 a 12 anos   44,0%  ± 15,1
  De 13 a 14 anos   33,9%  ± 11,2
  De 15 a 17 anos   31,7%  ± 13,8
E3A Sentam junto, participando (sempre/quase sempre)
  Total             25,1%  ±  4,9  minuta OK
  Rural             27,0%  ±  9,5
  De 9 a 10 anos    25,4%  ±  9,0
  De 11 a 12 anos   37,5%  ± 12,2
  De 13 a 14 anos   24,8%  ±  8,2
  De 15 a 17 anos   17,3%  ±  7,5
E1 Pais não sabem nada das atividades on-line
  Total              9,6%  ±  3,1
  Rural             10,3%  ±  6,2
  De 9 a 10 anos     5,0%  ±  3,4
  De 11 a 12 anos    5,6%  ±  3,7
  De 13 a 14 anos    5,9%  ±  3,7
  De 15 a 17 anos   17,5%  ±  9,5  minuta OK
G11 Já pediram foto ou vídeo sem roupa
  Total              4,4%  ±  2,8
  Rural              2,5%  ±  2,2
  De 11 a 12 anos    1,5%  ±  2,3
  De 13 a 14 anos    0,8%  ±  0,7
  De 15 a 17 anos    8,6%  ±  6,3  minuta OK
D4 Primeiro resultado é sempre a melhor fonte
  Total             43,0%  ±  5,3  minuta OK
  Rural             36,3%  ±  9,8
  De 11 a 12 anos   33,4%  ±  7,1
  De 13 a 14 anos   46,3%  ±  8,4
  De 15 a 17 anos   46,8%  ±  8,6
C1 Uso seguro, segundo os pais: sim
  Total             78,9%  ±  5,0  minuta OK; PORTAL DIFERENTE: 76
  Rural             56,4%  ± 13,1
  De 9 a 10 anos    81,8%  ± 12,4
  De 11 a 12 anos   76,3%  ±  8,4
  De 13 a 14 anos   76,7%  ±  6,4
  De 15 a 17 anos   80,1%  ± 10,7
C1 Uso seguro, segundo os pais: não
  Total             17,8%  ±  4,6  minuta OK; PORTAL DIFERENTE: 21
  Rural             34,3%  ± 14,6  minuta OK; PORTAL DIFERENTE: 26
  De 9 a 10 anos    16,4%  ± 11,6
  De 11 a 12 anos   20,2%  ±  8,4
  De 13 a 14 anos   19,0%  ±  6,5
  De 15 a 17 anos   16,6%  ±  8,9
F Pais usam bloqueio ou filtro de sites
  Total             34,1%  ±  6,0  PORTAL DIFERENTE: 33
  Rural             20,2%  ±  9,8
  De 9 a 10 anos    53,1%  ± 20,8  PORTAL DIFERENTE: 47
  De 11 a 12 anos   46,5%  ± 10,2  PORTAL DIFERENTE: 44
  De 13 a 14 anos   35,4%  ±  7,6  PORTAL DIFERENTE: 36
  De 15 a 17 anos   13,4%  ±  8,4  minuta OK; PORTAL DIFERENTE: 16
D5 Fonte: familiares ou amigos
  Total             54,4%  ±  9,8  minuta OK; PORTAL DIFERENTE: 48
  Rural             47,5%  ± 14,1
  De 9 a 10 anos    59,1%  ± 19,4
  De 11 a 12 anos   53,9%  ± 12,6
  De 13 a 14 anos   48,9%  ±  9,1
  De 15 a 17 anos   55,3%  ± 19,5
D5 Fonte: mídia tradicional
  Total             44,0%  ±  9,8  minuta OK; PORTAL DIFERENTE: 42
  Rural             35,4%  ± 13,6
  De 9 a 10 anos    31,6%  ± 19,9
  De 11 a 12 anos   50,9%  ± 11,0
  De 13 a 14 anos   47,5%  ±  8,1
  De 15 a 17 anos   45,4%  ± 23,9
D5 Fonte: a própria criança ou adolescente
  Total             43,6%  ±  6,9  minuta OK; PORTAL DIFERENTE: 50
  Rural             54,9%  ± 12,1
  De 9 a 10 anos    36,6%  ± 20,8
  De 11 a 12 anos   54,3%  ± 10,8
  De 13 a 14 anos   58,9%  ±  9,8
  De 15 a 17 anos   31,5%  ± 16,1
D5 Fonte: governo
  Total             22,6%  ±  4,9  minuta OK; PORTAL DIFERENTE: 25
  Rural             26,7%  ± 13,1
  De 9 a 10 anos    13,8%  ±  9,8
  De 11 a 12 anos   34,7%  ± 10,8
  De 13 a 14 anos   28,7%  ±  9,0
  De 15 a 17 anos   16,9%  ± 10,5
D5 Fonte: organizações da sociedade civil
  Total             16,7%  ±  4,1  minuta OK; PORTAL DIFERENTE: 19
  Rural             24,8%  ± 13,5
  De 9 a 10 anos    12,9%  ±  9,9
  De 11 a 12 anos   28,7%  ± 11,6
  De 13 a 14 anos   18,7%  ±  5,9
  De 15 a 17 anos   10,5%  ±  7,3

Base de usuários de 9 a 17 anos
  planilha de criancas: 24,59 milhões
  planilha de pais: 25,00 milhões

Valores da minuta diferentes da planilha: 0
Valores da planilha de pais diferentes do portal: 13
Resultados gravados em recortes_tic_kids.csv
```
