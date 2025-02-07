import plotly.express as px
import pandas as pd
import streamlit as st


sader1402 = pd.read_excel('saderat.xlsx', sheet_name='آمار صادرات 1402', na_filter=True, skiprows=1)
sader1403 = pd.read_excel('saderat.xlsx', sheet_name='آمار صادرات 1403', na_filter=True)


def translate_country_name(country_name):
    country_dict = {
        "آذربایجان": "Azerbaijan", "آلمان": "Germany", "آمریکا": "United States",
        "استرالیا": "Australia", "افغانستان": "Afghanistan", "امارات": "United Arab Emirates",
        "انگلستان": "United Kingdom", "بحرین": "Bahrain", "تاجیکستان": "Tajikistan",
        "ترکمنستان": "Turkmenistan", "سوریه": "Syria", "عراق": "Iraq", "عمان": "Oman",
        "قطر": "Qatar", "لیبی": "Libya", "هلند": "Netherlands", "پاکستان": "Pakistan",
        "کانادا": "Canada", "کویت": "Kuwait",
    }
    return country_dict.get(country_name, country_name)

tab1 = st.tabs(["📊 نمودار نقشه جغرافیایی"])[0]

with tab1:
 
    numeric_data = sader1402.select_dtypes(include="number")
    categorical_data = sader1402.select_dtypes(include=['object'])

    if numeric_data.empty:
        st.error("❌ هیچ متغیر عددی در دیتاست وجود ندارد")
    else:
        columns_numeric = numeric_data.columns.tolist()
        columns_category = categorical_data.columns.tolist()
        
        value = st.selectbox("📌 متغیر کمی", columns_numeric)
        category = st.selectbox("📌 متغیر شامل کشورها", columns_category)
        
        sader1402[category] = sader1402[category].apply(translate_country_name)
        grouped_data = sader1402.groupby(category)[value].sum().reset_index()

        fig = px.choropleth(
            grouped_data,
            locations=category, 
            locationmode="country names",
            color=value,
            hover_name=category, 
            color_continuous_scale=px.colors.sequential.YlOrRd, 
            title="نقشه choropleth بر اساس مجموع مقادیر کشورها",
            labels={category: "کشورها", value: "مجموع مقادیر"}, 
            template="plotly_dark", 
            projection="natural earth",  
        )

        fig.update_geos(showcoastlines=True, coastlinecolor="white", showland=True, landcolor="black")
        fig.update_layout(
            title_font=dict(size=24, family="Arial", color="white"),
            coloraxis_colorbar_title="مقدار",
            font=dict(family="Verdana", size=14, color="white"),
            margin={"r": 0, "t": 50, "l": 0, "b": 0},
        )

        st.plotly_chart(fig)
