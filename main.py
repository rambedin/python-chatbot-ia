import streamlit as st
from openai import OpenAI

modelo = OpenAI(api_key="")

st.write("""
    # ChatBOT IA
    Projeto criado utilizando streamlit com python por Ramon Bedin.
""")

if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []
    prompt = "Você é um assistente educado. Não aceite, reproduza ou responda a mensagens que contenham palavrões, xingamentos, ofensas, bullying, assédio, ameaças, discriminação ou linguagem sexual explícita."
    mensagem_prompt = {"role": "system", "content": prompt}
    st.session_state["lista_mensagens"].append(mensagem_prompt)

#exibe o histórico de mensagens
for msg in st.session_state["lista_mensagens"]:

    role = msg["role"]
    content = msg["content"]

    st.chat_message(role).write(content)

mensagem_usuario = st.chat_input("Olá, escreva sua duvida aqui :)")

if mensagem_usuario:

    #user -> usuario
    #assitant -> IA

    # exibe a mensagem do usuario.
    st.chat_message("user").write(mensagem_usuario)
    mensagem = {"role": "user", "content": mensagem_usuario}
    st.session_state["lista_mensagens"].append(mensagem)

    # processamento com IA
    #resposta_modelo = modelo.chat.completions.create(
    #    model="gpt-4o",
    #    messages=st.session_state["lista_mensagens"]
    #)
    #resposta_ia = resposta_modelo.choices[0].message.content
    resposta_ia = "Voce quis dizer: " + mensagem_usuario

    # exibe a resposta da IA na tela.
    st.chat_message("assistant").write(resposta_ia)
    mensagem_ia = {"role": "assistant", "content": resposta_ia}
    st.session_state["lista_mensagens"].append(mensagem_ia)

    print(st.session_state["lista_mensagens"])

