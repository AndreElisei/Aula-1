numero = int(input('Digite um numero inteiro para passarmos para horas minutos e segundos: '))
horas = numero // 3600
minutos = (numero - horas*3600)//60
segundos = numero - horas*3600 - minutos*60
print(f'{horas:02d}:{minutos:02d}:{segundos:02d}')
