import streamlit as st

st.set_page_config(page_title="Calculadora de Margem", layout="centered")

st.title("📊 Calculadora Universal de Lucro e Margem")
st.markdown("Acompanhe a saúde financeira da sua operação em tempo real.")

st.divider()

# Layout em colunas para os inputs
col1, col2 = st.columns(2)

with col1:
    st.subheader("Receitas")
    usuarios = st.number_input("Número de Usuários / Vendas", min_value=0, value=50, step=1)
    preco = st.number_input("Preço por Usuário (R$)", min_value=0.0, value=50.0, step=1.0)

with col2:
    st.subheader("Custos")
    custos_fixos = st.number_input("Custos Fixos Totais (R$)", min_value=0.0, value=130.0, step=10.0)
    custos_variaveis = st.number_input("Custos Variáveis Totais (R$)", min_value=0.0, value=15.0, step=5.0)

st.divider()

# Fórmulas e Cálculos
receita_total = usuarios * preco
custos_totais = custos_fixos + custos_variaveis
lucro_liquido = receita_total - custos_totais

if receita_total > 0:
    margem = (lucro_liquido / receita_total) * 100
else:
    margem = 0.0

# Exibição dos Resultados Visualmente
st.subheader("📈 Resultado da Operação")

metric1, metric2, metric3 = st.columns(3)
metric1.metric("Receita Total (RT)", f"R$ {receita_total:,.2f}")
metric2.metric("Lucro Líquido (LL)", f"R$ {lucro_liquido:,.2f}", f"Despesas: R$ {custos_totais:,.2f}", delta_color="off")
metric3.metric("Margem de Lucro", f"{margem:.1f}%")

st.markdown(f"""
**Fórmulas Utilizadas:**
* **Lucro Líquido:** R\$ {receita_total:,.2f} - (R\$ {custos_fixos:,.2f} + R\$ {custos_variaveis:,.2f}) = **R\$ {lucro_liquido:,.2f}**
* **Margem:** (R\$ {lucro_liquido:,.2f} / R\$ {receita_total:,.2f}) x 100 = **{margem:.1f}%**
""")