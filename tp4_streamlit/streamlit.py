import streamlit as st

st.title("Application Streamlit")

name = st.text_input("Entrez votre nom")

if name:
    st.success(f"Bonjour {name} ")

number = st.slider("Choisissez un nombre", 0, 100, 50)

st.write("Vous avez choisi :", number)