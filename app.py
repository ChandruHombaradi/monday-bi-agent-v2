import streamlit as st
from agent import handle_query

st.set_page_config(page_title="Monday BI Agent")

st.title("📊 Monday.com Business Intelligence Agent")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.chat_input("Ask a founder-level question...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.spinner("Fetching live data from monday.com..."):
        result = handle_query(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": result["response"],
        "trace": result["trace"]
    })

for msg in st.session_state.messages:

    if msg["role"] == "user":
        with st.chat_message("user"):
            st.write(msg["content"])

    if msg["role"] == "assistant":
        with st.chat_message("assistant"):
            st.write(msg["content"])
            st.caption(msg["trace"])