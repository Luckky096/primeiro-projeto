# Programa de calculo de média de notas
# Autor: Lucas Moraes Sandrini

# Entrada
nome = input("Digite o nome do aluno:")
nota1 = float(input("Digite a primeira nota:"))
nota2 = float(input("Digite a segunda nota:"))

# Processamento
media = (nota1+nota2)/2

# Saida
print(f"Aluno: {nome}")
print(f"Média: {media:.2f}")

if media >=7:
    print("Aprovado")
else:
    print("Reprovado")