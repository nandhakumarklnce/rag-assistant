
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(
    page_title="Swiggy RAG Assistant",
    page_icon="🍔",
    layout="centered"
)

st.title("🍔 Swiggy RAG Assistant")
st.caption("Ask questions about the fictional food delivery handbook.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

        if message.get("sources"):
            with st.expander("View handbook sources"):
                for source in message["sources"]:
                    st.write(
                        f"Page: {source['page_number']}"
                    )

# User input
question = st.chat_input("Ask something about the handbook...")

if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # Call FastAPI
    with st.chat_message("assistant"):

        with st.spinner("Searching handbook and generating answer..."):

            try:
                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=120
                )

                response.raise_for_status()

                data = response.json()

                answer = data["answer"]
                sources = data.get("sources", [])

                st.write(answer)

                if sources:
                    with st.expander("View handbook sources"):
                        for source in sources:
                            st.write(
                                f"Page: {source['page_number']}"
                            )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except requests.exceptions.RequestException as e:

                st.error(
                    "Unable to connect to the RAG backend. "
                    "Make sure FastAPI is running."
                )
                st.caption(str(e))
