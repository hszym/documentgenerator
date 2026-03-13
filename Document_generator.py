import streamlit as st
import anthropic

password = st.text_input("Mot de passe", type="password")
if password != st.secrets["APP_PASSWORD"]:
    st.stop()

client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

st.title("Générateur de document")

user_input = st.text_area("Votre texte", placeholder="Entrez votre texte ici...", height=200)

if st.button("Générer le document"):
    if not user_input:
        st.warning("Veuillez entrer du texte.")
    else:
        with st.spinner("Génération en cours..."):
            message = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=1024,
                messages=[
                    {"role": "user", "content": user_input}
                ]
            )
            result = message.content[0].text
            st.write(result)
            st.download_button(
                label="Télécharger le document",
                data=result,
                file_name="document.txt",
                mime="text/plain"
            )