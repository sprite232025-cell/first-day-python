import streamlit as st
import random

st.title("🔢 Simple Number Guessing Game")

# Initialize a random number only once per session
if "secret_number" not in st.session_state:
    st.session_state.secret_number = random.randint(1, 20)

st.write("I'm thinking of a number between 1 and 20. Can you guess it?")

guess = st.number_input("Enter your guess:", min_value=1, max_value=20, step=1)

if st.button("Guess"):
    if guess == st.session_state.secret_number:
        st.success(f"🎉 Correct! The number was {st.session_state.secret_number}.")
        if st.button("Play Again"):
            st.session_state.secret_number = random.randint(1, 20)
            st.experimental_rerun()
    elif guess < st.session_state.secret_number:
        st.info("🔼 Too low! Try a higher number.")
    else:
        st.info("🔽 Too high! Try a lower number.")
