# 🧮 Atividade Prática 03 — Lógica de Programação em Python

Este repositório contém a resolução das sete atividades práticas propostas no curso da **Associação Escola da Nuvem**, desenvolvidas em **Python**.  
Cada exercício aborda um conceito fundamental de lógica, operadores e estruturas condicionais.

---

## 📘 Exercícios

### [1️⃣ Área da Circunferência ](./area_circunferencia.py)
Calcula a área de uma circunferência a partir do raio informado pelo usuário.  
A fórmula utilizada é:  


A = π × r²


Considerando π = 3.14159265.  

- **Entrada:** valor do raio (float)  
- **Saída:** área com quatro casas decimais  

---

### [2️⃣ Classificador de Idade](./classificador_idade.py)
Classifica a idade informada pelo usuário em uma das categorias:  

- Criança (0–12 anos)  
- Adolescente (13–17 anos)  
- Adulto (18–59 anos)  
- Idoso (60 anos ou mais)  

- **Entrada:** idade (inteiro)  
- **Saída:** categoria correspondente  

---

### [3️⃣ Calculadora de IMC](./calculadora_imc.py)
Calcula o Índice de Massa Corporal (IMC) e exibe a classificação conforme a faixa:  

- < 18.5 → Abaixo do peso  
- 18.5 – 24.9 → Peso normal  
- 25.0 – 29.9 → Sobrepeso  
- ≥ 30.0 → Obeso  

- **Entrada:** peso (kg) e altura (m)  
- **Saída:** valor do IMC e classificação  

---

### [4️⃣ Conversor de Temperatura](./conversor_temperatura.py)
Converte temperaturas entre as escalas Celsius (°C), Fahrenheit (°F) e Kelvin (K).  
O usuário informa o valor e as unidades de origem e destino.  

- **Entrada:** temperatura, unidade de origem e unidade de destino  
- **Saída:** valor convertido com o símbolo correspondente  

---

### [5️⃣ Verificador de Ano Bissexto](./verificador_ano_bissexto.py)
Determina se um ano é bissexto.  

**Regras:**  
- Divisível por 4 → bissexto  
- Exceto se divisível por 100 → não bissexto  
- Exceto se divisível por 400 → bissexto novamente  

- **Entrada:** ano (inteiro)  
- **Saída:** mensagem informando se é ou não bissexto  

---

### [6️⃣ Calculadora de Comissão](./calculadora_comissao.py)
Calcula o total a receber de um vendedor, considerando salário fixo e comissão de 15% sobre as vendas.  

- **Entrada:** nome do vendedor, salário fixo e total de vendas (float)  
- **Saída:** nome e total a receber, com duas casas decimais  

---

### [7️⃣ Calculadora da Média](./calculadora_media.py)
Calcula a média ponderada de quatro notas com pesos 2, 3, 4 e 1.  

**Regras:**  
- Média ≥ 7.0 → Aluno aprovado.  
- Média < 5.0 → Aluno reprovado.  
- Média entre 5.0 e 6.9 → Aluno em exame.  

Se o aluno estiver em exame, lê a nota do exame, recalcula a média final e exibe o novo resultado.  

- **Entrada:** quatro notas (float)  
- **Saída:** média, situação do aluno e média final (se houver exame), com uma casa decimal
