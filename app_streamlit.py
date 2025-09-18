import streamlit as st
from soql_ai_tool import generate_SOQL_query
from data_extensions import SFMC_SCHEMA

st.set_page_config(page_title="SFMC SOQL AI Tool", layout="wide")

st.title("Salesforce Marketing Cloud SOQL AI Tool")
st.write("Enter a natural language request, and the tool will generate the corresponding SFMC SOQL query.")

# Input from user
prompt = st.text_area(
    "Your Request:",
    placeholder="e.g., Fetch distinct vehicles from VehicleData DE"
)

# Display Data Extension schemas
st.subheader("Underlying Data Extension Schemas:")
for de_name, fields in SFMC_SCHEMA.items():
    with st.expander(de_name):
        for field_name, field_type in fields.items():
            st.write(f"{field_name} ({field_type})")

# Generate SOQL
if st.button("Generate SOQL"):
    if prompt:
        generated_SOQL = generate_SOQL_query(prompt)
        st.subheader("Generated SOQL Query:")
        st.code(generated_SOQL)
    else:
        st.warning("Please enter a prompt first!")
