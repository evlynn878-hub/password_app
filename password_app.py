import random
import string
import streamlit as st
length=st.slider("Password Length",6,32,12)
use_numbers=st.checkbox("Include numbers(0-9)",True)
use_symbols=st.checkbox("Include symbols(!@#$)",True)
if st.button("Generate Password"):
    pool=string.ascii_letters
    if use_numbers:
        pool+=string.digits
    if use_symbols:
        pool+=string.punctuation
password="".join(random.choice(pool) for _ in range(length))#join is built-in function used to join separate strings into a single string using whtvr is inside the quotes as glue
pool = string.ascii_letters#it has all english alphabets in upper & lower case
st.code(password)#to display in a clean shaded box with copy link
if length>=12 and use_numbers and use_symbols:
    st.success(f"Strength: Strong!")
elif length>=8:
    st.info("Strength: Medium!")
else:
    st.warning("Strength: Weak-try 12+ characters!")

