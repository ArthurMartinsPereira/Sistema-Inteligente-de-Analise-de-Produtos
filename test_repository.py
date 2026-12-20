import datetime
from repositories.product_repository import ProductRepository as PR
from repositories.category_repository import CategoryRepository as CR
from repositories.sale_repository import SaleRepository as SR
from database.models import Product, Category, Sale

repository = PR()
cat_repository = CR()
sale_repository = SR()

# === Cadastrar Produto===
# categoria = cat_repository.buscar("Tecnologia")
#
# if categoria:
#     produto = Product(
#         sku="TEC007",
#         name="TV Tela Plana",
#         price=449000,
#         cost=200000,
#         stock=20,
#         category=categoria
#     )
#
#     repository.cadastrar(produto)
# else:
#     print("Categoria não encontrada!")

# === Listar produtos ===
# produtos = repository.listar()
# for p in produtos:
#     print(p)

# === Atualizar Estoque ===
# repository.atualizar(sku='TEC004', novo_estoque=28)

# === Buscar Produtos ===
# produto = repository.buscar(sku='TEC006')
# if produto:
#     print(produto.name, produto.price, produto.category)
# else:
#     print("Produto não encontrado!")

# === Listar Produtos com Margem de Lucro ===
# produtos = repository.listar()
# for produto in produtos:
#     if produto.price <= 0:
#         print(f"Produto: {produto.name} - Preço Inválido.")
#         continue
#
#     margem = (produto.price - produto.cost) / produto.price * 100
#     print(f"Produto: {produto.name} - Margem: {margem:.2f}%")

# === Listar Produtos com Estoque Baixo ===
# produtos = repository.listar_estoque_baixo(15)
# print("=== Produtos Com Estoque Baixo: ===")
# if produtos:
#     for produto in produtos:
#         print(f"Produto: {produto.name} - Estoque: {produto.stock}")
# else:
#     print("Nenhum produto com estoque baixo encontrado.")


# === Calcular Valor Total do estoque ===
# total = repository.calcular_valor_estoque()
# print("=== Valor Total do Estoque ===")
# print(f"Total = R${total / 100:,.2f}")


# === Calcular Valor Estoque por Categoria ===
# categorias = repository.calcular_valor_estoque_por_categoria()
# print("=== Valor do Estoque por Categoria ===")
# for categoria, total in categorias.items():
#     print(f"Categoria: {categoria} - Total: R${total / 100:,.2f}")

# === Buscar por Produto Mais Barato ===
# produto = repository.buscar_produto_mais_barato()
# print("=== Buscar Produto Mais Barato ===")
# if produto:
#     print(f"Produto: {produto.name} - Preço: {produto.price / 100:,.2f}")
# else:
#     print("Nenhum produto cadastrado!")

# === Buscar por Produto Mais Caro ===
# produto = repository.buscar_produto_mais_caro()
# print("=== Buscar Produto Mais Caro ===")
# if produto:
#     print(f"Produto: {produto.name} - Preço: {produto.price / 100:,.2f}")
# else:
#     print("Nenhum produto cadastrado!")


# === Remover Produto ===
# repository.remover(sku='TEC005')


# --------------------------------------------------------------------------


# === Cadastrar Categoria ===
# categoria = Category(
#     # o category_id já é aoutoincrementado
#     category_name="Escolar",
#     category_description="Todos os produtos escolares"
# )
#
# cat_repository.cadastrar(categoria)


# === Listar Categorias ===
# categorias = cat_repository.listar()
# for c in categorias:
#     print(c.category_name, c.category_description)


# === Buscar por Categoria ===
# categoria = cat_repository.buscar("Limpeza")
# if categoria:
#     print(categoria.category_name, categoria.category_description)
# else: print("Categoria não encontrada!")


# Busca Categoria e Produtos Relacionados:
# categoria = cat_repository.busca_avancada("Escolar")
# if categoria:
#     print(f"Categoria: {categoria.category_name}")
#     for prod in categoria.products:
#         print(f" - Produto: {prod.name}")
# else:
#     print("Categoria não encontrada!")


#Listar Categorias e seus Produtos:
# categorias = cat_repository.listar_avancado()
# for c in categorias:
#     print(f"-----{c.category_name}-----")
#     if c.products:
#         for p in c.products:
#             print(f" - {p.name}")
#     else:
#         print("Nenhum produto encontrado!")

# Listar Produtos por Categoria:
# produtos = repository.listar_por_categoria("Tecnologia")
# if produtos:
#     print(f"-----{produtos[0].category.category_name}-----")
#     for produto in produtos:
#         print(f" - {produto.name}")
# else:
#     print("Nenhum produto encontrado!")

# === Remover Categoria ===
# cat_repository.remover('Limpeza')

#------------------------------------------------------------------------

# === Registrar Venda ===
# venda = sale_repository.registrar_venda("TEC007", 5)
# if venda:
#     print("Venda registrada com sucesso!")
# else:
#     print("Produto não encontrado!")


# === Listar Vendas ===
# vendas = sale_repository.listar_vendas()
# if vendas:
#     for venda in vendas:
#         print(venda)
# else:
#     print("Nenhuma venda registrada!")

# === Buscar Vendas por Produto ==
# vendas = sale_repository.buscar_vendas_por_produto("TEC003")
#
# if vendas:
#     for venda in vendas:
#         print(f"ID-Venda: {venda.sale_id} | Produto: {venda.product.name} | "
#               f"Quantidade: {venda.quantity} | Preço por Unidade: {venda.unit_price} |"
#               f"Data da Venda: {venda.sale_date}")
# else:
#     print("Nenhuma venda encontrada!")

# === Calcular Receita Total das Vendas ===
# total= sale_repository.calcular_receita_total()
# print("=== Receita Total das Vendas ===")
# print(f"Receita Total = {total / 100}")

# === Calcular Quantidade Vendida ===
# total = sale_repository.calcular_quantidade_vendida()
# print("=== Quantidade Total de Vendas ===")
# print(f"Quantidade de Vendas = {total}")