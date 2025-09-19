import streamlit as st

st.write("""
    # ChatBOT IA
    Projeto criado utilizando streamlit com python por Ramon Bedin.
""")

if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []

#exibe o histórico de mensagens
for msg in st.session_state["lista_mensagens"]:

    role = msg["role"]
    content = msg["content"]

    st.chat_message(role).write(content)

mensagem_usuario = st.chat_input("Olá, escreva sua duvida aqui :)")

if mensagem_usuario:

    #user -> usuario
    #assitant -> IA

    st.chat_message("user").write(mensagem_usuario)
    mensagem = {"role": "user", "content": mensagem_usuario}
    st.session_state["lista_mensagens"].append(mensagem)

    resposta_ia = "Voce quis dizer: " + mensagem_usuario

    st.chat_message("assistant").write(resposta_ia)
    mensagem_ia = {"role": "assistant", "content": resposta_ia}
    st.session_state["lista_mensagens"].append(mensagem_ia)

    print(st.session_state["lista_mensagens"])

print(mensagem_usuario)

