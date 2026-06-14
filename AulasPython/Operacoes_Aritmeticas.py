print('='*30)
print("Operações Aritméticas")
print('='*30)

# entrada de dados
a = int(input("a: "))
b = int(input("b: "))

# operações aritméticas
soma = a + b
subtracao = a - b
multiplicacao =  a * b
divisao = a / b
divisao_inteira = a // b
resto =  a % b

# saída de dados
print("\nResultados:\n")
print(f'{a} + {b} = {soma}')
print(f'{a} - {b} = {subtracao}')
print(f'{a} x {b} = {multiplicacao}')
print(f'{a} / {b} = {divisao}')
print(f'{a} // {b} = {divisao_inteira}')
print(f'{a} % {b} = {resto}')
print()