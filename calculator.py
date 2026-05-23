import streamlit as st

st.title("Calculator (Codsoft)")

num1 = st.number_input("Enter the 1st number", step=1)

num2 = st.number_input("Enter the 2nd number", step=1)

operation = st.selectbox(
    "Choose Operation",
    ["+", "-", "*", "/"]
)

if st.button("Calculate"):

    if operation == "+":
        result = num1 + num2

    elif operation == "-":
        result = num1 - num2

    elif operation == "*":
        result = num1 * num2

    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            st.error("Invalid value! Cannot divide by zero.")
            result = None

    if result is not None:
        st.success(f"Result: {result}")