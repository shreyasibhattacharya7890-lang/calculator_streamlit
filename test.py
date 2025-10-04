import streamlit as st

# Set the title of the app
st.title("Simple Calculator")

# Ask user to input two numbers
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

# Ask user to select an operation
operation = st.selectbox(
    "Choose operation",
    ("Add", "Subtract", "Multiply", "Divide")
)

result = None  # Variable to store the result

# When user clicks the 'Calculate' button, perform the calculation
if st.button("Calculate"):
    if operation == "Add":
        result = num1 + num2
    elif operation == "Subtract":
        result = num1 - num2
    elif operation == "Multiply":
        result = num1 * num2
    elif operation == "Divide":
        # Check if second number is zero to avoid division by zero error
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Cannot divide by zero"

    # Display the result
    st.write("Result:", result)

# Add custom CSS for background color
st.markdown(
    """
    <style>
    .stApp {
        background-color: #ff4d4d;
    }
    .copyright-text {
        position: fixed;
        bottom: 10px;
        left: 0;
        width: 100%;
        text-align: center;
        color: white;
        font-size: 16px;
        z-index: 9999;
    }
    </style>
    <div class="copyright-text">
        &copy; THIS PROJECT IS CREATED BY SHREYASI BHATTACHARYA
    </div>
    """,
    unsafe_allow_html=True
)