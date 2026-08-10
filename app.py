import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Real Estate Data Analysis",
    page_icon="🏠"
)

st.title("🏠 Real Estate Data Analysis")
st.write("Explore housing prices and market trends.")

data = pd.DataFrame({
    "City": ["Daegu/대구", "Seoul/서울", "Busan/부산", "Pyeongtak/평택", "Seongnam/성남"],
    "Average Price": [525000, 285000, 250000, 240000, 210000]
})

st.subheader("Average Property Prices")
st.dataframe(data)

fig, ax = plt.subplots()
ax.bar(data["City"], data["Average Price"])
ax.set_ylabel("Average Price (£)")
ax.tick_params(axis="x", rotation=45)

st.pyplot(fig)
