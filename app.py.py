import streamlit as st
import pandas as pd

st.set_page_config(page_title="AL ZAHRAA System", layout="wide")

# ---- BRAND HEADER ----
st.markdown("""
<div style='background: linear-gradient(90deg,#0F5132,#1E7F5C);
padding:15px;border-radius:10px'>
<h2 style='color:white'>AL ZAHRAA FOODS INDUSTRIES LLC</h2>
<p style='color:#D1E7DD'>Smart Sales & Sample System</p>
</div>
""", unsafe_allow_html=True)

# ---- MENU ----
menu = st.sidebar.selectbox("Select Panel",
["Dashboard", "Sales Form", "QC Panel", "Director Panel", "ASB Panel"])

# ---- DUMMY DATA ----
if "data" not in st.session_state:
    st.session_state.data = []

df = pd.DataFrame(st.session_state.data)

# ---------------- DASHBOARD ----------------
if menu == "Dashboard":

    st.subheader("📊 Dashboard")

    st.metric("Total Leads", len(df))

# ---------------- SALES ----------------
elif menu == "Sales Form":

    st.subheader("📝 New Sample Request")

    client = st.text_input("Client Name")
    company = st.text_input("Company")
    application = st.selectbox("Application", ["Dairy", "Beverage", "Bakery"])
    flavour = st.text_input("Flavour")

    if st.button("Submit"):

        st.session_state.data.append({
            "Client": client,
            "Company": company,
            "Application": application,
            "Flavour": flavour,
            "Status": "Sales Submitted"
        })

        st.success("✅ Submitted Successfully")
        st.balloons()

# ---------------- QC ----------------
elif menu == "QC Panel":

    st.subheader("🧪 QC Panel")

    st.dataframe(df)

# ---------------- DIRECTOR ----------------
elif menu == "Director Panel":

    st.subheader("👔 Approval Panel")

    st.dataframe(df)

# ---------------- ASB ----------------
elif menu == "ASB Panel":

    st.subheader("🧠 ASB Private")

    st.warning("Private Strategy Panel")