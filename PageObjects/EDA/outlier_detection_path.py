treating_outliers_path = "//div[contains(text(), 'Treating Outliers')]"
outlier_detection = "//button[@title='Outlier Detection']"
contineous_variable_dropdown_path = "//input[contains(@placeholder,'Select continuous variables')]"
# dropdown_var_open = "(//*[contains(@title,'Open')])[2]"
dropdown_var_close = "//button[@title='Close']"

select_detection_method_dropdown = "//*[contains(text(),'Select detection method')]"
detection_method_list = "//*[contains(@class,'MuiList-root') and (@role='listbox')]//li"

threshold_value_path = "//*[contains(@placeholder,'Enter in range of 0 to 5')]"
treatment_method_dropdown = "//*[contains(text(),'Select treatment method')]"
treatment_method_list = "//*[contains(@class,'MuiList-root') and (@role='listbox')]//li"

perform_operation_by_dropdown = "//*[contains(text(),'Overwriting the existing dataset')]"
perform_operation_by_list = "//*[contains(@class,'MuiList-root') and (@role='listbox')]//li"
specific_value_input = "//*[contains(@name,'spec_val')]"

dataset_input_xpath = "//*[contains(@placeholder,'Enter the name of new dataset')]"

moving_average_assertion_min_period = "//*[contains(text(),'Min periods')]"
moving_average_assertion_window_size = "//*[contains(text(),'Window size')]"

percentile_capping_min_percentile = "//*[contains(text(),'Min percentile')]"
percentile_capping_max_percentile = "//*[contains(text(),'Max percentile')]"