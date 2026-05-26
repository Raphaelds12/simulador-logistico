import streamlit as st
import math

st.set_page_config(page_title="Simulador Logístico", page_icon="🚢")

st.title("🚢 Calculadora de Custo de Importação")

# --- Entradas do Usuário ---
st.subheader("1. Dados da Carga")
col1, col2 = st.columns(2)
with col1:
    pais = st.text_input("País de Origem")
    categoria = st.selectbox("Categoria", ["Fio", "Químicos", "Tecidos"])
with col2:
    moeda_origem = st.selectbox("Moeda", ["USD", "EUR"])
    preco_unitario = st.number_input(f"Preço Unitário ({moeda_origem})", min_value=0.0, format="%.2f")
    unidade = st.radio("Unidade", ["KG", "M"])
    qtd = st.number_input(f"Quantidade Total ({unidade})", min_value=0.0)

preco_container_usd = st.number_input("Frete por Container (USD)", min_value=0.0, format="%.2f")
TAXA_CAMBIO = 5.20

# --- Lógica de Cálculo ---
if st.button("Calcular Land Cost"):
    # Quantidade de Containers (Regra: 5000KG ou 9000M)
    divisor = 5000 if unidade == "KG" else 9000
    num_containers = math.ceil(qtd / divisor)
    
    # 1. Cálculos em Moeda Estrangeira
    subtotal_usd = preco_unitario * qtd
    frete_total_usd = num_containers * preco_container_usd
    total_usd = subtotal_usd + frete_total_usd
    
    # 2. Conversão para R$
    subtotal_rs = subtotal_usd * TAXA_CAMBIO
    frete_total_rs = frete_total_usd * TAXA_CAMBIO
    base_calculo_rs = subtotal_rs + frete_total_rs
    
    # 3. Impostos (sobre o Valor Aduaneiro em R$)
    taxas = {"Fio": 0.40, "Químicos": 0.45, "Tecidos": 0.39}
    imposto_rs = base_calculo_rs * taxas[categoria]
    
    total_final_rs = base_calculo_rs + imposto_rs

    # --- Exibição Organizada ---
    st.divider()
    st.subheader(f"Resultado para {pais}")
    
    # Bloco 1: Valores em Moeda Estrangeira
    st.markdown(f"**Valores em {moeda_origem}**")
    st.write(f"Mercadoria: {subtotal_usd:,.2f} {moeda_origem}")
    st.write(f"Frete ({num_containers} cont.): {frete_total_usd:,.2f} {moeda_origem}")
    st.write(f"**Total base ({moeda_origem}): {total_usd:,.2f} {moeda_origem}**")
    
    st.divider()
    
    # Bloco 2: Conversão e Impostos em R$
    st.markdown("**Valores Convertidos (Câmbio: R$ 5,20)**")
    st.write(f"Mercadoria em R$: R$ {subtotal_rs:,.2f}")
    st.write(f"Frete em R$: R$ {frete_total_rs:,.2f}")
    st.write(f"Imposto de Importação ({taxas[categoria]*100:.0f}%): R$ {imposto_rs:,.2f}")
    
    st.divider()
    st.success(f"### Custo Final (Land Cost): R$ {total_final_rs:,.2f}")