import pandas as pd
import streamlit as st
import seaborn as sns
import time
import numpy as np
import matplotlib as mt
import plotly as pl
import plotly.express as px
import matplotlib.pyplot as plt
from blib2to3.pgen2.token import PERCENT
from dask.dataframe.methods import values
from docutils.parsers.rst.directives import percentage
from gmpy2 import Default
from streamlit import title, bar_chart
from wordcloud import WordCloud, STOPWORDS
from bidi.algorithm import get_display
import arabic_reshaper
from streamlit_option_menu import option_menu
with st.sidebar:
    selected_options = option_menu(
        menu_title=None,
        options= ['home','treemap','line_chart','barplot','piechart','map','divergance','scatterplot'],
    )
# اضافه کردن CSS برای زیباتر کردن دکمه‌ها، فونت‌ها و دیگر عناصر
st.markdown("""
    <style>
    /* تغییر رنگ اسکرول‌بار */
    ::-webkit-scrollbar {
        width: 12px;
    }
    ::-webkit-scrollbar-track {
        background: #1A1A1A;
    }
    ::-webkit-scrollbar-thumb {
        background: #FFD700;
        border-radius: 10px;
    }

    /* تغییر رنگ هدر و تیترها */
    header {
        background-color: #0D0D0D !important;
    }
    h1 {
        color: #FFD700 !important;
        text-align: center;
        font-size: 48px !important;
    }
    h2 {
        color: #FFD700 !important;
        text-align: center;
        font-size: 36px !important;
    }
    h3 {
        color: #FFD700 !important;
        text-align: center;
        font-size: 28px !important;
    }

    /* تغییر استایل دکمه‌ها */
    .stButton>button {
        background-color: #FFD700 !important;
        color: #0D0D0D !important; /* متن مشکی */
        border-radius: 8px;
        border: none;
        padding: 15px 30px;
        font-weight: bold;
        font-size: 20px !important;
    }
    .stButton>button:hover {
        background-color: #E6B800 !important;
        color: #000000 !important; /* متن مشکی‌تر در هاور */
    }

    /* تغییر ظاهر چک‌باکس */
    .stCheckbox div {
        color: #FFD700 !important;
        font-weight: bold;
        font-size: 22px !important;
    }

    /* تغییر استایل ویجت‌های ورودی */
    .stTextInput>div>div>input, .stTextArea>div>textarea {
        background-color: #1A1A1A !important;
        color: #FFD700 !important;
        border-radius: 5px;
        font-size: 22px !important;
        padding: 15px !important;
    }

    /* تغییر رنگ سایدبار */
    .css-1lcbmhc {
        background-color: #121212 !important;
    }

    /* تغییر متن‌های عادی */
    p, span, label {
        font-size: 24px !important;
    }
    </style>
    """, unsafe_allow_html=True)



def main():
    try:
        if 2+2 ==4 :
            st.title ('dashboard')
        # Convert input to integer (this may raise an error if input is not a number)

        # Perform some operations

    except Exception as e:
        # Handle the error gracefully
        # You can log the error or show a generic message
        st.write("An error occurred. Please try again.")


sader1402 = pd.read_excel('/home/parsahg/R workspace/minoo/saderat.xlsx',
                          sheet_name='آمار صادرات 1402',
                          na_filter=True,skiprows=1)

sader1403 = pd.read_excel('/home/parsahg/R workspace/minoo/saderat.xlsx',
                          sheet_name='آمار صادرات 1403',
                          na_filter=True)



if __name__ == "__main__":
    main()


color_palette = [

    '#1f77b4',  # Blue

    '#ff7f0e',  # Orange

    '#2ca02c',  # Green

    '#d62728',  # Red

    '#9467bd',  # Purple

    '#8c564b',  # Brown

    '#e377c2',  # Pink

    '#7f7f7f',  # Gray

    '#bcbd22',  # Yellow-green

    '#17becf'   # Cyan

]


