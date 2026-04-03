primeiroNumero = int(input("Digite o primeiro numero: "))

segundoNumero = int(input("Digite o segundo numero: "))

igualdade = bool(primeiroNumero = segundoNumero)
primeiroMaior = bool(primeiroNumero > segundoNumero)
segundoMaior = bool(segundoNumero > primeiroMaior)


print("\n------Resultado-------")
print(f"É {igualdade} que os dois números são iguais!")
print(f"É {primeiroMaior} o primeiro número é maior que o segundo!")
print(f"É {segundoMaior} que o segundo numero maior que o primeiro!")
