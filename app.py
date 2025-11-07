import streamlit as st

# Page settings
st.set_page_config(page_title="Tiny Calculator", layout="centered")

# --- Title Section ---
st.title("🧮 Tiny Calculator")

st.write("A simple calculator built using **Streamlit** and deployed on **Azure App Service**.")

# --- Input Fields ---
col1, col2 = st.columns(2)

with col1:
    a = st.number_input("Enter Number A", value=0.0, key="numA", format="%.6f")

with col2:
    b = st.number_input("Enter Number B", value=0.0, key="numB", format="%.6f")


# --- Operation Selection ---
operation = st.selectbox(
    "Choose Operation",
    ["Add (+)", "Subtract (-)", "Multiply (×)", "Divide (÷)"]
)

# --- Result Calculation ---
result = None
error_msg = None

if operation == "Add (+)":
    result = a + b
elif operation == "Subtract (-)":
    result = a - b
elif operation == "Multiply (×)":
    result = a * b
elif operation == "Divide (÷)":
    if b == 0:
        error_msg = "❌ Cannot divide by zero!"
    else:
        result = a / b


# --- Display Result ---
st.markdown("---")

if error_msg:
    st.error(error_msg)
else:
    st.success(f"✅ Result: **{result}**")




# --- Footer ---
st.markdown(
    """
    <br><br>
    <p style="text-align:center; font-size:14px; color:gray;">
        ✨ Design by <b>Viraj</b> ✨
    </p>
    """,
    unsafe_allow_html=True
)
