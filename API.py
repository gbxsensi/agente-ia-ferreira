import requests

cep = input("Digite o seu CEP (sem traços, ou pontos e vírgulas)")

url = f"https://viacep.com.br/ws/{cep}/json/"

dados = requests.get(url)

endereco = dados.json()

print(f"Você mora na rua {endereco["logradouro"]}, no bairro {endereco["bairro"]}")