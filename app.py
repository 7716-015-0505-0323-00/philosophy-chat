import streamlit as st

st.title("哲学対話ボット")  

question = st.text_input("今、何を考えていますか？")
mode = st.selectbox(
    "どの視点で考えたいですか？",
    ["分析哲学", "現象学"]
)
if question:
    if mode == "分析哲学":
        st.write("まず、その言葉の意味を一緒に整理してみましょう。")
    else:
        st.write("その経験は、あなたにどのように感じられましたか？")
    