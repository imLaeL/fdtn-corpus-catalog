# Como usar o script



1. Instalar biblioteca
   
   No windows

```bash
python -m venv venv
venv/Scripts/Activate.ps1
pip install jsonschema
```

       No Linux / Mac

```bash
python -m venv venv
source venv/bin/activate
pip install jsonschema
```

2. Executar o script

```bash ```
python conferir_catalogo.py
```

3. Para sair do venv

```bash ```
deactivate
```

4. Saída esperada

```bash ```
Erros de validação: 0

Todas as fontes
  Total de fontes: 70
  Para pais: 30
  Para pais, em português: 23
  Para pais, sobre IA: 6
  Para pais, em português e sobre IA: 4
    ['br-cert-cartilha', 'br-cert-fasciculos', 'br-secom-guia-telas', 'br-mjsp-guia-ia']

Só corpus_usuario
  Total de fontes: 29
  Para pais: 25
  Para pais, em português: 21
  Para pais, sobre IA: 4
  Para pais, em português e sobre IA: 4
    ['br-cert-cartilha', 'br-cert-fasciculos', 'br-secom-guia-telas', 'br-mjsp-guia-ia']
```


