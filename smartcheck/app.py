import streamlit as st
st.metric("TO atual estimado", "60%")
st.metric("TO projetado com SmartCheck", "35%")
st.set_page_config(page_title="SmartCheck", layout="centered")

st.title("📱 SmartCheck")
st.subheader("Pré-triagem Inteligente para Atendimento eSIM")

st.write("Protótipo para redução de TMA e qualificação prévia do atendimento.")

st.markdown("---")

st.markdown("## Dados do Cliente")

numero_linha = st.text_input("Número da linha")
email = st.text_input("E-mail")

st.markdown("## Dados Técnicos")

imei = st.text_input("IMEI")
eid = st.text_input("EID")
modelo = st.text_input("Modelo do aparelho")

st.markdown("## Tipo de Solicitação")

tipo = st.selectbox(
    "Selecione:",
    [
        "Ativação inicial",
        "Migração chip físico → eSIM",
        "Troca de aparelho",
        "Falha pós-instalação"
    ]
)

st.markdown("## Checklist de Prontidão")

doc = st.checkbox("Documento em mãos")
email_acesso = st.checkbox("Acesso ao e-mail")
ambiente = st.checkbox("Ambiente adequado para biometria")
tempo = st.checkbox("Disponibilidade para concluir o processo")
horario = st.selectbox(
    "Período do atendimento",
    [
        "Madrugada",
        "Manhã",
        "Tarde",
        "Noite"
    ]
)

if st.button("Analisar Atendimento"):

    checks = [doc, email_acesso, ambiente, tempo]
    score = sum(checks)

    if len(imei) != 15 or not imei.isdigit():
        st.error("IMEI inválido. Deve conter 15 números.")

    elif len(eid) < 20:
        st.error("EID inválido.")

    elif not numero_linha or not email or not modelo:
        st.error("Preencha todos os campos.")

    elif score == 4:

        if horario == "Madrugada":
            st.success("✅ Cliente apto - alta chance de conclusão")
            st.info("Redução potencial de TO no período crítico")
        else:
            st.success("✅ Cliente totalmente apto")

        st.info("Tempo estimado: 12 a 14 minutos")
        st.metric("Redução estimada do TMA", "36%")
        st.write(f"Solicitação: {tipo}")

    elif score >= 2:
        st.warning("⚠️ Cliente parcialmente apto")
        st.info("Tempo estimado: 18 a 20 minutos")

    else:
        st.error("❌ Atendimento não recomendado no momento")
        st.info("Tempo estimado: 22 a 25 minutos")