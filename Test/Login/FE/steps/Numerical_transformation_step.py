import time
from behave import *
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Utilities.utils import *
from Utilities.assertions import *
from configuration.typical_config import *
from PageObjects.import_dataset_paths import *
from configuration.credentials import *
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver import Keys
import random, string
from Test.Login.Steps.login_steps import *
from Test.Login.Data_management.steps.data_preparation_steps import *
from Test.Login.Steps.create_project_steps import *
from Test.Login.Steps.import_dataset_steps import *
from Test.Login.Steps.data_ingestion_steps import *
from Test.Login.Steps.change_DataType_steps import *
from PageObjects.FE.Numerical_transformation_path import *
from Test.Login.FE.steps.Numerical_transformation_step import *
from Test.Login.Steps.global_steps import *
from behave import step

@step('click FE module')
def fe(context):
    logger.info(f"selecting feature engineering module")
    verify_element_visibility(context, feature_engineering_path)
    click_on_element(context, XPATH, feature_engineering_path)
    logger.info(f"clicked on the Data Ingestion")


@step("select Numeric Transformation operation")
def select_Numeric_Transformation_operatione(context):
    logger.info("selecting Numeric Transformation operation")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, numerical_tranformation_operation)))
    verify_element_visibility(context, numerical_tranformation_operation)
    click_on_element(context, XPATH, numerical_tranformation_operation)
    logger.info("selected Numeric Transformation operation")

@step("select Categorical Transformation operation")
def select_Categorical_Transformation_operatione(context):
    logger.info("selecting Categorical Transformation operation")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, categorical_tranformation_operation)))
    verify_element_visibility(context, categorical_tranformation_operation)
    click_on_element(context, XPATH, categorical_tranformation_operation)
    logger.info("selected Categorical Transformation operation")

@step("select Variable Transformation operation")
def select_Variable_transformation_operatione(context):
    logger.info("selecting Variable Transformation operation")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, Variable_Transformation_operation)))
    verify_element_visibility(context, Variable_Transformation_operation )
    time.sleep(4)
    click_on_element(context, XPATH, Variable_Transformation_operation )
    logger.info("selected Variable Transformation operation")


@step(u'select "{operation}" for feature engineering')
def operation_feature_eng(context, operation):
    logger.info(f'selecting {operation} for feature engineering')
    time.sleep(3)

    operation_mapping = {
        "numerical": numerical_tranformation_operation,
        "categorical": categorical_tranformation_operation,
    }
    if operation in operation_mapping:
        operation_path = operation_mapping[operation]
        verify_element_visibility(context, operation_path)
        click_on_element(context, XPATH, operation_path)
    else:
        raise ValueError("Invalid operation provided for feature engineering.")
    logger.info(f'selected {operation} for feature engineering')



@step('select function')
def select_func(context):
    logger.info("Selecting functions")
    time.sleep(6)
    # Wait for dropdown to be visible
    verify_element_visibility(context, tranformation_func)
    variable_element = WebDriverWait(context.driver, 30).until(
        EC.visibility_of_element_located((By.XPATH, tranformation_func))
    )
    # Open dropdown
    time.sleep(2)
    variable_element.click()
    time.sleep(1)
    
    # Skip "Select all" (first option), then select the 2nd option
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("Selected Functions")
    
    
    
@step("Select Time Variable with options")
def time_variable(context):
    logger.info("Selecting time variable")
    time.sleep(5)

    dropdown = WebDriverWait(context.driver, 30).until(
        EC.element_to_be_clickable((By.XPATH, time_variable_path))
    )
    dropdown.click()
    print("dropdownclicked")
    logger.info("Time variable dropdown clicked")
    time.sleep(5)
    # Example: skip "Select all" and move down to the desired option
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()

    logger.info("Time variable option selected")
    
#     time.sleep(3)
#     WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, tranformation_func)))
    # verify_element_visibility(context,tranformation_func)  
#     click_on_element_with_retry(context, XPATH, tranformation_func)
#     displayed_validation(context, XPATH, tranformation_func)
#     verify_element_visibility(context, select_function_path_list)
    
