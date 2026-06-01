import streamlit as st
import requests

API_URL = "http://backend:8000/calculate"

st.set_page_config(page_title="SmartQuote B2B", page_icon="📦")
st.title("SmartQuote B2B Engine")
st.markdown("Automated Quotation Generation System")

with st.form("quote_form"):
    st.subheader("Client & Material Details")
    
    client_id = st.number_input("Client ID", min_value=1, step=1)
    material_sku = st.text_input("Material SKU (e.g., STEEL-001)")
    quantity = st.number_input("Quantity", min_value=1, step=1)
    
    tier_name = st.selectbox("Discount Tier", ["None", "Bulk Discount", "Premium Rush"])
    
    submitted = st.form_submit_button("Generate Quote")

if submitted:
    if not material_sku:
        st.warning("Please enter a valid Material SKU.")
    else:
        payload = {
            "client_id": client_id,
            "material_sku": material_sku,
            "quantity": quantity,
            "tier_name": None if tier_name == "None" else tier_name
        }
        
        try:
            response = requests.post(API_URL, json=payload)
            
            if response.status_code == 200:
                data = response.json()
                st.success("Quote Generated Successfully!")
                
                col1, col2, col3 = st.columns(3)
                col1.metric("Base Cost", f"${data['base_cost']}")
                col2.metric("Multiplier", f"x {data['applied_multiplier']}")
                col3.metric("Final Price", f"${data['final_quote_price']}")
                
            elif response.status_code == 404:
                st.error("Error: Material SKU not found in the database.")
            
            else:
                st.error(f"Error {response.status_code}: Something went wrong.")
                
        except requests.exceptions.ConnectionError:
            st.error("Critical Error: Could not connect to the API. Is the backend running?")