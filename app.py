import streamlit as st
import pandas as pd
import os
st.set_page_config(page_title="Mi playlist", page_icon="🎧")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(160deg, #1d1145, #4b1d6b, #8c2f6e);
}
h1 {
    color: #ffe3a3;
    text-align: center;
}
[data-testid="stForm"] {
    background: rgba(255, 255, 255, 0.08);
    border-radius: 22px;
}
</style>
""", unsafe_allow_html=True)

# ---------- Puerta escondida ----------
if "buzon" in st.query_params:
    st.title("Mi buzón 🎧")
    clave = st.text_input("Contraseña", type="password")

    if clave == st.secrets["clave"]:
        if os.path.exists("canciones.csv"):
            st.dataframe(pd.read_csv("canciones.csv"))
        else:
            st.info("Todavía no hay canciones.")

    st.stop()

# ---------- Formulario ----------
st.title("Recomiéndame una canción")
st.write("Armando playlist. ¿Qué no puede faltar?")

with st.form("reco"):
    quien = st.text_input("Tu user de oyente", placeholder="Ej. luna_indie")
    cancion = st.text_input("Canción")
    artista = st.text_input("Artista")
    dedicada = st.radio("¿Es dedicada?", ["No", "Sí 💌"])
    mensaje = st.text_area("¿Algo que quieras decir? (opcional)")
    st.caption("Quien creó esta página verá tus respuestas y tu user.")
    enviar = st.form_submit_button("Enviar canción")

if enviar:
    nueva = pd.DataFrame([{
        "user": quien,
        "cancion": cancion,
        "artista": artista,
        "dedicada": dedicada,
        "mensaje": mensaje,
    }])
    existe = os.path.exists("canciones.csv")
    nueva.to_csv("canciones.csv", mode="a", header=not existe, index=False)
    st.balloons()
    st.success("¡Gracias por tu canción! 🎶")
