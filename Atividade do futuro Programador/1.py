#atividade1

# nome = input("Digite seu nome: ")
# sobre_nome = input("Digite seu sobre nome: ")

# print("Digite seu nome completo é: "+nome + " " + sobre_nome)

#atividade2

# nome = input("Digite seu nome: ")
# idade = int(input("Digite sua idade: "))

# print ("Seu nome é " + nome + "Sua idade é " + str (idade) +"anos")

# atividade3

# nome = "Ana"
# sobrenome = "Perim"
# empresa = "EmpresaXis"

# email = f"{nome.lower()}.{sobrenome.lower()}@{empresa.lower()}.com.br"

# print(email)
# explicando
# lower() → deixa tudo em letras minúsculas
# f"" → facilita juntar texto com variáveis

# atividade4

# palavra = "otorrinolaringologista"

# # As 3 últimas letras
# print("3 últimas letras:", palavra[-3:])

# # Da primeira até a oitava posição
# print("Da 1ª até a 8ª posição:", palavra[:8])

# # Palavra invertida
# print("Palavra invertida:", palavra[::-1])

# # De três em três caracteres
# print("De três em três caracteres:", palavra[::3])

# atividade5

# codigo = "PROD-2024-XYZ"

# # Tipo do produto
# tipo_produto = codigo[:4]

# # Ano
# ano = codigo[5:9]

# print("Tipo do produto:", tipo_produto)
# print("Ano:", ano)

# atividade6

# nome = "   maria silva   "

# nome_formatado = nome.strip().title()

# print(nome_formatado)

# atividade7

# texto = ("Curso de integração de sistemas")
# if texto.endswith("integração"):
#     print("não tem")
# else:
#     print("tem")

# atividade8

# mensagem = "Erro 401 - acesso negado"

# # Substituindo "401" por "403"
# mensagem_corrigida = mensagem.replace("401", "403")

# print(mensagem_corrigida)

# atividade9

# frase = "Integração é essencial"

# # Quantidade total de caracteres
# total_caracteres = len(frase)

# # Quantas vezes a letra "e" aparece
# quant_e = frase.count("e")

# print("Total de caracteres:", total_caracteres)
# print("Quantidade de 'e':", quant_e)

# atividade10

# nome_completo = "Carlos Eduardo Silva"

# # Separar o nome em partes
# partes = nome_completo.split()

# # Primeiro nome em minúsculo
# primeiro = partes[0].lower()

# # Último nome em minúsculo
# ultimo = partes[-1].lower()

# # Montar o nome de usuário
# usuario = f"{primeiro}.{ultimo}"

# print(usuario)

# # atividade11

# # Frases originais
# frase1 = "Esse sistema é muito ruim"
# frase2 = "Eu odeio me exercitar"
# frase3 = "Estou péssimo hoje!"

# # Lista de palavras negativas
# palavras_negativas = ["ruim", "odeio", "péssimo"]

# # Função para substituir palavras negativas
# def censurar(frase):
#     for palavra in palavras_negativas:
#         frase = frase.replace(palavra, "***")
#     return frase

# # Aplicando a função nas frases
# print(censurar(frase1))
# print(censurar(frase2))
# print(censurar(frase3))

# atividade12

# frase = "Python é simples e poderoso"

# # Separar a frase em palavras
# palavras = frase.split()

# # Contar quantas palavras existem
# quantidade = len(palavras)

# print("Quantidade de palavras:", quantidade)

# atividade13

# cpf = "12345678900"

# # Formatar o CPF
# cpf_formatado = cpf[:3] + ".***.***-" + cpf[-2:]

# print(cpf_formatado)
