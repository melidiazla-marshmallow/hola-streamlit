import random

import pandas as pd
import streamlit as st

# Datos personales: cámbialos por los tuyos
NOMBRE = "Melissa"
LUGAR = "Londres, Inglaterra"
LAT, LON = 51.5080, -0.1281  # Trafalgar Square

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

# 4. Botón de dinosaurios
st.header("4. ¡Celebremos!")


def lanzar_dinosaurios(cantidad=30):
    """Hace que suban dinosaurios por la pantalla, como st.balloons()."""
    # Un número distinto en cada clic para que la animación vuelva a empezar
    st.session_state.lanzamientos = st.session_state.get("lanzamientos", 0) + 1
    anim = f"subir{st.session_state.lanzamientos}"
    dinos = "".join(
        f'<span style="left:{random.randint(0, 95)}vw;'
        f"font-size:{random.randint(32, 64)}px;"
        f'animation-delay:{random.uniform(0, 1.5):.2f}s">'
        f"{random.choice(['🦖', '🦕'])}</span>"
        for _ in range(cantidad)
    )
    st.html(
        f"""
        <style>
          .dinos-{anim} span {{
            position: fixed; bottom: -80px; z-index: 9999;
            pointer-events: none; opacity: 0;
            animation: {anim} 3.5s ease-in forwards;
          }}
          @keyframes {anim} {{
            0%   {{ transform: translateY(0) rotate(-10deg); opacity: 1; }}
            50%  {{ transform: translateY(-60vh) rotate(10deg); opacity: 1; }}
            100% {{ transform: translateY(-120vh) rotate(-10deg); opacity: 0; }}
          }}
        </style>
        <div class="dinos-{anim}">{dinos}</div>
        """
    )


if st.button("Lanzar dinosaurios 🦖"):
    lanzar_dinosaurios()

# 5. Datos curiosos de Yucatán
st.header("5. Datos curiosos de Yucatán")
st.markdown(
    """
- ☄️ **El asteroide de los dinosaurios cayó aquí.** El cráter de Chicxulub,
  de unos 180 km de ancho, se formó hace unos 66 millones de años por el impacto
  que se relaciona con la extinción de los dinosaurios.
- 💧 **Casi no hay ríos en la superficie.** El suelo es de piedra caliza y el agua
  corre bajo tierra; por eso hay miles de cenotes, pozos naturales donde se ve
  ese río subterráneo.
- 🏛️ **Chichén Itzá es una de las Nuevas 7 Maravillas del Mundo.** En los
  equinoccios, la sombra en la escalinata de El Castillo parece una serpiente
  que baja de la pirámide.
"""
)
