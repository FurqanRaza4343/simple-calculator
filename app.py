import streamlit as st

# Title
st.title("Simple Calculator")

# Input fields
num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

# Operation selection
operation = st.selectbox(
    "Choose operation",
    ["Addition", "Subtraction", "Multiplication", "Division"]
)

# Calculate button
if st.button("Calculate"):
    if operation == "Addition":
        result = num1 + num2
    elif operation == "Subtraction":
        result = num1 - num2
    elif operation == "Multiplication":
        result = num1 * num2
    elif operation == "Division":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero"

    st.success(f"Result: {result}")