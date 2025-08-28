import streamlit as st
import pandas as pd
import plotly.express as px

# Receita e vendas mensais
dados = {
    "Mês": ["Jul/2018", "Ago/2018", "Set/2018", "Out/2018", "Nov/2018", "Dez/2018"],
    "Receita (R$)": [55870, 48232, 50147, 53415, 57288, 64215],
    "Vendas": [1286, 1118, 1183, 1241, 1308, 1452],
}
df = pd.DataFrame(dados)

# Distribuição de categorias por mês
categorias = {
    "Jul/2018": [22234, 19317, 5819, 5525, 2975],
    "Ago/2018": [19401, 16472, 5001, 4580, 2778],
    "Set/2018": [20152, 16796, 5104, 5121, 2974],
    "Out/2018": [21350, 17097, 5403, 5237, 3328],
    "Nov/2018": [22701, 18201, 5502, 5549, 3335],
    "Dez/2018": [26059, 19591, 5997, 7203, 5365],
}
categorias_df = pd.DataFrame(categorias, index=["Alimentos", "Bebidas", "Higiene", "Limpeza", "Outros"])

# Título
st.title("📊 Dashboard - Mercadinho Carrefui (2º semestre de 2018)")

# KPIs principais
col1, col2 = st.columns(2)
col1.metric("Receita Total (semestre)", f"R$ {df['Receita (R$)'].sum():,.2f}")
col2.metric("Vendas Realizadas (semestre)", f"{df['Vendas'].sum()}")

# Receita mensal
st.subheader("Receita Mensal")
fig_receita = px.bar(df, x="Mês", y="Receita (R$)", text="Receita (R$)", title="Receita por Mês")
st.plotly_chart(fig_receita)

# Vendas realizadas
st.subheader("Vendas Realizadas por Mês")
fig_clientes = px.line(df, x="Mês", y="Vendas", markers=True, title="Evolução na quantidade de vendas")
st.plotly_chart(fig_clientes)

# Seletor de mês para categorias
mes_escolhido = st.selectbox("Selecione o mês para ver a distribuição de categorias:", df["Mês"])
valores = categorias[mes_escolhido]
df_cat = pd.DataFrame({
    "Categoria": ["Alimentos", "Bebidas", "Higiene", "Limpeza", "Outros"],
    "Vendas (R$)": valores
})

# Vendas por categoria
st.subheader(f"Distribuição das Vendas ({mes_escolhido})")
fig_cat = px.pie(df_cat, values="Vendas (R$)", names="Categoria", title=f"Categorias de Produtos em {mes_escolhido}")
st.plotly_chart(fig_cat)
