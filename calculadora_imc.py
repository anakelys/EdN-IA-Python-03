peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))

imc = peso / (altura ** 2)

if imc < 18.5:
    clasificacao = "Abaixo do peso"
elif 18.5 <= imc < 25:
    clasificacao = "Peso normal"
elif 25 <= imc < 30:
    clasificacao = "Sobrepeso"
else:
    clasificacao = "Obeso"

print(f"IMC: {imc:.2f} - {clasificacao}")