#     function_elements = {
#         'Standardization': 'Standardization',
#         'Logarithmic': 'Logarithmic',
#         'Min Max Scaling': 'Min Max Scaling',
#         'Power Transformations': 'Power Transformations',
#         'Binning':'Binning',

#         'One Hot Encoding': 'One Hot Encoding',
#         'BaseN Encoding  ': 'BaseN Encoding',
#         'Label Encoding': 'Label Encoding',
#         'Ordinal Encoding': 'Ordinal Encoding'
#     }

#     if transformation in function_elements:
#         logger.info("4")
#         function_element = function_elements[transformation]
#         logger.info(f"Attempting to select method: {function_elements}")
#         function_elements = context.driver.find_elements(By.XPATH, select_function_path_list)
#         logger.info("5")
#         select_drop_down_element(context, function_element, function_elements)
#         logger.info(f"Selected transformation: {transformation}")
#     else:
#         logger.info("Invalid method")

# @step(u'select "{variable_type}" operation for feature engineering')
# def variable_type_fe(context, variable_type):
#     logger.info(f"Selecting variable_type: {variable_type} for feature engineering")
#     time.sleep(3)
#     variable_paths = {
#         'continuous': continous_variable_dropdown_path,
#         'categorical': categorical_variable_dropdown_path,
#     }
#     if variable_type in variable_paths:
#         path = variable_paths[variable_type]
#         verify_element_visibility(context, path)
#         element2 = WebDriverWait(context.driver, 60).until(
#             EC.element_to_be_clickable((By.XPATH, path)))
#         if variable_type == 'continuous_variables':
#             ActionChains(context.driver).click(element2).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER,
#                                                                    Keys.ARROW_DOWN, Keys.ENTER).perform()

#         else:
#             ActionChains(context.driver).click(element2).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN,
#                                                                    Keys.ENTER).perform()
#     else:
#         pass



@step("select continuous variables options")
def continuous_option(context):
    logger.info("Selecting continuous variables options")
    time.sleep(6)
    # Wait for dropdown to be visible
    verify_element_visibility(context, contineous_variables_path)
    variable_element = WebDriverWait(context.driver, 30).until(
        EC.visibility_of_element_located((By.XPATH, contineous_variables_path))
    )
    
    # Open dropdown
    time.sleep(2)
    variable_element.click()
    time.sleep(1)
    
    # Skip "Select all" (first option), then select the 2nd option
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("Selected first continuous variable (skipped 'Select all')")
    
    time.sleep(2)
    
    # # Reopen dropdown if it closes
    variable_element.click()
    time.sleep(1)
    
    # Skip "Select all" again, then move down to the 3rd option
    # ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
    # logger.info("Selected second continuous variable (skipped 'Select all')")
    
    # time.sleep(2)
    logger.info("Finished selecting two continuous variable options")
    
    
@step(u'select the "{target_variable}" for feature engineering')
def target_variable_fe(context, target_variable):
    logger.info(f"Selecting target_variable: {target_variable} for feature engineering")
    if target_variable == 'target_var':
        verify_element_visibility(context, target_var)
        element2 = WebDriverWait(context.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, target_var)))
        ActionChains(context.driver).click(element2).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
    else:
        pass

@step(u'select the "" for feature engineering')
def empty_target_variable(context):
    pass

@step('select perform operation by')
def perform_operation_by(context):
    logger.info(f"Selecting perform operation by:")
    time.sleep(2)
    click_on_element(context, XPATH, perform_operation_by_dropdown)
    WebDriverWait(context.driver, 10).until(EC.element_to_be_clickable((By.XPATH, perform_operation_by_dropdown)))
    perform_operation_element = context.driver.find_elements(By.XPATH, perform_operation_by_list)
    select_drop_down_element(context, "Creating a new dataset", perform_operation_element)
    logger.info(f"Selected Creating a new dataset:")


@step('provide new dataset')
def provide_new_dataset(context):
    logger.info("Providing new dataset:")
    time.sleep(2)
    random_dataset_name = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    dataset_name = "Dataset_" + random_dataset_name

    dataset_input_element = context.driver.find_element(By.XPATH, dataset_input_xpath)
    dataset_input_element.send_keys(dataset_name)
    logger.info(f"Provided dataset name: {dataset_name}")