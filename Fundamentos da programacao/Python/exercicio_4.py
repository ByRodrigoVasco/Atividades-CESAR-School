nome = str(input("Digite seu nome: "))
contador = 0
notatoal = 0

while contador < 10:
    nota = float(input(f"Digite a nota {contador + 1} do aluno {nome}: "))

    notatoal += nota
    contador += 1

media = notatoal / contador

print(f"\nA média do aluno {nome} é: {media:.2f}")

if media >= 7:
    print(f"O aluno {nome} foi aprovado!")
else:
    print(f"O aluno {nome} foi reprovado!")