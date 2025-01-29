import pandas as pd
import streamlit as st
import numpy as np
import matplotlib as mt
import plotly as pl
import plotly.express as px
from blib2to3.pgen2.token import PERCENT
from dask.dataframe.methods import values
from docutils.parsers.rst.directives import percentage
from streamlit import title
from wordcloud import WordCloud, STOPWORDS
sader1402 = pd.read_excel('/home/parsahg/R workspace/minoo/saderat.xlsx',
                          sheet_name='آمار صادرات 1402',
                          na_filter=True,skiprows=1)

sader1403 = pd.read_excel('/home/parsahg/R workspace/minoo/saderat.xlsx',
                          sheet_name='آمار صادرات 1403',
                          na_filter=True)
# Create tabs
tab1, tab2, tab3 = st.tabs(["overall", "correlation", "barchart"])

# Content for Tab 1
with tab1:
    st.header("Welcome to Tab 1")
    st.write("This is the content of Tab 1")
    columns = sader1402.columns.tolist()
    category_col = st.selectbox("select category column",columns)
    subcategroy1_col = st.selectbox("select the first sub category",columns)
    subcategory2_col = st.selectbox ("select the second sub category",columns)
    value_column = st.selectbox ('select the value for treemap',columns)
    if len({category_col,subcategroy1_col,subcategory2_col,value_column})<4 :
        st.error ("you must choose all categories first")
    else:
        if st.button ("generate treemap"):
            df = sader1402[[category_col,subcategroy1_col,subcategory2_col,value_column]]
            df.columns = ["category",'subcategory1',"subcategory2",'value']
        treemap = px.treemap (
            data_frame=sader1402,
            path= [category_col,subcategroy1_col,subcategory2_col],
            values= value_column,
            color= value_column,
            hover_data= [value_column],
            title= "treemap",
            custom_data=['Category', 'Sub-Category 1', 'Sub-Category 2', 'Value'],

        )
    treemap.update_traces(hovertemplate=f'<b>%{label}</b><br>Value: %{value_column}<br>Percentage: %{customdata[1]:.2f}%')
    st.plotly_chart(treemap)
# Content for Tab 2
with tab2:
    st.header("Welcome to Tab 2")
    st.write("This is the content of Tab 2")

# Content for Tab 3
with tab3:
    st.header("Welcome to Tab 3")
    st.write("This is the content of Tab 3")


