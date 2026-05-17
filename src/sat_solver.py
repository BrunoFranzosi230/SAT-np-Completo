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

