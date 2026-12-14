import streamlit as st
import pandas as pd
import gspread
import json

st.set_page_config(page_title="Mi playlist", page_icon="🎧")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(160deg, #1d1145, #4b1d6b, #8c2f6e);
}
h1 {
    color: #ffe3a3 !important;
    text-align: center;
}
[data-testid="stForm"] {
    background: rgba(255, 255, 255, 0.08);
    border-radius: 22px;
}
</style>
""", unsafe_allow_html=True)

# ---------- Conexión con la hoja ----------
def abrir_hoja():
    llave = json.loads(st.secrets["llave"])
    robot = gspread.service_account_from_dict(llave)
    return robot.open_by_url(st.secrets["hoja"]).sheet1

# ---------- Puerta escondida ----------
if "buzon" in st.query_params:
    st.title("Radio Medianoche 🌙")
    clave = st.text_input("Contraseña", type="password")

    if clave == st.secrets["clave"]:
        datos = abrir_hoja().get_all_records()
        if datos:
            st.dataframe(pd.DataFrame(datos))
        else:
            st.info("Todavía no hay canciones.")

    st.stop()

# ---------- Formulario ----------
st.title("Radio Medianoche 🌙")
st.write("La cabina está abierta. ¿Qué canción debe sonar?")

with st.form("reco"):
    quien = st.text_input("Tu user de oyente", placeholder="Ej. luna_indie")
    cancion = st.text_input("Canción")
    artista = st.text_input("Artista")
    dedicada = st.radio("¿Es dedicada?", ["No", "Sí 💌"])
    mensaje = st.text_area("¿Algo que quieras decir? (opcional)")
    st.caption("Tu canción llegara a la cabina 🎙️")
    enviar = st.form_submit_button("Enviar canción")

if enviar:
    abrir_hoja().append_row([quien, cancion, artista, dedicada, mensaje])
    st.balloons()
    st.success("¡Gracias por tu canción! 🎶")