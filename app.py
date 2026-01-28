import streamlit as st
import os
from dotenv import load_dotenv

from executor import execute_step

load_dotenv()

st.set_page_config(page_title="Agentic Calculator", page_icon="🧮")
st.title("LangChain Agentic Calculator (3 Numbers)")

st.markdown("### Enter Numbers")
num1 = st.number_input("Number 1", value=0.0)
num2 = st.number_input("Number 2", value=0.0)
num3 = st.number_input("Number 3", value=0.0)

st.markdown("### Enter Operations")
op1 = st.selectbox(
    "Operation 1 (Number1 ? Number2)",
    ["add", "subtract", "multiply", "divide"]
)

op2 = st.selectbox(
    "Operation 2 (Result ? Number3)",
    ["add", "subtract", "multiply", "divide"]
)

if st.button("Calculate"):
    try:
        # First operation
        res1 = execute_step(op1, num1, num2)

        # Second operation
        res2 = execute_step(op2, res1, num3)

        st.success(f"✅ Final Result: {res2}")

    except Exception as e:
        st.error(f"❌ Error: {e}")