def match_dataframes(sader1402, sader1403):
        matched_data = pd.DataFrame()
        sader1402 = pd.DataFrame(sader1402)
        sader1402 = sader1402.reset_index(drop=True)
        sader1403 = pd.DataFrame(sader1403)
        sader1403 = sader1403.reset_index(drop=True)
        # get common columns
        common_columns = list(set(sader1403.columns).intersection(set(sader1402.columns)))
        # get common columns
        sader1402_common = sader1402[common_columns]
        sader1403_common = sader1403[common_columns]
        # trim rows

        min_rows = min(len(sader1403_common), len(sader1402_common))
        sader1402_common = sader1402_common.iloc[:min_rows]
        sader1403_common = sader1403_common.iloc[:min_rows]
        # substract the two datasets
        sader1402_common = sader1402.select_dtypes(include="number")
        sader1403_common = sader1403.select_dtypes(include="number")
        substacted_data = sader1402_common - sader1403_common
        substacted_data = substacted_data.dropna(how="all")
        # store it in empty dataset #this one has NA up
        for column in substacted_data.columns:
            matched_data[column] = substacted_data[column]
        # return the non numeric values
        non_numeric_sader1403 = sader1403.select_dtypes(exclude="number").reindex(range(min_rows)).reset_index(
            drop=True)
        for column in non_numeric_sader1403.columns:
            matched_data[column] = non_numeric_sader1403[column]
            matched_data = matched_data
        return matched_data

matched_data = match_dataframes(sader1402, sader1403)
def _(text):
        return get_display(arabic_reshaper.reshape(str(text)))

    # Dataset options

month_dict_1402 = {
        'فروردین': "فروردین 1402",
        'اردیبهشت': "اردیبهشت 1402",
        'خرداد': "خرداد 1402",
        'تیر': "تیر 1402",
        'مرداد': "مرداد 1402",
        'شهریور': "شهریور 1402",
        'مهر': "مهر 1402",
        'آبان': "آبان 1402",
        'آذر': "آذر 1402",
        'دی': "دی 1402",
        'بهمن': "بهمن 1402",
        'اسفند': "اسفند 1402"
    }
month_dict_1403 = {
        'فروردین': "فروردین 1403",
        'اردیبهشت': "اردیبهشت 1403",
        'خرداد': "خرداد 1403",
        'تیر': "تیر 1403",
        'مرداد': "مرداد 1403",
        'شهریور': "شهریور 1403",
        'مهر': "مهر 1403",
        'آبان': "آبان 1403",
        'آذر': "آذر 1403",
        'دی': "دی 1403",
        'بهمن': "بهمن 1403",
        'اسفند': "اسفند 1403"
    }
sader1402["سال"] = 1402
sader1403["سال"] = 1403

sader1402['ماه ارسال'] = sader1402['ماه ارسال'].map(month_dict_1402)
sader1403['ماه ارسال'] = sader1403['ماه ارسال'].map(month_dict_1403)


combined_data = pd.concat([sader1402, sader1403], ignore_index=True)

date_order = [
        f"{month} 1402" for month in ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور",
                                       "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]
    ] + [
        f"{month} 1403" for month in ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور",
                                       "مهر"]
    ]
combined_data['ماه ارسال'] = pd.Categorical(combined_data["ماه ارسال"], categories=date_order, ordered=True)
combined_data = combined_data.sort_values('ماه ارسال')
    # Function to calculate luminance
def calculate_luminance(rgb):
        r, g, b = [x / 255.0 for x in rgb]
        luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
        return luminance

    # Convert hex to RGB
