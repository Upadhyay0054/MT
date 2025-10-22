model_type_xpath = "//div[contains(@class,'MuiBox-root')]//span[contains(text(),'Model Type')]"
model_type_classification_xpath = "(//div[contains(@class,'MuiBox-root')]//span[contains(text(),'Classification')])[1]"

sample_data_containing_only_0_xpath ="//tbody[contains(@class, 'MuiTableBody-root')]/tr/td[contains(@class,'MuiTableCell-root')][3]"

next_page_datatype_button = "//*[@data-testid='NavigateNextIcon']"

select_target_variable_rad_button = "//tbody[contains(@class, 'MuiTableBody-root')]//input[@id='dm_di_change_data_type_tb_target_vr_radio_btn']"

click_submit = "//button[contains(text(),'Submit')]"
change_datatype_and_select_target_variable_path ="//span[text()='Change datatype and select target variable']"
changes_saved_successfully_msg = "//div[contains(text(),'Changes saved successfully.')]"