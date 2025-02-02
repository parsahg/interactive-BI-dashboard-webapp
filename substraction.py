with tab1:
substraction = st.checkbox("show substraction")
        if substraction:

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
