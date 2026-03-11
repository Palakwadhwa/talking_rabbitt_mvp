import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Talking Rabbitt – Conversational Data Analytics")

file = st.file_uploader("Upload your sales CSV")

if file:
    df = pd.read_csv(file)

    st.subheader("Preview Data")
    st.dataframe(df.head())

    question = st.text_input("Ask a question about your data")

    if question:
        if "highest revenue" in question.lower():

            result = df.groupby("Region")["Revenue"].sum()

            region = result.idxmax()
            value = result.max()

            st.success(f"{region} region has the highest revenue: {value}")

            st.subheader("Visualization")

            result.plot(kind="bar")
            st.pyplot(plt)

        elif "total revenue" in question.lower():

            total = df["Revenue"].sum()

            st.success(f"Total revenue: {total}")

        else:
            st.info("Try asking: Which region has highest revenue?")