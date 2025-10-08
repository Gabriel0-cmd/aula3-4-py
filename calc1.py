print("-------Calculadora--------")
n1 = float(input("Informe um número: "))
n2 = float(input("Informe um número: "))

operador = input("Informe o operador (+,-,/,*)")

if operador == '+':
    resultado = n1 + n2

elif operador == '-':
    resultado = n1 - n2

elif operador == '*':
    resultado = n1 * n2

elif operador == '/':
    resultado = n1 +n2

if(n2 == 0):
    print("Não pode dividir por zero")
else:
    resultado = n1 / n2
    print("A divisão é: ", resultado)

print(f"Resultado: {resultado}")