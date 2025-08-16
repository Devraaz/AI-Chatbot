import streamlit as st
from openai import OpenAI

# Secure API key
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=st.secrets["OPENROUTER_API_KEY"],
)

st.title("🤖 Interactive AI Chatbot using DeepSeek and Streamlit (DeepSeek r1)")
st.text("This is a Streamlit-based chatbot powered by DeepSeek models via OpenRouter. It provides a clean chat interface where users can type queries and get AI-generated responses in real time.")

# Keep conversation history
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display past messages
for msg in st.session_state["messages"]:
    st.chat_message(msg["role"]).write(msg["content"])

# User input box
if prompt := st.chat_input("Say something..."):
    # Save user message
    st.session_state["messages"].append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    # Placeholder for assistant typing
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_reply = ""

         # Spinner shows until first chunk starts streaming
        with st.spinner("Thinking..."):
            try:
                stream = client.chat.completions.create(
                    model="deepseek/deepseek-r1-0528:free",
                    messages=st.session_state["messages"],
                    stream=True,
                    extra_headers={
                        "HTTP-Referer": "https://your-site.com",  # optional
                        "X-Title": "My DeepSeek Chatbot",         # optional
                    },
                )

                for chunk in stream:
                    choice = chunk.choices[0]
                    delta = getattr(choice, "delta", None)
                    text = getattr(delta, "content", None) if delta else None
                    if text:
                        full_reply += text
                        placeholder.markdown(full_reply + "▌")

                placeholder.markdown(full_reply)

            except Exception as e:
                placeholder.error(f"Error: {e}")
                full_reply = "(Sorry, something went wrong.)"

    # Save assistant reply to history
    st.session_state["messages"].append({"role": "assistant", "content": full_reply})