def hex_to_rgb(hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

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

dataset_options = {
        "دیتای اول":combined_data,
        "دیتای تفاضل گیری شده": matched_data
    }
dataset_options2 = {
        "دیتای 1402 تا 1403": combined_data,
        "دیتای مقایسه دو سال": matched_data
    }


if selected_options == 'treemap':
        #creating the UI
        st.header("📊 نمودار تریمپ")
        selected_dataset = st.radio(
            "دیتاست موردنظر را انتخاب کنید",
            options=list(dataset_options2.keys()),
            key="treemap"
        )
        selected_data = dataset_options2[selected_dataset]

        categorical_data = selected_data.select_dtypes(include=['object'])
        numeric_data = selected_data.select_dtypes(include="number")
        numeric_columns = numeric_data.columns.tolist()
        categorical_columns = categorical_data.columns.tolist()
        #creating user input

        category_col = st.selectbox("📌 متغیر کیفی",categorical_columns)
        subcategroy1_col = st.selectbox("📌 زیرشاخه اول را انتخاب کنید",categorical_columns)
        subcategory2_col = st.selectbox("📌 زیرشاخه دوم را انتخاب کنید",categorical_columns)
        value_column = st.selectbox('📌 متغیر کمی',numeric_columns)
        treemap_button = st.button('ایجاد نمودار',key='tree')
        #error type
        if len({category_col,subcategroy1_col,subcategory2_col,value_column})<4 :
                st.error ("you must choose all categories first")
        else:
            if treemap_button:
                #CREATING DATA HIERARCHY
                hierarchydata = sader1402[[category_col,subcategroy1_col,subcategory2_col,value_column]]
                hierarchydata.columns = ["category",'subcategory1',"subcategory2",'value']

                #filter data
                filtered_data = hierarchydata[hierarchydata['value'] != 0]
                filtered_data = filtered_data.dropna()
                total_value = filtered_data['value'].sum()
                filtered_data['percentage'] = (filtered_data['value'] / total_value) * 100
                filtered_data['percentage'] = filtered_data['percentage'].map('{:.2f}%'.format)

                if categorical_data.empty:
                    st.error("❌ هیچ داده دسته‌ای در دیتاست وجود ندارد.")
                elif numeric_data.empty:
                    st.error("❌ هیچ متغیر عددی در دیتاست وجود ندارد")

                # Create the treemap
                treemap = px.treemap(
                    data_frame=filtered_data,
                    path=['category', 'subcategory1', 'subcategory2'],
                    values='value',
                    color='category',
                    color_discrete_sequence=color_palette,  # Use the custom color palette
                    hover_data={'value': True, 'percentage': '.2f'},
                    title="Treemap",
                    width=800,
                    height=600
                )

                # Update traces for better text and hover info
                treemap.update_traces(
                    textinfo="label+text+value+percent parent+percent entry",
                    texttemplate="%{label}<br>Value: %{value}<br>Category Percentage: %{percentParent:.2%}<br>Entry Percentage: %{percentEntry:.2%}",
                    marker=dict(
                        line=dict(color='#000000', width=1)
                    ),
                    textfont=dict(
                        size=20,
                        color="white"
                    )
                )

                # Update layout for a more appealing look
                treemap.update_layout(
                    title_font_size=32,
                    title_font_color='DarkBlue',
                    font=dict(
                        family="Arial, sans-serif",
                        size=20,
                        color="RebeccaPurple"
                    ),
                    hoverlabel=dict(
                        bgcolor="white",
                        font_size=24,
                        font_family="Arial"
                    )
                )

                # Show the treemap in the Streamlit app with a unique key
                st.plotly_chart(treemap, key="unique_treemap_key")

if selected_options == "line_chart":
        st.header("📊 نمودار خطی")
        selected_dataset = st.radio(
            "دیتاست مورد نظر را انتخاب کنید",
            options=list(dataset_options.keys()),
            key="dataset_radio"
        )
        selected_data = dataset_options[selected_dataset]

        # Display selected dataset
        st.write(f"دیتا ست انتخاب شده: **{selected_dataset}**")
        st.dataframe(selected_data)

        # Get valid columns for the selected dataset
        categorical_data = selected_data.select_dtypes(include=['object'])
        numeric_data = selected_data.select_dtypes(include="number")
        numeric_columns = selected_data.columns.tolist()
        categorical_columns = categorical_data.columns.tolist()


            # Let the user choose the category and value columns
        category = st.selectbox("📌 متغیر کیفی", categorical_columns, key="category_linechart")
        value = st.selectbox("📌 متغیر کمی", numeric_columns, key="value_linechart")
        linechart_button = st.button('ایجاد نمودار',key='line')
            # Generate the plot

            # Aggregate data by month and category
        aggregated_data = selected_data.groupby(['ماه ارسال', category])[value].sum().reset_index()

            # Sort the aggregated data by the categorical 'ماه ارسال' column
        aggregated_data = aggregated_data.sort_values('ماه ارسال')

            # Get unique subcategories for the dropdown
        subcategories = aggregated_data[category].unique()

            # Add a dropdown for subcategory selection
        selected_subcategory = st.multiselect(
                "یک زیرشاخه تعریف کنید",
                options=["All"] + list(subcategories),  # Include "All" option
                key='asdfasfd',default=['All']  # Default to "All"
            )

            # Filter data based on the selected subcategory
        if not selected_subcategory or "All" in selected_subcategory:
                filtered_data = aggregated_data  # Show all subcategories
        else:
                filtered_data = aggregated_data[aggregated_data[category].isin(selected_subcategory)]
            # Generate the plot with the filtered data
        if linechart_button:
                fig = px.line(
                    filtered_data,
                    x='ماه ارسال',
                    y=value,
                    title='Time Series',
                    color=category if len(selected_subcategory)!=1 or "All" in selected_subcategory else None,
                    # Disable color mapping if a single subcategory is selected
                    markers=True,
                    labels={'ماه ارسال': 'Month', value: 'Value'},
                    template='plotly_dark',
                    line_shape='linear',  # Smooth lines
                    color_discrete_sequence=px.colors.qualitative.Plotly,  # Use a better color palette
                )

                # Add data labels to the chart
                fig.update_traces(
                    textfont=dict(size=20, color='white'),  # Customize the text font
                    marker=dict(size=16, line=dict(width=2, color='DarkSlateGrey')),  # Enhance markers
                    line=dict(width=2.5),  # Thicker lines
                )

                # Update layout for better aesthetics
                fig.update_layout(
                    title={
                        'text': "Time Series Analysis",
                        'y': 0.95,
                        'x': 0.5,
                        'xanchor': 'center',
                        'yanchor': 'top',
                        'font': dict(size=32, color='white', family='Arial, sans-serif'),
                    },
                    xaxis_title="Month",
                    yaxis_title="Value",
                    font=dict(
                        family="Arial, sans-serif",
                        size=24,
                        color="white"
                    ),
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    legend=dict(
                        title_text='Category',
                        font=dict(size=24, color='white'),
                        bgcolor='rgba(0,0,0,0.5)',
                        bordercolor='gray',
                        borderwidth=1,
                    ),
                    hoverlabel=dict(
                        bgcolor='black',
                        font_size=24,
                        font_family='Arial, sans-serif',
                    ),
                    margin=dict(l=50, r=50, t=80, b=50),  # Adjust margins
                )

                # Display the chart in Streamlit
                st.plotly_chart(fig, use_container_width=True)  # Loading Spinner

    # Content for Tab 3
if selected_options == 'barplot':  # line
        st.header("📊 نمودار میله ای")
        selected_dataset = st.radio(
            "دیتاست موردنظر را انتخاب کنید",
            options=list(dataset_options2.keys()),
            key="bar chart"
        )
        selected_data = dataset_options2[selected_dataset]
        if selected_dataset == "دیتای 1402 تا 1403":
            start_month, end_month = st.select_slider(
                "انتخاب بازه‌ی ماهیانه:",
                options=date_order,
                value=(date_order[0], date_order[-1]),key="jfaoif"
                )
            filtered_df = selected_data[(selected_data['ماه ارسال'] >= start_month) & (selected_data['ماه ارسال'] <= end_month)]
            categorical_data = filtered_df.select_dtypes(include=['object'])
            numeric_data = filtered_df.select_dtypes(include="number")
            numeric_columns = filtered_df.columns.tolist()
            categorical_columns = categorical_data.columns.tolist()

            category_col = st.selectbox("📌 متغیر کیفی اول", categorical_columns)
            subcategory1_col = st.selectbox("📌 متغیر کیفی دوم", categorical_columns)
            value_column = st.selectbox("📌 متغیر کمی", numeric_columns)
            if len({category_col, subcategory1_col, value_column}) < 3:
                st.error("تمام گزینه های بالا باید انتخاب شود")
            else:
                if st.button("ایجاد نمودار",key='bar'):
                    fig1 = px.bar(filtered_df, x=category_col, y=value_column, color=subcategory1_col, barmode='group',log_y=True)
                    st.plotly_chart(fig1)

        else:
            categorical_data = sader1402.select_dtypes(include=['object'])
            numeric_data = sader1402.select_dtypes(include="number")
            numeric_columns = numeric_data.columns.tolist()
            categorical_columns = categorical_data.columns.tolist()

            category_col = st.selectbox("📌 متغیر کیفی اول", categorical_columns)
            subcategory1_col = st.selectbox("📌 متغیر کیفی دوم", categorical_columns)
            value_column = st.selectbox("📌 متغیر کمی", numeric_columns)
            if len({category_col, subcategory1_col, value_column}) < 3:
                st.error("تمام گزینه های بالا باید انتخاب شود")
            else:
                if st.button("ایجاد نمودار",key='bar'):
                    fig1 = px.bar(sader1402, x=category_col, y=value_column, color=subcategory1_col, barmode='group',log_y=True)
                    fig1.update_layout(title="نمودار 1402")
                    st.plotly_chart(fig1)

                    fig2 = px.bar(sader1403, x=category_col, y=value_column, color=subcategory1_col, barmode='group',log_y=True)
                    fig2.update_layout(title="نمودار 1403")
                    st.plotly_chart(fig2)

if selected_options == 'piechart':  # line
        st.header("📊 نمودار پای چارت")
        selected_dataset = st.radio(
            "دیتاست مورد نظر را انتخاب کنید",
            options=list(dataset_options2.keys()),
            key="pie chart"
        )
        selected_data = dataset_options2[selected_dataset]


        if selected_dataset == "دیتای 1402 تا 1403":
            start_month, end_month = st.select_slider(
                "انتخاب بازه‌ی ماهیانه:",
                options=date_order,
                value=(date_order[0], date_order[-1]),key='9895f'
                )

            filtered_df = selected_data[(selected_data['ماه ارسال'] >= start_month) & (selected_data['ماه ارسال'] <= end_month)]

            categorical_data = filtered_df.select_dtypes(include=['object'])
            numeric_data = filtered_df.select_dtypes(include="number")

            if categorical_data.empty:
                st.error("❌ هیچ داده دسته‌ای در دیتاست وجود ندارد.")
            elif numeric_data.empty:
                st.error("❌ هیچ متغیر عددی در دیتاست وجود ندارد")
            else:
                columns_category = categorical_data.columns.tolist()
                columns_numeric = numeric_data.columns.tolist()

                value = st.selectbox("📌 متغیر کمی", columns_numeric,key='bbbb')
                category = st.selectbox("📌 متغیر کیفی", columns_category,key='aa')
                piechart_button = st.button('ایجاد نمودار',key='pie')
                if filtered_df[value].isnull().all():
                    st.error("❌ ستون انتخاب‌شده فقط مقادیر خالی دارد.")
                else:
                    grouped_data = filtered_df.groupby(category)[value].sum()
                    total = grouped_data.sum()

                    threshold = 0.02
                    filtered_data = grouped_data[grouped_data / total >= threshold]
                    other_data = grouped_data[grouped_data / total < threshold]

                    other_sum = other_data.sum()
                    if other_sum > 0:
                        filtered_data["سایر"] = other_sum
                    if piechart_button:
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
        else:
            categorical_data = sader1402.select_dtypes(include=['object'])
            numeric_data = sader1402.select_dtypes(include="number")

            if categorical_data.empty:
                st.error("❌ هیچ داده دسته‌ای در دیتاست وجود ندارد.")
            elif numeric_data.empty:
                st.error("❌ هیچ متغیر عددی در دیتاست وجود ندارد")
            else:
                columns_category = categorical_data.columns.tolist()
                columns_numeric = numeric_data.columns.tolist()

                value = st.selectbox("📌 متغیر کمی", columns_numeric,key='bbbb')
                category = st.selectbox("📌 متغیر کیفی", columns_category,key='aa')
                piechart_button = st.button('ایجاد نمودار',key='pie')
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
                    if piechart_button:
                        fig, ax = plt.subplots()
                        ax.set_title(_("نمودار 1402"), fontsize=16)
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


                    grouped_data1 = sader1403.groupby(category)[value].sum()
                    total1 = grouped_data.sum()

                    filtered_data1 = grouped_data1[grouped_data1 / total1 >= threshold]
                    other_data1 = grouped_data1[grouped_data1 / total < threshold]

                    other_sum1 = other_data1.sum()
                    if other_sum1 > 0:
                        filtered_data1["سایر"] = other_sum1
                        if piechart_button:
                            fig, ax = plt.subplots()
                            ax.set_title(_("نمودار 1403"), fontsize=14)
                            ax.pie(filtered_data1, labels=[_(lbl) for lbl in filtered_data1.index], autopct='%1.1f%%', startangle=140)
                            ax.axis('equal')
                            st.pyplot(fig)
                            if not other_data1.empty:
                                st.subheader("📌 دسته‌های موجود در 'سایر':")
                                other_df1 = pd.DataFrame({
                                    "دسته": other_data1.index,
                                    "درصد": (other_data1 / total * 100).round(2)
                                })
                                st.write(other_df1)

if selected_options == 'map':  # line
        st.header("📊 نمودار نقشه جغرافیایی")
        selected_dataset = st.radio(
            "دیتاست مورنظر را انتخاب کنید",
            options=list(dataset_options2.keys()),
            key="map"
        )
        selected_data = dataset_options2[selected_dataset]
        if selected_dataset == "دیتای 1402 تا 1403":
            start_month, end_month = st.select_slider(
                "انتخاب بازه‌ی ماهیانه:",
                options=date_order,
                value=(date_order[0], date_order[-1]),key='65fas'
                )

            filtered_df = selected_data[(selected_data['ماه ارسال'] >= start_month) & (selected_data['ماه ارسال'] <= end_month)]
            numeric_data = filtered_df.select_dtypes(include="number")
            categorical_data = filtered_df.select_dtypes(include=['object'])

            if numeric_data.empty:
                st.error("❌ هیچ متغیر عددی در دیتاست وجود ندارد")
            else:
                columns_numeric = numeric_data.columns.tolist()

                value = st.selectbox("📌 متغیر کمی", columns_numeric,key='value_map')

                filtered_df['بازار '] = filtered_df['بازار '].apply(translate_country_name)
                grouped_data = filtered_df.groupby('بازار ')[value].sum().reset_index()

                fig = px.choropleth(
                    grouped_data,
                    locations='بازار ',
                    locationmode="country names",
                    color=value,
                    hover_name='بازار ',
                    color_continuous_scale=px.colors.sequential.YlOrRd,
                    title="نقشه choropleth بر اساس مجموع مقادیر کشورها",
                    labels={'بازار ': "کشورها", value: "مجموع مقادیر"},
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
        else:
            numeric_data = selected_data.select_dtypes(include="number")
            categorical_data = selected_data.select_dtypes(include=['object'])

            if numeric_data.empty:
                st.error("❌ هیچ متغیر عددی در دیتاست وجود ندارد")
            else:
                columns_numeric = numeric_data.columns.tolist()

                value = st.selectbox("📌 متغیر کمی", columns_numeric,key='value_map')

                sader1402['بازار '] = sader1402['بازار '].apply(translate_country_name)
                grouped_data = sader1402.groupby('بازار ')[value].sum().reset_index()

                sader1403['بازار '] = sader1403['بازار '].apply(translate_country_name)
                grouped_data1 = sader1403.groupby('بازار ')[value].sum().reset_index()
                fig = px.choropleth(
                    grouped_data,
                    locations='بازار ',
                    locationmode="country names",
                    color=value,
                    hover_name='بازار ',
                    color_continuous_scale=px.colors.sequential.YlOrRd,
                    title='نقشه جغرافیایی 1402',
                    labels={'بازار ': "کشورها", value: "مجموع مقادیر"},
                    template="plotly_dark",
                    projection="natural earth",
                )
                fig1 = px.choropleth(
                                grouped_data1,
                                locations='بازار ',
                                locationmode="country names",
                                color=value,
                                hover_name='بازار ',
                                color_continuous_scale=px.colors.sequential.YlOrRd,
                                title="نقشه جفرافیایی 1403",
                                labels={'بازار ': "کشورها", value: "مجموع مقادیر"},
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

                fig1.update_geos(showcoastlines=True, coastlinecolor="white", showland=True, landcolor="black")
                fig1.update_layout(
                    title_font=dict(size=24, family="Arial", color="white"),
                    coloraxis_colorbar_title="مقدار",
                    font=dict(family="Verdana", size=14, color="white"),
                    margin={"r": 0, "t": 50, "l": 0, "b": 0},
                )
                st.plotly_chart(fig)
                st.plotly_chart(fig1)

if selected_options == 'divergance':  # line
        st.header("📊 نمودار مقایسه‌ای صادرات")
        data = match_dataframes(sader1402, sader1403)
        categorical_data = data.select_dtypes(include=['object'])
        numeric_data = data.select_dtypes(include="number")

        if categorical_data.empty:
            st.error("❌ هیچ داده دسته‌ای در دیتاست وجود ندارد.")
        else:
            columns_category = categorical_data.columns.tolist()
            columns_numeric = numeric_data.columns.tolist()
            value = st.selectbox("📌 متغیر کمی", columns_numeric)
            category = st.selectbox("📌 متغیر کیفی", columns_category,key='tab6')
            diverging_button = st.button('ایجاد نمودار',key='diver')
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
                ax.text(label_x_pos, bar.get_y() + bar.get_height() / 2, f'{width:.1f}', va='center',
                        ha='left' if width > 0 else 'right', fontsize=24, color='black', fontweight='bold')
            if diverging_button:
                plt.xlabel(_(value), fontsize=13, fontweight='bold')
                plt.ylabel(_(category), fontsize=13, fontweight='bold')
                plt.xticks(fontsize=24)
                plt.yticks(fontsize=24)

                st.pyplot(fig)

if selected_options == 'scatterplot':  # line

        # Get the selected dataset
        selected_dataset = st.radio(
            "دیتاست موردنظر را انتخاب کنید",
            options=list(dataset_options2.keys()),
            key="treemap"
        )

        selected_data_3d = dataset_options2[selected_dataset]
        selected_data = dataset_options2[selected_dataset]
        # Identify numeric columns for normalization
        numeric_cols = selected_data.select_dtypes(include=['float64', 'int64']).columns.tolist()
        for col in numeric_cols:
            selected_data[col] = selected_data[col]

        # User input for selecting quantitative and qualitative data

        category_3d = st.selectbox('📌 متغیر کیفی', selected_data.columns, index=0)

        value1_3d = st.selectbox('📌 متغیر کمی اول', numeric_cols, index=0)

        value2_3d = st.selectbox('📌 متغیر کمی دوم', numeric_cols, index=1)

        value3_3d = st.selectbox('📌 متغیر کمی سوم', numeric_cols, index=2)

        scatterplot_button = st.button('ایجاد نمودار', key='scatter')
        unique_subcategories = selected_data[category_3d].unique()

        selected_subcategories = st.multiselect('Select subcategories', unique_subcategories)
        is_3d_plot = st.checkbox('نمایش تنمودار سه بعدی')
        if value1_3d or value2_3d or value3_3d:
            if scatterplot_button:
                if selected_subcategories:
                    # Filter the DataFrame based on the selected subcategories

                    filtered_df = selected_data[selected_data[category_3d].isin(selected_subcategories)]

                    # Recalculate sums for the filtered DataFrame

                    sum_by_subcategory = filtered_df.groupby(category_3d).agg(

                        Sum_Value1=(value1_3d, 'sum'),

                        Sum_Value2=(value2_3d, 'sum'),

                        Sum_Value3=(value3_3d, 'sum')

                    ).reset_index()
                    if is_3d_plot:
                        scatter_fig = px.scatter_3d(

                            sum_by_subcategory,

                            x='Sum_Value1',

                            y='Sum_Value2',

                            z='Sum_Value3',

                            color=category_3d,

                            title='Scatter Plot of Sums for Selected Subcategories',

                            labels={'Sum_Value1': value1_3d, 'Sum_Value2': value2_3d, 'Sum_Value3': value3_3d},

                            template='plotly_dark',
                            log_y=True

                        )
                    else:
                        scatter_fig = px.scatter(

                            sum_by_subcategory,

                            x='Sum_Value1',

                            y='Sum_Value2',

                            size='Sum_Value3',

                            color=category_3d,

                            title='3D Scatter Plot of Sums for Selected Subcategories',

                            labels={'Sum_Value1': value1_3d, 'Sum_Value2': value2_3d, 'Sum_Value3': value3_3d},

                            template='plotly_dark',
                            log_y=True
                        )
                else:

                    sum_by_category = selected_data.groupby(category_3d).agg(

                        Sum_Value1=(value1_3d, 'sum'),

                        Sum_Value2=(value2_3d, 'sum'),

                        Sum_Value3=(value3_3d, 'sum')

                    ).reset_index()
                    if is_3d_plot:
                        scatter_fig = px.scatter_3d(

                            sum_by_category,

                            x='Sum_Value1',

                            y='Sum_Value2',

                            z='Sum_Value3',

                            color=category_3d,

                            title='Scatter Plot of Sums by Category',

                            labels={'Sum_Value1': value1_3d, 'Sum_Value2': value2_3d, 'Sum_Value3': value3_3d},

                            template='plotly_dark',
                            log_y=True

                        )
                    else:
                        scatter_fig = px.scatter(

                            sum_by_category,

                            x='Sum_Value1',

                            y='Sum_Value2',

                            size='Sum_Value3',

                            color=category_3d,

                            title='Scatter Plot of Sums by Category',

                            labels={'Sum_Value1': value1_3d, 'Sum_Value2': value2_3d, 'Sum_Value3': value3_3d},

                            template='plotly_dark',
                            log_y=True

                        )

                # Update layout for better aesthetics if the figure is created

                if scatter_fig:
                    scatter_fig.update_layout(

                        title={

                            'text': "Scatter Plot of Sums by Category",

                            'y': 0.95,

                            'x': 0.5,

                            'xanchor': 'center',

                            'yanchor': 'top',

                            'font': dict(size=24, color='white', family='Arial, sans-serif'),

                        },

                        xaxis_title=value1_3d,

                        yaxis_title=value2_3d,

                        font=dict(

                            family="Arial, sans-serif",

                            size=16,

                            color="white"

                        ),

                        plot_bgcolor='rgba(0,0,0,0)',

                        paper_bgcolor='rgba(0,0,0,0)',

                        xaxis=dict(

                            showline=True,

                            linewidth=2,

                            linecolor='gray',

                            gridcolor='rgba(128, 128, 128, 0.2)',

                            tickfont=dict(size=14, color='white'),

                        ),

                        yaxis=dict(

                            showline=True,

                            linewidth=2,

                            linecolor='gray',

                            gridcolor='rgba(128, 128, 128, 0.2)',

                            tickfont=dict(size=14, color='white'),

                        ),

                        legend=dict(

                            title_text='Category',

                            font=dict(size=16, color='white'),

                            bgcolor='rgba(0,0,0,0.5)',

                            bordercolor='gray',

                            borderwidth=1,

                        ),

                        margin=dict(l=50, r=50, t=80, b=50),  # Adjust margins

                    )

                    # Display the scatter plot in Streamlit

                    st.plotly_chart(scatter_fig, use_container_width=True)
                    with st.spinner('Loading data...'):
                        time.sleep(2)
                    st.success('Data loaded successfully!')
with st.spinner('Loading data...'):
        time.sleep(2)
st.success('Data loaded successfully!')