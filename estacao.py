def estacao_refinada(dia, mes):
    if (mes == 12 and dia >= 22) or mes in [1, 2] or (mes == 3 and dia <= 19):
        return "Verão"
    elif (mes == 3 and dia >= 20) or mes in [4, 5] or (mes == 6 and dia <= 20):
        return "Outono"
    elif (mes == 6 and dia >= 21) or mes in [7, 8] or (mes == 9 and dia <= 22):
        return "Inverno"
    elif (mes == 9 and dia >= 23) or mes in [10, 11] or (mes == 12 and dia <= 21):
        return "Primavera"
    else:
        return "Data inválida"

# Entrada do usuário
print("=== Descubra a Estação do Ano ===")
dia = int(input("Informe o dia (1-31): "))
mes = int(input("Informe o mês (1-12): "))

# Chamada das funções
print("\n>> Resultado:")
print("Versão Refinada :", estacao_refinada(dia, mes))