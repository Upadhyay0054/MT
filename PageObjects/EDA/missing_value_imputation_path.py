missing_value_option_path = "(//*[contains(text(),'Missing Value')])[1]"

missing_value_imputation_operation_path = "//span[@aria-label='Missing Value Imputation']"

missing_value_not_present_path = "//*[contains(text(),'Missing value is not present in the variable(s) of the selected dataset.')]"

grid_path = "//*[contains(text(),'Grid')]"

# vol_row_clear = "//div[@id='simple-tabpanel-1']//td[9]"
vol_row_clear = "(//div[@id='simple-tabpanel-1']//td[9])[1]"

# race_row_clear = "//div[@id='simple-tabpanel-1']//td[5]"
race_row_clear = "(//div[@id='simple-tabpanel-1']//td[5])[1]"

missing_value_present_path = "//*[contains(text(),'Missing value is present in the variable(s) of the selected dataset.')]"

back_to_dataset_path = "//button[@id='eda_mv_ant_tabs_taskbar_tab']"

manual_refresh_dataset = "(//*[contains(@data-testid,'RefreshIcon')])[1]"

select_method_path = "//div[@id='mui-component-select-mviMethod']"
select_method_path_list = "//*[contains(@class,'MuiList-root') and (@role='listbox')]//li"
# dropdown_mean select that
perform_operation_by_dropdown = "//*[contains(text(),'Overwriting the existing dataset')]"

perform_operation_by_list = "//*[contains(@class,'MuiList-root') and (@role='listbox')]//li"

dataset_input_xpath = "//*[contains(@placeholder,'Enter the name of new dataset')]"

contineous_variable_path = "//input[contains(@placeholder,'continuous')]"

contineous_variables_path = "//input[contains(@placeholder, 'Select continuous variable')]"

categorical_variable_path = "//input[(@placeholder='Select categorical variable')]"