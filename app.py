import streamlit as st
from google import genai

st.title("GenAI Chatbot")

api_key = st.sidebar.text_input(
    "Gemini API Key", type="password"
)

model = st.sidebar.text_input(
    "Model", value="gemini-3.5-flash-lite"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask a question")

if question:
    if not api_key:
        st.warning("Enter your Gemini API key first.")
    else:
        try:
            client = genai.Client(api_key=api_key)

            with st.spinner("Generating response..."):
                response = client.models.generate_content(
                    model=model,
                    contents=question
                )

            st.session_state.messages.append({
                "role": "user",
                "content": question
            })

            st.session_state.messages.append({
                "role": "assistant",
                "content": response.text
            })

            st.rerun()

        except Exception as e:
            st.error(f"Error type: {type(e).__name__}")
            st.error(f"Error code: {getattr(e, 'code', 'Unknown')}")

            message = str(getattr(e, "message", str(e)))
            st.error(message.replace(api_key, "[REDACTED]"))