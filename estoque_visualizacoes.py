
import matplotlib.pyplot as plt

# 1. Tendência de Estoque Diário (Gráfico de Linha)
dias = [1, 2, 3, 4, 5, 6, 7]
estoque_semana = [100, 95, 110, 105, 120, 115, 130]

plt.figure()
plt.plot(dias, estoque_semana)
plt.title("Tendência de Estoque Diário")
plt.xlabel("Dia")
plt.ylabel("Quantidade em Estoque")
plt.show()

# 2. Comparação de Produtos (Gráfico de Barras)
produtos = ['Teclado', 'Mouse', 'Monitor', 'Webcam']
quantidades = [50, 75, 30, 60]

plt.figure()
plt.bar(produtos, quantidades)
plt.title("Comparação de Quantidades em Estoque")
plt.xlabel("Produtos")
plt.ylabel("Quantidade")
plt.show()

# 3. Proporção de Categorias (Gráfico de Pizza)
categorias = ['Eletrônicos', 'Vestuário', 'Alimentos']
valores = [15000, 8000, 5000]

plt.figure()
plt.pie(valores, labels=categorias, autopct='%1.1f%%')
plt.title("Proporção do Valor Total de Estoque por Categoria")
plt.show()

# 4. Preço vs. Quantidade (Gráfico de Dispersão)
precos = [50, 120, 300, 80, 20]
estoque_itens = [80, 25, 10, 70, 150]

plt.figure()
plt.scatter(precos, estoque_itens)
plt.title("Relação entre Preço e Quantidade em Estoque")
plt.xlabel("Preço Unitário")
plt.ylabel("Quantidade em Estoque")
plt.show()
