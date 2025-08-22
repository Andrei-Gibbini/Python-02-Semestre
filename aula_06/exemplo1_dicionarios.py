'''
Dicionários

Criar um dicionário com informações sobre uma pessoa

construtor: dict()

Sintaxe:
nome = {"chave" : valor}
'''

#Criando o dicionário
pessoa = {
    "nome":"João",
    "idade": 30,
    "cidade":"São Paulo"
}

#imprimindo o dicionário pessoa -> print(nome)
print(pessoa)

#acessando um elemento através da chave -> print(f'texto: {nome["elemento"]'})
print(f'nome: {pessoa["nome"]}')

#adicionando um novo elemento ao dicionário -> nome["elemento"] = "conteúdo"
pessoa["profissão"] = "Desenvolvedor"
print(pessoa)

#alterando um valor de uma chave -> nome[elemento] = novo valor
pessoa["idade"] = 40
print(f'Nova idade: {pessoa["idade"]}')

print(pessoa)

#removendo um elemento do dicionário -> del
del pessoa["cidade"]

print(pessoa)