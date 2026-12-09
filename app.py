import pandas as pd
import streamlit as st

# Datos personales: cámbialos por los tuyos
NOMBRE = "Melissa"
LUGAR = "Mi casa, en Mérida, Yucatán"
LAT, LON = 20.9671, -89.6237  # centro de Mérida, no la dirección exacta

st.set_page_config(page_title=f"Hola mundo de {NOMBRE}", page_icon="👋")
st.title(f"Hola mundo de {NOMBRE}")

# 1. Saludo
st.header("1. Saludo")
nombre = st.text_input("¿Cómo te llamas?")
if nombre:
    st.success(f"¡Hola, {nombre}! Gracias por visitar mi app.")

# 2. Gráfica de barras controlada por un deslizador
st.header("2. Gráfica de barras")
n = st.slider("Elige un número", min_value=1, max_value=10, value=5)
datos = pd.DataFrame(
    {"valor": [n * i for i in range(1, 6)]},
    index=["A", "B", "C", "D", "E"],
)
st.bar_chart(datos)

# 3. Mapa con mi lugar favorito
st.header("3. Mi lugar favorito")
st.write(f"📍 {LUGAR}")
st.map(pd.DataFrame({"lat": [LAT], "lon": [LON]}), zoom=11)

# 4. Botón de globos
st.header("4. ¡Celebremos!")
if st.button("Lanzar globos 🎈"):
    st.balloons()
