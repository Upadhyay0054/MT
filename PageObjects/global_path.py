operation_scheduled_for_execution_msg = "//div[contains(text(),'The operation is scheduled for execution. Please check the job queue for further updates.')]"

submit_button_path = "//button[@title='Submit']"

save_button_path = "//button[contains(text(),'Save')]"

reset_button_path = "//button[contains(text(),'Reset')]"

data_preparation_button = "//span[contains(text(),'Data Preparation')]/ancestor::a"

dataset_dropdown_button = "//button[@class='MuiButtonBase-root MuiIconButton-root MuiIconButton-colorPrimary MuiIconButton-sizeSmall css-116urlo']"

latest_dataset_button = "((//div[contains(@class,'OperationCards-operationDiv')])[2]//*[contains(@class,'MuiButtonBase-root')])[2]"

operations_dropdown_button = "//div[contains(@class,'MuiGrid-root')]/div/button"

progressbar_path = "(//span[@aria-valuenow='100'])[1]"

jobqueue_refresh_button_path = "//button[@aria-label='refresh']"

recent_operations_path = "(//button[@class='MuiButtonBase-root MuiAccordionSummary-root MuiAccordionSummary-gutters css-15z8s6r'])[1]"

job_queue_button_path = "//button[@title='Open job queue']"

operation_started_path = "(//div[@id='notistack-snackbar'])[1]"

jobqueue_close_window_path = "//div[contains(@class,'MuiDrawer-paper')]//*[@data-testid='CloseIcon']"

model_type_classification_xpath = "(//div[contains(@class,'MuiBox-root')]//span[contains(text(),'Classification')])[1]"

operation_tab = "//button[contains(text(),'Operations')]"

var_contains_miss_val_path = "//*[contains(text(),'Variable(s) contains missing values, please perform missing value treatment before proceeding further.')]"

# second_categorical_var_path = "//*[(@placeholder='Select second categorical variable')]"

Univariate_path = "//*[contains(text(),'Univariate')]"

Bivariate_path = "//*[contains(text(),'Bivariate')]"

Multivariate_path = "//*[contains(text(),'Multivariate')]"

method_option_path = "//div[@class='MuiSelect-select MuiSelect-outlined MuiInputBase-input MuiOutlinedInput-input css-1j3met6']"

method_list_path = "//*[contains(@class,'MuiList-root') and (@role='listbox')]//li"

continuous_var_path = "//*[@placeholder='Select continuous variable']"

categorical_var_path = "//*[@placeholder='Select categorical variable']"

# first_continuous_var_path = "//*[@placeholder='Select first continuous variable']"

# second_continuous_var_path = "//*[@placeholder='Select second continuous variable']"

first_categorical_var_path = "//*[@placeholder='Select first categorical variable']"

second_categorical_var_path = "//*[@placeholder='Select second categorical variable']"

third_continuous_var_path = "//input[@placeholder='Select third continuous variable']"

color_var_path = "//*[@placeholder='Select color variable']"

# continuous_variables_path = "//div[@placeholder='Select continuous variables']"

Non_Parametric_Tests_path = "//button[@title='Non-Parametric Tests']"

Test_For_Normality_path = "//button[@title='Test For Normality']"

Parametric_Tests_path = "//button[@title='Parametric Tests']"

Homogeneity_Of_Variances_path = "//button[@title='Homogeneity Of Variances']"

significance_level_path = "//*[(@placeholder='Enter significance level value (0-1)')]"

Enter_number_of_bins_path = "//*[@name='bins']"
select_model ="//input[@placeholder='Select model']"
select_var = "//input[contains(@placeholder, 'Select variable')]"

Target_path = "//*[@placeholder='Select target variable']"
select_cat_var = "//*[@placeholder='Select categorical variable']"

proceed_button_path ="//button[contains(text(),'Proceed')]"

view_result_path="//*[@title = 'View result']"

target_variable_path= "//*[contains(@placeholder,'Select target variable')]"

select_categorical_variable_path ="//input[@placeholder='Select categorical variable']"
time_variable_path ="//input[@placeholder='Select time variable']"
continuous_variables_path = "//div[contains(@placeholder, 'continuous variable')]"

continuous_variables_list_path ="//ul[@role='listbox']"

#################################################################################################
# MT Paths
model_path = "//input[@id='«r15»']"
model_dropdown_path = "//input[@id='«r15»']"
model_list_xpath = "//ul[@id='_r_6u_-listbox']"
select_model = "//input[@placeholder='Select model']"
testcase_dropdown_xpath = "//input[@placeholder='Select test case']"
testcase_option_xpath = "//ul[@id='_r_2k_-listbox']"
target_dropdown_path = "//input[@placeholder='Select target variable']"
target_variable_dropdown_xpath = "//input[@id='_r_10o_']"
target_variable_option_xpath = ""
shock_types = ["Percentage", "Standard Deviation"]
dataset_dropdown_xpath = "//input[@placeholder='Select monitoring datasets']"

min_score_xpath = "//input[@placeholder='Enter min score']"
max_score_xpath = "//input[@placeholder='Enter max score']"
base_score_xpath = "//input[@placeholder='Enter number between max and min score']"
base_pdo_xpath = "//input[@placeholder='Enter number in the range 1-100']"

refrence_group_xpath = "//input[@placeholder='Select reference group']"
positive_class_xpath = "//input[@placeholder='Select positive class']"
metric_xpath = "//input[@placeholder='Select metric']"
different_model = "//input[@placeholder='Select different models']"
old_pdo_xpath = "//input[@placeholder='Enter in range of 1 to 100']"
new_pdo_xpath = "(//input[@class='MuiInputBase-input MuiOutlinedInput-input css-sassge'])[5]"