# atividade10

nome_completo = "Carlos Eduardo Silva"

# Separar o nome em partes
partes = nome_completo.split()

# Primeiro nome em minúsculo
primeiro = partes[0].lower()

# Último nome em minúsculo
ultimo = partes[-1].lower()

# Montar o nome de usuário
usuario = f"{primeiro}.{ultimo}"

print(usuario)