# Calculadora em Python

# Desenvolva uma calculadora em Python com tudo que você aprendeu nos capítulos até aqui no curso. 
# A solução será apresentada no próximo capítulo!

print("\n******************* Calculadora em Python *******************")


print("Selecione o número da operação desejada:")

print("1 - Subtração")
print("2 - Soma")
print("3 - Multiplicação")
print("4 - Divisão")

opcao = int(input("Digite sua opção (1/2/3/4): "))

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

if opcao == 1:
	print(f"{num1} - {num2} = {num1 - num2}")

elif opcao == 2:
	print(f"{num1} + {num2} = {num1 + num2}")

elif opcao == 3:
	print(f"{num1} * {num2} = {num1 * num2}")

elif opcao == 4:
	if num2 != 0:
		print(f"{num1} / {num2} = {num1 / num2}")
	else:
		print("Erro: Não é possivel dividir por zero!")


else:
	print("Opção inválida!")