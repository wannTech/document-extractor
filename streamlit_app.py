import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Document Extractor", layout="wide")
st.title("📄 Intelligent Document Extractor")

API_URL = "http://localhost:8000"

uploaded_file = st.file_uploader("Upload PDF Invoice", type=["pdf"])

if uploaded_file:
    st.success(f"✅ {uploaded_file.name} uploaded")
    if st.button("🔍 Extract"):
        with st.spinner("Processing..."):
            files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
            try:
                response = requests.post(f"{API_URL}/extract", files=files, timeout=120)
                if response.status_code == 200:
                    result = response.json()
                    if result.get("status") == "success":
                        data = result.get("data", {})
                        st.success("✅ Extraction successful!")
                        col1, col2 = st.columns(2)
                        with col1:
                            st.write("**Invoice:**", data.get("invoice_number", "-"))
                            st.write("**Date:**", data.get("date", "-"))
                            st.write("**Vendor:**", data.get("vendor", "-"))
                            st.write("**Total:**", f"{data.get('currency', '')} {data.get('total_amount', '-')}")
                        with col2:
                            items = data.get("items", [])
                            if items:
                                st.dataframe(pd.DataFrame(items))
                    else:
                        st.error(f"Error: {result}")
                else:
                    st.error(f"HTTP {response.status_code}")
            except Exception as e:
                st.error(f"Error: {str(e)}")