# importação de bibliotecas
from math import sqrt, factorial

print('='*30)
print("Operações Matemáticas")
print('='*30)

# entrada de dados
n = int(input("Digite um número inteiro: "))

# operações matemáticas
dobro = n * 2
triplo = n * 3
quadrado = n ** 2
raiz_quadrada = sqrt(n)
fatorial = factorial(n)

# exibição dos resultados
print()
print(f"O dobro de {n} é: {dobro}")
print(f"O triplo de {n} é: {triplo}")
print(f"O quadrado de {n} é: {quadrado}")
print(f"A raiz quadrada de {n} é: {raiz_quadrada:.4f}")
print(f"O fatorial de {n} é: {fatorial}")
print()