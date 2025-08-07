import streamlit as st
import openai

st.set_page_config(page_title="SubhadipGPT", page_icon="🤖")

st.title("🤖 SubhadipGPT - Your AI Assistant")
st.markdown("Created by **Subhadip**, powered by OpenAI GPT-3.5 Turbo")

# API Key Input
api_key = st.text_input("🔑 Enter your OpenAI API Key", type="password")

# User input
user_input = st.text_area("🗣️ Ask something...", height=150)

if st.button("Get Response"):
    if not api_key:
        st.warning("Please enter your OpenAI API key.")
    elif not user_input.strip():
        st.warning("Please enter a question.")
    else:
        try:
            openai.api_key = api_key
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are SubhadipGPT, a helpful AI assistant created by Subhadip. You answer in a friendly, smart and clear way."},
                    {"role": "user", "content": user_input}
                ]
            )
            reply = response['choices'][0]['message']['content']
            st.success("🤖 SubhadipGPT says:")
            st.write(reply)
        except Exception as e:
            st.error(f"Error: {str(e)}")

st.markdown("---")
st.caption("Made with ❤️ by Subhadip")
