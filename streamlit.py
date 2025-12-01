import streamlit as st
from pipeline import RunPipeline

if "run_pipeline" not in st.session_state:
    st.session_state.run_pipeline = RunPipeline()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

prompt = st.chat_input("Say something")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    with st.spinner("Tunggu Sebentar ya..."):
        response = st.session_state.run_pipeline.run(prompt)

    st.session_state.messages.append({"role": "assistant", "content": response})
    st.chat_message("assistant").write(response)
