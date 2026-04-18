import streamlit as st

st.set_page_config(
    page_title="Calculadora de Média",
    page_icon="📘",
    layout="centered"
)

st.title("📘 Calculadora de Média")
st.write("Digite as 4 notas do aluno e clique no botão para calcular a média.")

with st.form("form_media"):
    nota1 = st.number_input("Digite a 1ª nota", min_value=0.0, max_value=10.0, step=0.1)
    nota2 = st.number_input("Digite a 2ª nota", min_value=0.0, max_value=10.0, step=0.1)
    nota3 = st.number_input("Digite a 3ª nota", min_value=0.0, max_value=10.0, step=0.1)
    nota4 = st.number_input("Digite a 4ª nota", min_value=0.0, max_value=10.0, step=0.1)

    calcular = st.form_submit_button("Calcular média")

if calcular:
    media = (nota1 + nota2 + nota3 + nota4) / 4

    st.subheader("Resultado")
    st.success(f"A média final é {media:.2f}")

    if media >= 7:
        st.balloons()
        st.info("Situação: Aprovado ✅")
    elif media >= 5:
        st.warning("Situação: Recuperação ⚠️")
    else:
        st.error("Situação: Reprovado ❌")
