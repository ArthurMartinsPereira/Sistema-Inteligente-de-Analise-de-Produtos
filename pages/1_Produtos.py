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

produtos = product_repository.listar()
categories = category_repository.listar()
cat_options = {cat.category_name: cat for cat in categories}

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

@st.dialog("Editar Produtos")
def editar_produtos():
    if not produtos:
        st.warning("Nenhum produto cadastrado!")
        return

    produto_selecionado = st.selectbox(
        "Selecione o produto",
        options=produtos,
        format_func=lambda p: f"{p.sku} - {p.name}"
    )
    with st.form(key="editar_produtos_form"):
        novo_nome = st.text_input("Nome do Produto", value=produto_selecionado.name)
        novo_preco = st.number_input(
            "Preço do Produto", min_value=0.0, value=produto_selecionado.price / 100, step=0.01, format="%.2f"
        )
        novo_custo = st.number_input(
            "Custo do Produto", min_value=0.0, value=produto_selecionado.cost / 100, step=0.01, format="%.2f"
        )
        novo_estoque = st.number_input(
            "Estoque do Produto", min_value=0, value=produto_selecionado.stock ,step=1
        )

        #Selecionar e Atualizar Categoria
        categoria_atual = produto_selecionado.category.category_name
        nova_categoria_nome = st.selectbox(
            "Categoria", options=list(cat_options.keys()),
            index=list(cat_options.keys()).index(categoria_atual)
        )
        nova_categoria = cat_options[nova_categoria_nome]

        salvar = st.form_submit_button("Salvar Alterações")

        if salvar:
            if novo_nome.strip():
                st.warning("Informe o nome do produto!")
                return

            product_repository.atualizar(
                sku=produto_selecionado.sku,
                novo_nome=novo_nome,
                novo_preco=round(novo_preco * 100),
                novo_custo=round(novo_custo * 100),
                novo_estoque=novo_estoque,
                nova_categoria=nova_categoria,
            )
            st.success("Produto atualizado com sucesso!")
            st.rerun()

st.title("Gerenciamento de Produtos")
st.write("Consultar e Gerenciar Produtos Cadastrados")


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

# Botões de Cadastrar/Editar Produtos
col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    st.subheader("Produtos Cadastrados")
with col2:
   if st.button("+ Novo Produto", use_container_width=True):
       cadastrar_produto()
with col3:
    if st.button("Editar Produto", use_container_width=True):
        editar_produtos()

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