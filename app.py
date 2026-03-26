import streamlit as st

st.title("🧮 Simple Streamlit Calculator")

# User selects operation
operation = st.selectbox("Select operation", ["Add", "Subtract", "Multiply", "Divide"])

# User inputs numbers
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

# Calculate result
result = None
if operation == "Add":
    result = num1 + num2
elif operation == "Subtract":
    result = num1 - num2
elif operation == "Multiply":
    result = num1 * num2
elif operation == "Divide":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error! Division by zero."

# Display result
if st.button("Calculate"):
    st.success(f"Result: {result}")