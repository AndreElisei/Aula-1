valor = int(input('Digite o valor do saque: '))

n100 = valor // 100
resto = valor % 100
n50 = resto // 50
resto = resto % 50
n20 = resto // 20
resto = resto % 20
n10 = resto // 10
resto = resto % 10
n5 = resto // 5
resto = resto % 5
n2 = resto // 2
n1 = resto % 2

print(f'Notas de R$ 100: {n100}')
print(f'Notas de R$ 50: {n50}')
print(f'Notas de R$ 20: {n20}')
print(f'Notas de R$ 10: {n10}')
print(f'Notas de R$ 5: {n5}')
print(f'Notas de R$ 2: {n2}')
print(f'Notas de R$ 1: {n1}')