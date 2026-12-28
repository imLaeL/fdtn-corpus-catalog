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
<<<<<<< HEAD
python recortes_tic_kids.py
```



4. Para sair do venv

```
=======
>>>>>>> 54a90c581a95c95eb5e75aaff21a3adb2f1b92fe
deactivate
```

5. Saída esperada

```bash
<<<<<<< HEAD
Todas as fontes Total de fontes: 70 Para pais: 30 Para pais, em português: 23 Para pais, sobre IA: 6 Para pais, em português e sobre IA: 4 ['br-cert-cartilha', 'br-cert-fasciculos', 'br-secom-guia-telas', 'br-mjsp-guia-ia']
=======
Erros de validação: 0
>>>>>>> 54a90c581a95c95eb5e75aaff21a3adb2f1b92fe

Só corpus_usuario Total de fontes: 29 Para pais: 25 Para pais, em português: 21 Para pais, sobre IA: 4 Para pais, em português e sobre IA: 4 ['br-cert-cartilha', 'br-cert-fasciculos', 'br-secom-guia-telas', 'br-mjsp-guia-ia']
```
