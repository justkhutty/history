import streamlit as st
import openai

# ------------------------------------------------------
# BASIC PAGE CONFIG
# ------------------------------------------------------
st.set_page_config(page_title="History Chatbot", layout="centered")
st.title("🌍 Mini History Chatbot (AI Powered)")
st.write("I answer **only** questions about the history of countries.")


# ------------------------------------------------------
# LOAD API KEY (NO USER INPUT)
# ------------------------------------------------------
if "OPENAI_API_KEY" not in st.secrets:
    st.error("API key not found. Add OPENAI_API_KEY to .streamlit/secrets.toml")
    st.stop()

openai.api_key = st.secrets["OPENAI_API_KEY"]

# Choose your preferred model
model_name = "gpt-4.1-mini"


# ------------------------------------------------------
# SYSTEM PROMPT (HISTORY ONLY)
# ------------------------------------------------------
history_guardrail = """
You are a History-Only Chatbot.

Rules:
1. Only answer questions related to the history of countries.
2. If the question is unrelated (math, politics, science, jokes, personal advice, forecasts), decline.
3. Your answers must be factual, concise, and historically accurate.
4. Provide eras, events, empires, wars, or key developments.
5. If unsure what country the user means, ask for clarification.
"""


# ------------------------------------------------------
# CHAT MEMORY
# ------------------------------------------------------
if "chat" not in st.session_state:
    st.session_state.chat = []


# ------------------------------------------------------
# USER INPUT
# ------------------------------------------------------
user_input = st.text_input("Your question:")

if user_input:
    st.session_state.chat.append(("You", user_input))

    try:
        response = openai.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": history_guardrail},
                {"role": "user", "content": user_input}
            ]
        )

        # ✔ FIXED: correct way to read the message
        bot_reply = response.choices[0].message.content

    except Exception as e:
        bot_reply = f"Error: {str(e)}"

    st.session_state.chat.append(("Bot", bot_reply))


# ------------------------------------------------------
# DISPLAY CHAT
# ------------------------------------------------------
for sender, message in st.session_state.chat:
    if sender == "You":
        st.markdown(f"**🧑‍💬 You:** {message}")
    else:
        st.markdown(f"**🤖 Bot:** {message}")
