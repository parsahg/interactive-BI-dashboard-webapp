import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import arabic_reshaper
from bidi.algorithm import get_display

sader1402 = pd.read_excel('saderat.xlsx', sheet_name='آمار صادرات 1402', na_filter=True, skiprows=1)

tab1 = st.tabs(["Pie Chart"])[0]

def _(text):
    return get_display(arabic_reshaper.reshape(str(text)))

with tab1:
    st.header("📊 نمودار پای چارت حرفه‌ای")

    categorical_data = sader1402.select_dtypes(include=['object'])
    numeric_data = sader1402.select_dtypes(include="number")

    if categorical_data.empty:
        st.error("❌ هیچ داده دسته‌ای در دیتاست وجود ندارد.")
    elif numeric_data.empty:
        st.error("❌ هیچ متغیر عددی در دیتاست وجود ندارد")
    else:
        columns_category = categorical_data.columns.tolist()
        columns_numeric = numeric_data.columns.tolist()

        value = st.selectbox("📌 متغیر کمی", columns_numeric)
        category = st.selectbox("📌 متغیر کیفی", columns_category)

        if sader1402[value].isnull().all():
            st.error("❌ ستون انتخاب‌شده فقط مقادیر خالی دارد.")
        else:
            grouped_data = sader1402.groupby(category)[value].sum()
            total = grouped_data.sum()

           
            threshold = 0.02  
            filtered_data = grouped_data[grouped_data / total >= threshold]
            other_data = grouped_data[grouped_data / total < threshold]

            other_sum = other_data.sum()
            if other_sum > 0:
                filtered_data["سایر"] = other_sum

            fig, ax = plt.subplots()
            ax.pie(filtered_data, labels=[_(lbl) for lbl in filtered_data.index], autopct='%1.1f%%', startangle=140)
            ax.axis('equal')
            st.pyplot(fig)
           
            if not other_data.empty:
                st.subheader("📌 دسته‌های موجود در 'سایر':")
                other_df = pd.DataFrame({
                    "دسته": other_data.index,
                    "درصد": (other_data / total * 100).round(2)
                })
                st.write(other_df)
