import streamlit as st

st.title('Hello Streamlit!')
st.write('はじめてのStreamlitアプリです')

name = st.text_input('名前を入力してください', '太郎')
age = st.slider('年齢を選択してください', 0, 100, 20)
is_student = st.checkbox('学生ですか?')

if st.button('送信'):
    st.write(f'こんにちは, {name}さん!')
    st.write(f'あなたは{age}歳ですね')
    if is_student:
        st.write('学生さんなんですね!')