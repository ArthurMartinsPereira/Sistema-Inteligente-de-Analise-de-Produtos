import streamlit as st
from repositories.product_repository import ProductRepository
from repositories.sale_repository import SaleRepository
from services.dashboard_services import DashboardService

product_repository = ProductRepository()
sale_repository = SaleRepository()

dashboard_service = DashboardService(product_repository, sale_repository)

metricas = dashboard_service.obter_metricas()


st.set_page_config(
    page_title="Product Analytics",
    page_icon="📊",
    layout="wide",
)

st.title("Product Analytics")
st.subheader("Sistema de Análise de Produtos e Vendas")

st.write("Bem-vindo ao Product Analytics!")
st.info("Nossa aplicação está sendo desenvolvida.")

st.divider()

category = st.selectbox(
    "Selecione a categoria do produto",
    ["Alimento", "Limpeza", "Tecnologia", "Vestuário", "Entretenimento"]
)

produto = st.text_input(
    label="Informe o produto:",
    placeholder="Nome do produto",
)

if st.button("Buscar"):
    if produto:
        st.write(f"Você está buscando por {produto}")
        st.write(f"Categoria: {category}")
        st.success(f"Busca realizada.")
    else:
        st.warning("Informe um produto!")

st.header("Visão Geral")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Produtos cadastrados", metricas["produtos"])

with col2:
    st.metric("Vendas realizadas", metricas["vendas"])

with col3:
    st.metric("Receita total", f"R$ {metricas['receita'] / 100:,.2f}")