nome = input('Digite a matricula do aluno: ')
matricula = int(input('Digite a matrícula do aluno: '))
ano = 2000 + matricula // 10000
semAno = matricula % 10000
semestre = semAno // 1000
colocacao = semAno % 1000
print(f'Nome: {nome}\nAno: {ano}\nSemestre: {semestre}\nColocação: {colocacao}')