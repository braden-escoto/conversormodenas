import streamlit as st

st.title("Conversor de Lempiras a Dolar")

lempiras=st.number_input("Ingrese la cantidad de lempiras", min_value=0.00)

if st.button ("Procesar"):

    dolares=lempiras/26.00
    st.write(f"El equivalante en dolares es : ${dolares:.2f}")