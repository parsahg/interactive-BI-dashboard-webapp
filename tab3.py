import pandas as pd
import streamlit as st
import plotly.express as px
import time
# Define themes
def light_theme():
    st.markdown(
        """
        <style>
            body {
                background-color: #f5f5f5;
                color: #333333;
                font-family: Arial, sans-serif;
            }
            .main {
                background-color: #ffffff;
                border-radius: 5px;
                padding: 20px;
            }
            .sidebar .sidebar-content {
                background-color: #f9f9f9;
                border-right: 1px solid #eeeeee;
            }
            .stButton>button {
                background-color: #4CAF50;
                color: white;
                border-radius: 10px;
                padding: 10px 20px;
            }
            .stDataFrame {
                border: 1px solid #4CAF50;
            }
        </style>
        """, unsafe_allow_html=True
    )

def dark_theme():
    st.markdown(
        """
        <style>
            body {
                background-color: #121212;
                color: #e0e0e0;
                font-family: Arial, sans-serif;
            }
            .main {
                background-color: #1e1e1e;
                border-radius: 5px;
                padding: 20px;
            }
            .sidebar .sidebar-content {
                background-color: #242424;
                border-right: 1px solid #333333;
            }
            .stButton>button {
                background-color: #BB86FC;
                color: black;
                border-radius: 10px;
                padding: 10px 20px;
            }
            .stDataFrame {
                border: 1px solid #BB86FC;
            }
        </style>
        """, unsafe_allow_html=True
    )

# Set the page configuration

st.set_page_config(
    page_title="Interactive Data Visualization",
    page_icon="📊",
    layout="wide"
)

# Choose theme
theme = st.sidebar.selectbox('Choose Theme:', ['Light', 'Dark'])

if theme == 'Light':
    light_theme()
else:
    dark_theme()

st.title('Interactive Data Visualization with Themes')

# Load data

sader1402 = pd.read_excel('/home/parsahg/R workspace/minoo/saderat.xlsx', sheet_name='آمار صادرات 1402', na_filter=True, skiprows=1)
sader1403 = pd.read_excel('/home/parsahg/R workspace/minoo/saderat.xlsx', sheet_name='آمار صادرات 1403', na_filter=True)
columns1402 = sader1402.columns.tolist()
columns1403 = sader1403.columns.tolist()

# Match and subtract dataframes

def match_dataframes(sader1402, sader1403):
    matched_data = pd.DataFrame()
    sader1402 = pd.DataFrame(sader1402)
    sader1402 = sader1402.reset_index(drop=True)
    sader1403 = pd.DataFrame(sader1403)
    sader1403 = sader1403.reset_index(drop=True)
    # Get common columns
    common_columns = list(set(sader1403.columns).intersection(set(sader1402.columns)))
    # Trim rows
    min_rows = min(len(sader1403), len(sader1402))
    sader1402_common = sader1402[common_columns].iloc[:min_rows]
    sader1403_common = sader1403[common_columns].iloc[:min_rows]
    # Subtract the two datasets
    numeric_data_1402 = sader1402_common.select_dtypes(include="number")
    numeric_data_1403 = sader1403_common.select_dtypes(include="number")
    subtracted_data = numeric_data_1403 - numeric_data_1402
    subtracted_data = subtracted_data.dropna(how="all")
    # Store it in empty dataset
    for column in subtracted_data.columns:
        matched_data[column] = subtracted_data[column]
    # Return the non-numeric values
    non_numeric_sader1403 = sader1403.select_dtypes(exclude="number").reindex(range(min_rows)).reset_index(drop=True)
    for column in non_numeric_sader1403.columns:
        matched_data[column] = non_numeric_sader1403[column]
    return matched_data

matched_data = match_dataframes(sader1402, sader1403)

# Dataset options
dataset_options = {
    "Export Data 1402": sader1402,
    "Export Data 1403": sader1403,
    "Matched Data (Subtraction)": matched_data
}

# Create tabs
tab1, tab2, tab3 = st.tabs(["Overall", "Shakhes", "Barchart"])

