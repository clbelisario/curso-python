texto = input("Introduza uma sequência de números inteiros: ")
numeros = [int(numero) for numero in texto.split()]

if numeros:
    media = sum(numeros) / len(numeros)
    print(f"A média é: {media:.2f}")
else:
    print("Introduza pelo menos um número.")
