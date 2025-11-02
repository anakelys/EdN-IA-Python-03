num1 = float(input("Digite uma nota: "))
num2 = float(input("Digite uma nota: "))
num3 = float(input("Digite uma nota: "))
num4 = float(input("Digite uma nota: "))

media = ((num1 * 2) + (num2 * 3) + (num3 * 4) + (num4 * 1)) / 10

print(f"Média: {media:.1f}")

if media >= 7.0:
    print("Aluno aprovado")
elif 5.0 <= media <= 6.9:
    print("Aluno em exame")
    exame = float(input("Digite a nota do exame: "))

    print(f"\nNota obtida: {exame:.1f}")

    media_final = (media + exame) / 2
    
    if media_final >= 5.0:
        print("Aluno aprovado")
    else:
        print("Aluno reprovado")
    print(f"Media final: {media_final:.1f}")
else:
    print("Aluno Reprovado")