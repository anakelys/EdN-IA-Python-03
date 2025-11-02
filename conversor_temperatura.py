print("=== Conversor de Temperatura ===")
print("Escolha as Escalas:")
print("1 - Kelvin")
print("2 - Fahrenheit")
print("3 - Celsius")

# Entradas do usuário
origem = int(input("Digite a escala de origem: "))
destino = int(input("Digite a escala de conversão: "))
temperatura = float(input("Digite a temperatura: "))

# Conversões com print direto
if origem == 1 and destino == 2:  # Kelvin → Fahrenheit
    print(f"Resultado: {(temperatura - 273) * 1.8 + 32:.2f} °F")
elif origem == 1 and destino == 3:  # Kelvin → Celsius
    print(f"Resultado: {temperatura - 273:.2f} °C")
elif origem == 2 and destino == 1:  # Fahrenheit → Kelvin
    print(f"Resultado: {(temperatura - 32) / 1.8 + 273:.2f} °K")
elif origem == 2 and destino == 3:  # Fahrenheit → Celsius
    print(f"Resultado: {(temperatura - 32) / 1.8:.2f} °C")
elif origem == 3 and destino == 1:  # Celsius → Kelvin
    print(f"Resultado: {temperatura + 273:.2f} °K")
elif origem == 3 and destino == 2:  # Celsius → Fahrenheit
    print(f"Resultado: {(temperatura * 1.8) + 32:.2f} °F")
else:
    print("Opção inválida de conversão!")


