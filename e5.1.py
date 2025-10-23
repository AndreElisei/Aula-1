nome = input('Digite seu nome: ')
matricula = input('Digite sua matricula: ')
ano = matricula[0]+matricula[1]
semestre = matricula[2]
colocacao = matricula[3]+matricula[4]+matricula[5]
print(f'{nome}, você entrou no {semestre}ª semestre do ano de 20{ano} e ficou em {colocacao}º lugar no vestibular')