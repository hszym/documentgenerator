import streamlit as st
import anthropic

password = st.text_input("Mot de passe", type="password")
if password != st.secrets["APP_PASSWORD"]:
    st.stop()

client = anthropic.Anthropic(api_key="sk-ant-...")  # ou via variable d'env

st.title("Générateur de texte Claude")

if st.button("Générer"):
    with st.spinner("En cours..."):
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            messages=[
                {"role": "user", "content": "Écris un résumé de marché actions en 3 phrases."}
            ]
        )
        st.write(message.content[0].text)