with tab3:
    with st.expander('Time Series'):
        # Use st.radio to select the dataset
        selected_dataset = st.radio(
            "Choose Dataset",
            options=list(dataset_options.keys()),
            key="dataset_radio"
        )
        selected_data = dataset_options[selected_dataset]

        # Display selected dataset
        st.write(f"Selected Dataset: **{selected_dataset}**")
        st.dataframe(selected_data)

        # Get valid columns for the selected dataset
        valid_columns = selected_data.columns.tolist()

        # Ensure 'ماه ارسال' (months) is available in the dataset
        if 'ماه ارسال' not in valid_columns:
            st.error("The column 'ماه ارسال' (months) is missing in the selected dataset.")
        else:
            # Let the user choose the category and value columns
            category = st.selectbox("Select the category", valid_columns, key="category_linechart")
            value = st.selectbox("Select the value", valid_columns, key="value_linechart")

            # Generate the plot
            # Example Persian month names in the correct order
            persian_months = [
                "فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور",
                "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"
            ]

            # Create a dictionary to map Persian month names to numbers
            month_mapping = {month: idx + 1 for idx, month in enumerate(persian_months)}

            # Add a new column to your dataframe with the month numbers
            selected_data['Month_Number'] = selected_data['ماه ارسال'].map(month_mapping)

            # Sort the dataframe by the new month numbers
            sorted_data = selected_data.sort_values(by='Month_Number')

            # Drop the Month_Number column after sorting
            sorted_data = sorted_data.drop('Month_Number', axis=1)

            # Convert 'ماه ارسال' to a categorical variable with the correct order
            sorted_data['ماه ارسال'] = pd.Categorical(sorted_data['ماه ارسال'], categories=persian_months, ordered=True)

            # Aggregate data by month and category
            aggregated_data = sorted_data.groupby(['ماه ارسال', category])[value].sum().reset_index()

            # Sort the aggregated data by the categorical 'ماه ارسال' column
            aggregated_data = aggregated_data.sort_values('ماه ارسال')

            # Get unique subcategories for the dropdown
            subcategories = aggregated_data[category].unique()

            # Add a dropdown for subcategory selection
            selected_subcategory = st.selectbox(
                "Select a Subcategory to Display",
                options=["All"] + list(subcategories),  # Include "All" option
                index=0,  # Default to "All"
            )

            # Filter data based on the selected subcategory
            if selected_subcategory == "All":
                filtered_data = aggregated_data  # Show all subcategories
            else:
                filtered_data = aggregated_data[
                    aggregated_data[category] == selected_subcategory]  # Show only the selected subcategory

            # Generate the plot with the filtered data
            fig = px.line(
                filtered_data,
                x='ماه ارسال',
                y=value,
                title='Time Series',
                color=category if selected_subcategory == "All" else None,
                # Disable color mapping if a single subcategory is selected
                markers=True,
                labels={'ماه ارسال': 'Month', value: 'Value'},
                template='plotly_dark',
                line_shape='linear',  # Smooth lines
                color_discrete_sequence=px.colors.qualitative.Plotly,  # Use a better color palette
            )

            # Add data labels to the chart
            fig.update_traces(
                textfont=dict(size=12, color='white'),  # Customize the text font
                marker=dict(size=8, line=dict(width=2, color='DarkSlateGrey')),  # Enhance markers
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
                    'font': dict(size=24, color='white', family='Arial, sans-serif'),
                },
                xaxis_title="Month",
                yaxis_title="Value",
                font=dict(
                    family="Arial, sans-serif",
                    size=16,
                    color="white"
                ),
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                legend=dict(
                    title_text='Category',
                    font=dict(size=16, color='white'),
                    bgcolor='rgba(0,0,0,0.5)',
                    bordercolor='gray',
                    borderwidth=1,
                ),
                hoverlabel=dict(
                    bgcolor='black',
                    font_size=16,
                    font_family='Arial, sans-serif',
                ),
                margin=dict(l=50, r=50, t=80, b=50),  # Adjust margins
            )

            # Display the chart in Streamlit
            st.plotly_chart(fig, use_container_width=True)# Loading Spinner
    with st.expander('Grouped Bar Plot'):
        # Create a radio button for the user to select the dataset
        dataset_choice = st.radio(
            "Select Dataset",
            ('sader1402', 'sader1403')
        )

        # Select the appropriate dataset based on user input
        if dataset_choice == 'sader1402':
            selected_data = sader1402
        else:
            selected_data = sader1403

        category_col_barplot = st.selectbox('Select the category column', selected_data.columns,
                                            key='category_barplot')
        subcategory_col_barplot = st.selectbox('Select the subcategory column', selected_data.columns,
                                               key='subcategory_barplot')
        value_barplot = st.selectbox('Select the value column', selected_data.columns, key='value_barplot')

        # Get unique categories and subcategories for the selectboxes
        categories_barplot = selected_data[category_col_barplot].unique()
        subcategories_barplot = selected_data[subcategory_col_barplot].unique()

        # Filter the data based on the selected category and subcategory
        filtered_data = selected_data[
            (selected_data[category_col_barplot].isin(categories_barplot)) &
            (selected_data[subcategory_col_barplot].isin(subcategories_barplot))
            ]

        # Aggregate data for the grouped bar plot
        aggregated_data = filtered_data.groupby([category_col_barplot, subcategory_col_barplot])[
            value_barplot].sum().reset_index()

        # Generate the grouped bar plot
        fig = px.bar(
            aggregated_data,
            x=category_col_barplot,
            y=value_barplot,
            color=subcategory_col_barplot,
            title='Grouped Bar Plot',
            labels={category_col_barplot: 'Category', value_barplot: 'Value',
                    subcategory_col_barplot: 'Subcategory'},
            template='plotly_dark'
        )
        fig.update_layout(barmode='group')        # Update layout for better aesthetics
        fig.update_layout(
            title={
                'text': "Grouped Bar Plot",
                'y': 0.95,
                'x': 0.5,
                'xanchor': 'center',
                'yanchor': 'top',
                'font': dict(size=24, color='white', family='Arial, sans-serif'),
            },
            xaxis_title="Category",
            yaxis_title="Value",
            font=dict(
                family="Arial, sans-serif",
                size=16,
                color="white"
            ),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            legend=dict(
                title_text='Subcategory',
                font=dict(size=16, color='white'),
                bgcolor='rgba(0,0,0,0.5)',
                bordercolor='gray',
                borderwidth=1,
            ),
            hoverlabel=dict(
                bgcolor='black',
                font_size=16,
                font_family='Arial, sans-serif',
            ),
            margin=dict(l=50, r=50, t=80, b=50),  # Adjust margins
        )

        # Display the plot in Streamlit
        st.plotly_chart(fig, use_container_width=True)
    with st.expander ('3d chart'):
        dataset_choice = st.radio("Select Dataset", list(dataset_options.keys()))

        # Get the selected dataset

        selected_data_3d = dataset_options[dataset_choice]

        # Identify numeric columns for normalization

        numeric_cols = selected_data.select_dtypes(include=['float64', 'int64']).columns.tolist()
        for col in numeric_cols:
            selected_data[col] = selected_data[col]

        # User input for selecting quantitative and qualitative data

        category_3d = st.selectbox('Select the category column', selected_data.columns, index=0)

        value1_3d = st.selectbox('Select the first quantitative column', numeric_cols, index=0)

        value2_3d = st.selectbox('Select the second quantitative column', numeric_cols, index=1)

        value3_3d = st.selectbox('Select the third quantitative column', numeric_cols, index=2)

        unique_subcategories = selected_data[category_3d].unique()

        selected_subcategories = st.multiselect('Select subcategories', unique_subcategories)
        is_3d_plot = st.checkbox('Show 3D Scatter Plot')
        if value1_3d or value2_3d or value3_3d:

            if selected_subcategories:
                # Filter the DataFrame based on the selected subcategories

                filtered_df = selected_data[selected_data[category_3d].isin(selected_subcategories)]

                # Recalculate sums for the filtered DataFrame

                sum_by_subcategory = filtered_df.groupby(category_3d).agg(

                    Sum_Value1=(value1_3d, 'sum'),

                    Sum_Value2=(value2_3d, 'sum'),

                    Sum_Value3=(value3_3d, 'sum')

                ).reset_index()
                if is_3d_plot :
                    scatter_fig =px.scatter(

                        sum_by_subcategory,

                        x='Sum_Value1',

                        y='Sum_Value2',

                        size='Sum_Value3',

                        color=category_3d,

                        title='Scatter Plot of Sums for Selected Subcategories',

                        labels={'Sum_Value1': value1_3d, 'Sum_Value2': value2_3d, 'Sum_Value3': value3_3d},

                        template='plotly_dark'

                )
                else:
                    scatter_fig = px.scatter_3d(

                        sum_by_subcategory,

                        x='Sum_Value1',

                        y='Sum_Value2',

                        z ='Sum_Value3',

                        color=category_3d,

                        title='3D Scatter Plot of Sums for Selected Subcategories',

                        labels={'Sum_Value1': value1_3d, 'Sum_Value2': value2_3d, 'Sum_Value3': value3_3d},

                        template='plotly_dark'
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

                        z ='Sum_Value3',

                        color=category_3d,

                        title='Scatter Plot of Sums by Category',

                        labels={'Sum_Value1': value1_3d, 'Sum_Value2': value2_3d, 'Sum_Value3': value3_3d},

                        template='plotly_dark'

                    )
                else:
                    scatter_fig = px.scatter(

                        sum_by_category,

                        x='Sum_Value1',

                        y='Sum_Value2',

                        size ='Sum_Value3',

                        color=category_3d,

                        title='Scatter Plot of Sums by Category',

                        labels={'Sum_Value1': value1_3d, 'Sum_Value2': value2_3d, 'Sum_Value3': value3_3d},

                        template='plotly_dark'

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