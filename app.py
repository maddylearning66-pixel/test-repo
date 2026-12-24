import streamlit as st

st.title("My First Streamlit App")
st.write("Hello! Welcome to my first app.")

name = st.text_input("venv")

if name:
    st.success(f"Welcome, {name}!")
    
