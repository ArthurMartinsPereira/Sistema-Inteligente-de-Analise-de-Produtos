import streamlit as st
import pandas as pd

from repositories.product_repository import ProductRepository

st.set_page_config(
    page_title="Produtos | Product Analytics",
    page_icon="📦",
    layout="wide"
)

st.title("Gerenciamento de Produtos")
st.write("Consultar e Gerenciar Produtos Cadastrados")

product_repository = ProductRepository()
produtos = product_repository.listar()

dados = []
for produto in produtos:
    dados.append({
        "SKU": produto.sku,
        "Produto": produto.name,
        "Preço": produto.price / 100,
        "Custo": produto.cost / 100,
        "Estoque": produto.stock,
        "Categoria": produto.category.category_name,
    })

pesquisa = st.text_input("Pesquisar produto", placeholder="Informe o SKU ou nome do produto...")

if produtos:
    df_produtos = pd.DataFrame(dados)

    st.dataframe(
        df_produtos,
        hide_index=True,
        width="stretch",
        column_config={
            "SKU": st.column_config.TextColumn("SKU"),
            "Produto": st.column_config.TextColumn("Produto"),
            "Preço": st.column_config.NumberColumn("Preço", format="R$ %.2f"),
            "Custo": st.column_config.NumberColumn("Custo", format="R$ %.2f"),
            "Estoque": st.column_config.NumberColumn("Estoque"),
            "Categoria": st.column_config.TextColumn("Categoria"),
        }
    )
else:
    st.info("Nenhum Produto Cadastrado...")