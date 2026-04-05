import streamlit as st
import requests

st.title("Analyse Réseau IP")

network = st.text_input("Réseau (CIDR)", "192.168.10.0/26")

if st.button("Analyser"):
    response = requests.get(
        "http://127.0.0.1:8000/analyse",
        params={"network": network}
    )

    data = response.json()

    st.write("Réseau :", data["reseau"])
    st.write("Masque :", data["masque"])
    st.write("Passerelle :", data["passerelle"])
    st.write("Broadcast :", data["broadcast"])
    st.write("Nombre d'hôtes :", data["nombre_hotes"])

    st.subheader("Hôtes disponibles")
    st.text("\n".join(data["hosts"]))