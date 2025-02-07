import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import arabic_reshaper
from bidi.algorithm import get_display

sader1402 = pd.read_excel('saderat.xlsx', sheet_name='آمار صادرات 1402', na_filter=True, skiprows=1)
sader1403 = pd.read_excel('saderat.xlsx', sheet_name='آمار صادرات 1403', na_filter=True)

tab1 = st.tabs(["📊 نمودار مقایسه‌ای"])[0]

def _(text):
    return get_display(arabic_reshaper.reshape(str(text)))

with tab1:
    st.header("📊 نمودار مقایسه‌ای صادرات")

    def match_dataframes(sader1402, sader1403):
        
        sader1402 = sader1402.reset_index(drop=True)
        sader1403 = sader1403.reset_index(drop=True)

        common_columns = list(set(sader1403.columns).intersection(set(sader1402.columns)))
        sader1402_common = sader1402[common_columns]
        sader1403_common = sader1403[common_columns]

        min_rows = min(len(sader1403_common), len(sader1402_common))
        sader1402_common = sader1402_common.iloc[:min_rows]
        sader1403_common = sader1403_common.iloc[:min_rows]

        numeric_data_1402 = sader1402_common.select_dtypes(include="number")
        numeric_data_1403 = sader1403_common.select_dtypes(include="number")
        subtracted_data = numeric_data_1402 - numeric_data_1403
        subtracted_data = subtracted_data.dropna(how="all")

        matched_data = subtracted_data.copy()
        non_numeric_data = sader1403.select_dtypes(exclude="number").iloc[:min_rows].reset_index(drop=True)
        for column in non_numeric_data.columns:
            matched_data[column] = non_numeric_data[column]

        return matched_data

    data = match_dataframes(sader1402, sader1403)
    categorical_data = data.select_dtypes(include=['object'])
    numeric_data = data.select_dtypes(include="number")

    if categorical_data.empty:
        st.error("❌ هیچ داده دسته‌ای در دیتاست وجود ندارد.")
    else:
        columns_category = categorical_data.columns.tolist()
        columns_numeric = numeric_data.columns.tolist()
        value = st.selectbox("📌 متغیر کمی", columns_numeric)
        category = st.selectbox("📌 متغیر کیفی", columns_category)

        grouped_data = data.groupby(category)[value].sum().reset_index()
        grouped_data[category] = grouped_data[category].apply(_)
        
       
        colors = grouped_data[value].apply(lambda x: 'green' if x > 0 else 'red')

        fig, ax = plt.subplots(figsize=(10, 6))
        sns.set_style("whitegrid")
        bars = ax.barh(grouped_data[category], grouped_data[value], color=colors, alpha=0.8, edgecolor='black')

        ax.axvline(x=0, color='black', linewidth=1)

        for bar in bars:
            width = bar.get_width()
            label_x_pos = width + (0.02 * width if width > 0 else -0.05 * width)
            ax.text(label_x_pos, bar.get_y() + bar.get_height()/2, f'{width:.1f}', va='center', ha='left' if width > 0 else 'right', fontsize=12, color='black', fontweight='bold')

        plt.xlabel(_(value), fontsize=13, fontweight='bold')
        plt.ylabel(_(category), fontsize=13, fontweight='bold')
        plt.xticks(fontsize=12)
        plt.yticks(fontsize=12)

       
        st.pyplot(fig)
