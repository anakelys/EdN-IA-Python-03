
nome_vendedor = str(input("Digite o nome do vendedor: "))
salario = float(input("Digite o salário fixo: ")) 
vendas = float(input("Digite o total de vendas: "))

# Calcula o total a receber (salário + 15% das vendas)
montante = (vendas * 0.15) + salario

# Exibe o resultado formatado com duas casas decimais
print(f"O vendedor {nome_vendedor} recebe R$ {montante:.2f}")

