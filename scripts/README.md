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

```bash
Todas as fontes Total de fontes: 70 Para pais: 30 Para pais, em português: 23 Para pais, sobre IA: 6 Para pais, em português e sobre IA: 4 ['br-cert-cartilha', 'br-cert-fasciculos', 'br-secom-guia-telas', 'br-mjsp-guia-ia']
Erros de validação: 0

Só corpus_usuario Total de fontes: 29 Para pais: 25 Para pais, em português: 21 Para pais, sobre IA: 4 Para pais, em português e sobre IA: 4 ['br-cert-cartilha', 'br-cert-fasciculos', 'br-secom-guia-telas', 'br-mjsp-guia-ia']
```
