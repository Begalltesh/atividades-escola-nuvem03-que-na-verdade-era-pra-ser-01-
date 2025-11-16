#calculadora de preco total

nome_produto = "Cadeira Infantil"
preco_unitario = 12.40 
quantidade = 3


preco_total = preco_unitario * quantidade

# --- exibicao do resultado ---
print("--- Resumo da Compra ---")
print(f"Produto: {nome_produto}")
print(f"Preço por Unidade: R$ {preco_unitario:.2f}") 
print(f"Quantidade: {quantidade}")
print("------------------------")
print(f"Preço Total: R$ {preco_total:.2f}")