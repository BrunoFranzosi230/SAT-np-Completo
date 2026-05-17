# SAT — Problema de Satisfatibilidade Booleana
## Instruções de Execução

---

### Pré-requisitos

- Python 3 instalado (versão 3.6 ou superior)
- Não é necessário instalar nenhuma biblioteca extra

---

### Como executar

1. Salve o arquivo `sat_solver.py` em qualquer pasta do computador
2. Abra o terminal (ou o Prompt de Comando no Windows)
3. Navegue até a pasta onde salvou o arquivo:
   ```
   cd caminho/para/a/pasta
   ```
4. Execute o script:
   ```
   python sat_solver.py
   ```
   ou, dependendo da instalação:
   ```
   python3 sat_solver.py
   ```

---

### O que o programa faz

O programa demonstra o **Problema SAT** usando força bruta.
Ele executa 3 exemplos automaticamente:

| Exemplo | Descrição                        | Resultado esperado |
|---------|----------------------------------|--------------------|
| 1       | Fórmula com 3 variáveis          | SATISFATÍVEL       |
| 2       | Fórmula com contradição direta   | INSATISFATÍVEL     |
| 3       | Fórmula com 4 variáveis (2⁴=16)  | SATISFATÍVEL       |

---

### Saída esperada no terminal

```
==========================================================
   SAT SOLVER — Demonstração com Força Bruta
==========================================================

EXEMPLO 1 — Fórmula Satisfatível (3 variáveis)
----------------------------------------------------------
Fórmula: (x1 ∨ x2) ∧ (¬x1 ∨ x3) ∧ (¬x2 ∨ ¬x3)

  Número de variáveis : 3
  Combinações testadas: 8 (2^3)

  Tentativa  1: [x1=V, x2=V, x3=V] → ✗ não satisfaz
  Tentativa  2: [x1=V, x2=V, x3=F] → ✗ não satisfaz
  Tentativa  3: [x1=V, x2=F, x3=V] → ✓ SATISFAZ

  SATISFATÍVEL! Atribuição encontrada:
   x1 = Verdadeiro
   x2 = Falso
   x3 = Verdadeiro

...
```

---

### Representação das fórmulas no código

A fórmula é representada como lista de cláusulas em **CNF (Forma Normal Conjuntiva)**:
- Número **positivo** (ex: `1`) → variável x1 direta
- Número **negativo** (ex: `-1`) → negação de x1 (¬x1)

Exemplo:
```python
variaveis = [1, 2, 3]
clausulas = [
    [1, 2],    # x1 OU x2
    [-1, 3],   # NÃO x1 OU x3
    [-2, -3],  # NÃO x2 OU NÃO x3
]
```

---

### Arquivos entregues

| Arquivo                  | Descrição                              |
|--------------------------|----------------------------------------|
| `sat_solver.py`          | Código-fonte em Python                 |
| `SAT_Apresentacao.pptx`  | Slides da apresentação (8 slides)      |
| `INSTRUCOES.md`          | Este arquivo de instruções             |