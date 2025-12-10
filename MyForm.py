import streamlit as st

# We need to import streamlit to create the form before we do anything else

st.title("User Registration Form") 

#This is the title of the form I've created

# Below, with st.form we create a form called "registration_form"
with st.form("registration_form"):
    # The text input widgets
    name = st.text_input("What's your name?")
    email = st.text_input("What's your email?")
    password = st.text_input("Create a strong password!", type="password")
    
    # Below is the submit button, I love python due to the readbility
    submitted = st.form_submit_button("Sign Me Up!")
    
    # The below code is ONLY ran if the submit button is clicked. 
    if submitted:
        st.success(f"Welcome {name}")

    #the st.success displays a success message with the user's name upon submission. The name is called from the {name} variable defined earlier in the form.