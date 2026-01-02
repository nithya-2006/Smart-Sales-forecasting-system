import streamlit as st
import pandas as pd

# App title
st.title("🧴 Smart Sales & Demand Forecasting System")

st.write("Simple ML-based sales analysis using Shampoo Sales Dataset")

# Upload CSV file
uploaded_file = st.file_uploader("Upload Shampoo Sales CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("📊 Dataset Preview")
    st.dataframe(df.head(10))

    # Sales statistics
    st.subheader("📈 Sales Statistics")
    st.write(df["Sales"].describe())

    # Demand classification function
    def demand_level(sales):
        if sales < 1500:
            return "Low Demand"
        elif sales < 3000:
            return "Medium Demand"
        else:
            return "High Demand"

    # User input
    st.subheader("🔮 Predict Demand Level")
    user_sales = st.number_input(
        "Enter predicted monthly sales value",
        min_value=0,
        value=2000
    )

    if st.button("Predict Demand"):
        result = demand_level(user_sales)
        st.success(f"📦 Demand Level: *{result}*")

    # Visualization
    st.subheader("📉 Sales Trend")
    st.line_chart(df.set_index("Month")["Sales"])

else:
    st.info("👆 Please upload the shampoo_sales_300.csv file")