print('='*30)
print("Cálculo do IMC")
print('='*30)

# entrada de dados
paciente = input("Nome do paciente................: ")
peso = float(input("Peso do paciente em kg..........: "))
altura = float(input("Altura do paciente em metros....: "))

# cálculo do IMC
imc = peso / (altura ** 2)

if imc < 18.5:
    classificacao = "Abaixo do peso"
if (imc >= 18.5) and (imc < 25):
    classificacao = "Peso normal"
if (imc >= 25) and (imc < 30):
    classificacao = "Sobrepeso"
if (imc >= 30) and (imc < 40):
    classificacao = "Obesidade"
if imc >= 40:
    classificacao = "Obesidade grave"

# exibição do resultado
print()
print(f'Paciente.....: {paciente}')
print(f'Peso.........: {peso:.2f} kg')
print(f'Altura.......: {altura:.2f} m')
print(f"Valor do IMC.: {imc:.2f}")
print(f"Classificação: {classificacao}")
print()