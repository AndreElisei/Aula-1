saque = int(input('Digite o valor que deseja sacar: '))
nota_100 = saque // 100
nota_50 = (saque - nota_100 * 100) // 50
nota_20 = (saque - nota_100 * 100 - nota_50 * 50) // 20
nota_10 = (saque - nota_100 * 100 - nota_50 * 50 - nota_20 * 20) // 10
nota_5 = (saque - nota_100 * 100 - nota_50 * 50 - nota_20 * 20 - nota_10 * 10) // 5
nota_2 = (saque - nota_100 * 100 - nota_50 * 50 - nota_20 * 20 - nota_10 * 10 - nota_5 * 5) // 2
nota_1 = (saque - nota_100 * 100 - nota_50 * 50 - nota_20 * 20 - nota_10 * 10 - nota_5 * 5 - nota_2 * 2)
print(f'Notas de R$ 100: {nota_100}\nNotas de R$ 50: {nota_50}\nNotas de R$ 20: {nota_20}\nNotas de R$ 10: {nota_10}\nNotas de R$ 5: {nota_5}\nNotas de R$ 2: {nota_2}\nNotas de R$ 1: {nota_1}')
