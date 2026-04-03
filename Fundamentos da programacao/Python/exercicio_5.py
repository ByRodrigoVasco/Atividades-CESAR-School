nome = str(input("Digite seu nome: "))
contador = 0
notaTotal = 0
quantidadeDeNotas = int(input("Digite a quantidade de notas do aluno: "))

while contador < quantidadeDeNotas:
    nota = float(input(f"Digite a nota {contador + 1} do aluno {nome}: "))

    if nota < 0 or nota > 10:
        print("Nota inválida! Digite uma nota entre 0 e 10.")
        continue

    notaTotal += nota
    contador += 1

media = notaTotal / contador

print(f"\nA média do aluno {nome} é: {media:.2f}")

if media >= 7:
    print(f"O aluno {nome} foi aprovado!")
elif media >= 3 and media < 7:
    print(f"O aluno {nome} está de recuperação!")
else:
    print(f"O aluno {nome} foi reprovado!")

    