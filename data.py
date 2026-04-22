import streamlit as st
import pandas as pd
import numpy as np

st.title('データフレームの表示')

df = pd.DataFrame(
    np.random.rand(20, 3),
    columns=['Column A', 'Columun B', 'Columun C']
)

st.write('DataFrameの表示例')
st.dataframe(df)