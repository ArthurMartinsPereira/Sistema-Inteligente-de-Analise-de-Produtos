import streamlit as st
import pandas as pd
from database.models import Product
from repositories.product_repository import ProductRepository
from repositories.category_repository import CategoryRepository

st.set_page_config(
    page_title="Produtos | Product Analytics",
    page_icon="📦",
    layout="wide"
)

product_repository = ProductRepository()
category_repository = CategoryRepository()

# Formulario do Cadastro
@st.dialog("Cadastrar Produto")
def cadastrar_produto():
    if not cat_options:
        st.warning("Nenhuma Categoria Cadastrada!")
        st.info("Cadastre uma categoria antes de adicionar produtos")
        return

    with st.form(key="produtos_form", clear_on_submit=True):
        sku = st.text_input("SKU do Produto")
        name = st.text_input("Nome do Produto")
        price = st.number_input("Preço de Venda", min_value=0.0, step=0.01, format="%.2f")
        cost = st.number_input("Custo do Produto", min_value=0.0, step=0.01, format="%.2f")
        stock = st.number_input("Estoque Inicial", min_value=0, step=1)
        select_category = st.selectbox("Categoria", options=list(cat_options.keys()))

        cadastrar = st.form_submit_button("Cadastrar")

    if cadastrar:
        if not sku.strip() or not name.strip():
            st.warning("Informe o nome e o SKU do produto!")
            return

        categoria = cat_options[select_category]
        produto = Product(
            sku=sku,
            name=name,
            price=round(price * 100),
            cost=round(cost * 100),
            stock=stock,
            category=categoria,
        )
        product_repository.cadastrar(produto)

        st.success("Produto cadastrado com sucesso!")
        st.rerun()

st.title("Gerenciamento de Produtos")
st.write("Consultar e Gerenciar Produtos Cadastrados")


produtos = product_repository.listar()
categories = category_repository.listar()
cat_options = {cat.category_name: cat for cat in categories}


# DataFrame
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

df_produtos = pd.DataFrame(dados)

# Botão de Cadastrar Produtos
col1, col2 = st.columns(2)
with col1:
    st.subheader("Produtos Cadastrados")
with col2:
   if st.button("+ Novo Produto", use_container_width=True):
       cadastrar_produto()

# Buscar Produtos / Lista de Produtos
pesquisa = st.text_input("Pesquisar produto", placeholder="Informe o SKU ou nome do produto...")

if not df_produtos.empty:
    if pesquisa:
        filtro = df_produtos["Produto"].str.contains(
            pesquisa, case=False, na=False, regex=False
        ) | df_produtos["SKU"].astype(str).str.contains(
            pesquisa, case=False, na=False, regex=False
        )
        resultado = df_produtos[filtro]
    else:
        resultado = df_produtos

    if resultado.empty:
        st.warning("Nenhum produto encontrado com essa pesquisa...")

    else:
        st.caption(f"Produtos encontrados: {len(resultado)}")
        st.dataframe(
            resultado,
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