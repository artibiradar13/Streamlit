import streamlit as st # type: ignore 
import requests # type: ignore

st.title("Live Currency Converter")

amount = st.number_input("Enter the amount in INR:", min_value=1)
target_currency = st.selectbox("Convert to:", ["USD", "EUR", "GBP", "JPY"])

if st.button("Convert"):
    url = "https://v6.exchangerate-api.com/v6/6f92cb298e5f18e58e59c0ba/latest/INR"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        if "conversion_rates" in data:
            rates = data["conversion_rates"]
            if target_currency in rates:
                rate = rates[target_currency]
                converted = rate * amount
                st.success(f"{amount} INR = {converted:.2f} {target_currency}")
    else:
        st.error("Failed to fetch exchange rates.")
