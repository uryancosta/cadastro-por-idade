print('Olá')
nome = input('Qual o seu nome? ')
print(f'Prazer em te conhecer,', nome)
idade = int(input('Quantos anos você tem? '))
peso = float(input('Qual o seu peso? '))
print('Cadastro Realizado!')

print('===RELATÓRIO===')
print('Nome: ', nome)
print('Idade: ', idade)
print('Peso: ', peso)

if idade>15:
    print('APTO a Praticar esportes')
elif peso>40:
    print('não está APTO')
else:
    print('Não está APTO')