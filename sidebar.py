import streamlit as st

st.title('サイドバーの使い方')

with st.sidebar:
    st.header('サイドバー')
    user_input = st.text_input('何か入力してください')
    if st.button('送信'):
        st.write(f'サイドバーで入力された文字: {user_input}')

st.write('メイン画面のコンテンツ')