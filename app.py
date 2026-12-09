import os
import streamlit as st
from openai import OpenAI

# পেজ কনফিগারেশন
st.set_page_config(page_title="আমার ফ্রি AI চ্যাটবট", page_icon="🤖", layout="centered")
st.title("🤖 আমার ফ্রি AI চ্যাটবট")
st.caption("GitHub Models ও Streamlit দিয়ে তৈরি")

# সাইডবার সেটিংস
with st.sidebar:
    st.header("সেটিংস")
    token = st.text_input(
        "GitHub Token বসান",
        value=os.environ.get("GITHUB_TOKEN", ""),
        type="password",
        help="আপনার GitHub Personal Access Token এখানে দিন"
    )
    model_name = st.selectbox(
        "মডেল নির্বাচন করুন",
        ["gpt-4o-mini", "gpt-4o", "Meta-Llama-3.1-8B-Instruct", "Mistral-small"]
    )
    system_prompt = st.text_area(
        "AI-এর চরিত্র (System Prompt)",
        value="তুমি একজন সহায়ক এবং বন্ধুভাবাপন্ন বাংলা AI অ্যাসিস্ট্যান্ট।",
        height=100
    )
    if st.button("চ্যাট মুছে ফেলুন (Clear Chat)"):
        st.session_state.messages = []
        st.rerun()

# টোকেন যাচাই
if not token:
    st.warning("শুরু করতে বাম পাশের সাইডবারে আপনার GitHub Token দিন।")
    st.stop()

# OpenAI ক্লায়েন্ট সেটআপ
client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=token,
)

# চ্যাট হিস্ট্রি ইনিশিয়ালাইজ করা
if "messages" not in st.session_state:
    st.session_state.messages = []

# আগের মেসেজগুলো স্ক্রিনে দেখানো
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# নতুন ইউজার ইনপুট নেওয়া
if prompt := st.chat_input("আপনার প্রশ্ন লিখুন..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # API কল করার জন্য মেসেজ তালিকা তৈরি
    api_messages = [{"role": "system", "content": system_prompt}] + st.session_state.messages

    with st.chat_message("assistant"):
        with st.spinner("ভাবছি..."):
            try:
                response = client.chat.completions.create(
                    model=model_name,
                    messages=api_messages,
                    temperature=0.7,
                )
                reply = response.choices[0].message.content
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
            except Exception as e:
                st.error(f"একটি সমস্যা হয়েছে: {e}")
