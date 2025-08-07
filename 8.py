#8.	Faça um Programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês.#
r = int(input("insira quanto vc ganha"))
h = int(input("insira o total de horas trabalhadas"))
d = r * h
print(f'o salario do mês é: R$ {d},00')