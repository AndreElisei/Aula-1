numero = int(input('Digite o numero de dias que deseja a conversão para semanas e dias: '))
semanas = numero // 7
dias = numero % 7
print(f'{numero} corresponde a {semanas} semanas e {dias} dias')
