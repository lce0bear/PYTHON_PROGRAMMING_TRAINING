import streamlit as st
st.title("Password Analyser")
password=st.text_input("Enter the password:",type="password")
if st.button("Validate"):
    upper=lower=digit=special=False
    for ch in password:
        if ch.isupper():
            upper=True
        elif ch.islower():
            lower=True
        elif ch.isdigit():
            digit=True
        else:
            special=True
    if not len(password)>=8:
        st.error("gimme 8 characters.")
    elif not upper:
        st.error("gimme an uppercase")
    elif not lower:
        st.error("where lower bruv?")
    elif not digit:
        st.error("Where digit?")
    elif not special:
        st.error("SpEcIaL?!?!")
    elif len(password)>=8 and upper and lower and digit and special:
        st.success("Strong Password.. Thank you!")
