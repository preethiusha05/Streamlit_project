import streamlit as st
import pandas as pd
import numpy as np

st.title("supermarket sales Analysis Dashboard")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    
    st.subheader("Dataset Preview")
    st.write(df.head())

    
    columns = df.columns.tolist()
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns

    
    st.subheader(" Bar Chart")
    col1 = st.selectbox("Select Column for Bar Chart", columns)

    bar_data = df[col1].value_counts()
    st.bar_chart(bar_data)

    
    st.subheader("Line Chart")
    if len(numeric_cols) >= 1:
        line_col = st.selectbox("Select Numeric Column for Line Chart", numeric_cols)
        st.line_chart(df[line_col])

    
    st.subheader("Area Chart")
    if len(numeric_cols) >= 1:
        area_col = st.selectbox("Select Numeric Column for Area Chart", numeric_cols)
        st.area_chart(df[area_col])

    
    st.subheader(" Histogram")

    if len(numeric_cols) >= 1:
        hist_col = st.selectbox("Select Column for Histogram", numeric_cols)

        data = df[hist_col].dropna()

        hist_values, bin_edges = np.histogram(data, bins=10)

        hist_df = pd.DataFrame({
            "Bins": bin_edges[:-1],
            "Frequency": hist_values
        })

        st.bar_chart(hist_df.set_index("Bins"))

    
    st.subheader("Scatter Plot")

    if len(numeric_cols) >= 2:
        x_axis = st.selectbox("Select X-axis", numeric_cols, key="scatter_x")
        y_axis = st.selectbox("Select Y-axis", numeric_cols, key="scatter_y")

        scatter_data = df[[x_axis, y_axis]].dropna()
        st.scatter_chart(scatter_data)
    else:
        st.warning("Need at least 2 numeric columns for scatter plot")

else:
    st.info(" Please upload a CSV file to start analysis")