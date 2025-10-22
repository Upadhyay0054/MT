data_preparation_button = "//span[contains(text(),'Data Preparation')]/ancestor::a"

# dataset_dropdown_button = "(//button[contains(@class, 'MuiIconButton-root') and contains(@class, 'MuiIconButton-colorPrimary')])[3]"

# latest_dataset_button = "((//div[contains(@class,'OperationCards-operationDiv')])[2]//*[contains(@class,'MuiButtonBase-root')])[2]"

operations_dropdown_button = "//div[contains(@class,'MuiGrid-root')]/div/button"

transpose_button = "//button[@title='Transpose']"

perform_operation_dropdown = "//div[@id='mui-component-select-applyOnNewDataset']"

perform_operation_dropdown_list = "//*[contains(@class,'MuiList-root') and (@role='listbox')]//li"

submit_button = "//button[contains(text(),'Submit')]"

# operation_scheduled_for_execution_msg = "//div[contains(text(),'The operation is scheduled for execution. Please check the job queue for further updates.')]"

append_button_path = "//button[@title='Append']"

append_dataset_dropdown = "//input[contains(@name,'datasetB')]"

append_operation_dropdown = "//div[@id='mui-component-select-applyOnNewDataset']"

append_operation_dropdown_list = "//*[contains(@class,'MuiList-root') and (@role='listbox')]//li"

append_submit_button = "//button[contains(text(),'Submit')]"

append_sucessful_msg = "//div[contains(text(),'The operation is scheduled for execution')]"

combine_dataset_button = "//button[@title='Combine Datasets']"

first_dataset_dropdown = "(//input[contains(@class,'MuiOutlinedInput-input')])[1]"

second_dataset_dropdown = "(//input[contains(@class,'MuiOutlinedInput-input')])[2]"

first_key_variable_type = "//input[contains(@name,'foreign_one')]"

second_key_variable_type = "//input[contains(@name,'foreign_two')]"

join_type_dropdown = "//div[@id='mui-component-select-joinType']"

join_type_list = "//ul[contains(@class,'MuiList-root')]//li"

resulting_dataset_path = "//input[contains(@placeholder,'Enter dataset name')]"

combine_dataset_submit_button = "//button[contains(@class,'MuiButtonBase-root') and contains(text(),'Submit')]"

check_job_queue = "//div[contains(text(),'The operation is scheduled for execution. Please check the job queue')]"

perform_operation_by_dropdown="//*[contains(text(),'Overwriting the existing dataset')]"

perform_operation_by_list="//*[contains(@class,'MuiList-root') and (@role='listbox')]//li"

dataset_input_xpath="//*[contains(@placeholder,'Enter the name of new dataset')]"

# dataset_has_access_rows = "//*[contains(text(),'Dataset has more than 1600 rows, so cannot perform transpose operation.')]"