import langchain_helper as lch
import streamlit as st


st.title("Pets Name Generator")


with st.form(key="my_form"):
    animal_type = st.sidebar.text_input(label="What is your pet?", max_chars=15)
    pet_color = st.sidebar.text_input(label="What color is your pet?", max_chars=15)
    with st.sidebar:
        submit_btn = st.form_submit_button(label="Submit")


if submit_btn and (not animal_type or not pet_color):
    st.warning("Please fill in both fields", icon="⚠️", width="stretch")
elif animal_type and pet_color:
    response = lch.generate_pet_name(animal_type, pet_color)
    st.text(response)
