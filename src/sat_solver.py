from itertools import product


def checa_clausula(clausula, valores):
    for literal in clausula:
        var = abs(literal)
        val = valores[var]
        if literal < 0:
            val = not val
        if val:
            return True
    return False

def checa_formula(clausulas, valores):
    for clausula in clausulas:
        if not checa_clausula(clausula, valores):
            return False
    return True

def resolver(variaveis, clausulas):
    # testa todas as combinações possíveis de True/False
    for combinacao in product([True, False], repeat=len(variaveis)):
        valores = {variaveis[i]: combinacao[i] for i in range(len(variaveis))}
        if checa_formula(clausulas, valores):
            return valores
    return None

def mostrar_formula(variaveis, clausulas):
    partes = []
    for clausula in clausulas:
        literais = []
        for l in clausula:
            v = abs(l)
            literais.append(f"¬x{v}" if l < 0 else f"x{v}")
        partes.append("(" + " ∨ ".join(literais) + ")")
    return " ∧ ".join(partes)

def rodar_exemplo(titulo, variaveis, clausulas):
    print(f"\n{titulo}")
    print(f"Fórmula: {mostrar_formula(variaveis, clausulas)}")
    print(f"Combinações testadas: 2^{len(variaveis)} = {2**len(variaveis)}")

    resultado = resolver(variaveis, clausulas)

    if resultado:
        print("Resultado: SATISFATÍVEL")
        for var, val in resultado.items():
            print(f"  x{var} = {'Verdadeiro' if val else 'Falso'}")
    else:
        print("Resultado: INSATISFATÍVEL")

#====================================================================
#====================================================================

if __name__ == "__main__":
    print("==========================================================")
    print("   SAT SOLVER — Demonstração com Força Bruta")
    print("==========================================================")

    # Exemplo 1 — fórmula satisfatível com 3 variáveis
    rodar_exemplo(
        "EXEMPLO 1 — Fórmula Satisfatível (3 variáveis)",
        variaveis=[1, 2, 3],
        clausulas=[
            [1, 2],    # x1 ou x2
            [-1, 3],   # não x1 ou x3
            [-2, -3],  # não x2 ou não x3
        ]
    )

    # Exemplo 2 — contradição direta (insatisfatível)
    rodar_exemplo(
        "EXEMPLO 2 — Contradição Direta (Insatisfatível)",
        variaveis=[1],
        clausulas=[
            [1],   # x1 precisa ser verdadeiro
            [-1],  # x1 precisa ser falso — impossível
        ]
    )

    # Exemplo 3 — fórmula com 4 variáveis (16 combinações)
    rodar_exemplo(
        "EXEMPLO 3 — Fórmula com 4 Variáveis (2⁴=16)",
        variaveis=[1, 2, 3, 4],
        clausulas=[
            [1, 2, -3],
            [-1, 3, 4],
            [2, -3, -4],
            [-2, -1, 3],
        ]
    )