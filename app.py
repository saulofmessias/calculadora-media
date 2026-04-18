import streamlit as st

st.title("Calculadora de Média")

nota1 = st.number_input("Digite a 1ª nota", min_value=0.0, max_value=10.0, step=0.1)
nota2 = st.number_input("Digite a 2ª nota", min_value=0.0, max_value=10.0, step=0.1)
nota3 = st.number_input("Digite a 3ª nota", min_value=0.0, max_value=10.0, step=0.1)
nota4 = st.number_input("Digite a 4ª nota", min_value=0.0, max_value=10.0, step=0.1)

if st.button("Calcular média"):
    media = (nota1 + nota2 + nota3 + nota4) / 4
    st.success(f"A média é {media:.2f}")