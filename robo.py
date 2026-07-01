'''# 1. LISTAS
print("--- TESTANDO LISTAS ---")
precos_bitcoin = [58000, 58200, 58500]
# Mostre como pegar o primeiro e o último preço
print("Primeiro preço:", precos_bitcoin[0])
print("Último preço:", precos_bitcoin[-1])
# Mostre como adicionar um preço novo
precos_bitcoin.append(58628)
print("Lista atualizada:", precos_bitcoin)

# 2. DICIONÁRIOS
print("\n--- TESTANDO DICIONÁRIOS ---")
vela = {
    "abertura": 58000.00,
    "fechamento": 58628.00
}
print("O preço de fechamento foi:", vela["fechamento"])
# A lógica do nosso robô:
if vela["fechamento"] > vela["abertura"]:
    print("Sinal: VELA VERDE (ALTA) 🟢")
else:
    print("Sinal: VELA VERMELHA (BAIXA) 🔴")'''

# 3. FUNÇÕES
print("\n--- TESTANDO FUNÇÕES ---")
def calcular_media(precos, periodo):
    # Pega só os últimos N preços
    ultimos = precos[-periodo:]
    # Soma tudo e divide pela quantidade
    media = sum(ultimos) / periodo
    return media
# Testando a máquina de média
lista_teste = [10, 20, 30, 40, 50]
print("Média dos últimos 3 itens:", calcular_media(lista_teste, 3))