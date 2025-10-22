eda_path = "//div[contains(@aria-label,'EDA')]"

preliminary_steps_path = "(//div[contains(text(),'Preliminary Steps')])[1]"

summary_statistics_button_path = "//span[(text()='Summary Statistics')]"

variable_type_dropdown_path = "//div[contains(@aria-labelledby,'nimbus-select-dropdown-label')]"

variable_type_dropdown_list_path = "//ul[contains(@aria-labelledby,'nimbus-select-dropdown-label')]//li"

continuous_variable_path = "//input[contains(@placeholder,'Select continuous variable')]"

operation_started_path = "//div[contains(text(),'The operation is scheduled for execution')]"

recent_operations_path = "(//div[contains(@id,'additional-actions3-header')])[1]"

progressbar_path = "(//span[@aria-valuenow='100'])[1]"

jobqueue_refresh_button_path = "(//*[contains(@data-testid,'RefreshIcon')])[2]"

jobqueue_close_window_path = "//div[contains(@class,'MuiDrawer-paper')]//*[@data-testid='CloseIcon']"

present_variable_path = "//div[contains(text(),'Continuous Variable')]"

categorical_variable_path = "//input[contains(@placeholder,'Select categorical variable')]"

overall_summary_path = "//span[contains(text(),'Overall Summary Statistics')]"