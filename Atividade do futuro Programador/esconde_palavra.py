# # atividade11

# Frases originais
frase1 = "Esse sistema é muito ruim"
frase2 = "Eu odeio me exercitar"
frase3 = "Estou péssimo hoje!"

# Lista de palavras negativas
palavras_negativas = ["ruim", "odeio", "péssimo"]

# Função para substituir palavras negativas
def censurar(frase):
    for palavra in palavras_negativas:
        frase = frase.replace(palavra, "***")
    return frase

# Aplicando a função nas frases
print(censurar(frase1))
print(censurar(frase2))
print(censurar(frase3))