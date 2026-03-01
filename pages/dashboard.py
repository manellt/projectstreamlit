
import pandas as pd
import numpy as np
import streamlit as st

st.title("Dashboard Page")
st.write("This is the dashboard page")

st.title("📊 Tableau de bord")

# Créer des données aléatoires
data = pd.DataFrame(
    np.random.randn(50, 3),
    columns=['A', 'B', 'C']
)

st.line_chart(data)