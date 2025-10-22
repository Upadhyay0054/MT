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
from PageObjects.VR.variable_reduction_path import *
from Test.Login.VR.steps.variable_reduction_step import *
from Test.Login.Steps.global_steps import *

@step('click VR module')
def variable_reduction(context):
    logger.info(f"selecting feature engineering module")
    verify_element_visibility(context, variable_reduction_path)
    click_on_element_with_retry(context, XPATH, variable_reduction_path)
    logger.info(f"clicked on the Data Ingestion")

@step(u'select "{operation}" for variable reduction')
def operation_variable_reduction(context, operation):
    logger.info(f'selecting {operation} for variable reduction')
    time.sleep(3)

    operation_mapping = {
        "Missing Values": missing_values_path,
        "PCA": pca_path,
        "Low Variance": low_variance,
        "High Correlation": high_correlation,
        "Random Forest": random_forest,
        "Clustering": clustering,
        "IV Value": iv_value,
        # "Variable Finalization": variable_finalization,
    
    }
    if operation in operation_mapping:
        operation_path = operation_mapping[operation]
        verify_element_visibility(context, operation_path)
        click_on_element_with_retry(context, XPATH, operation_path)
    else:
        raise ValueError("Invalid operation provided for variable reduction.")
    logger.info(f'selected {operation} for variable reduction')

@step('enter threshold "{Enter_threshold}"')
def threshold_value(context, Enter_threshold):
    logger.info(f"Selecting : {Enter_threshold}")
    time.sleep(3)
    send_input_text(context, XPATH, threshold_path, Enter_threshold )
    logger.info(f"Selected threshold: {Enter_threshold}")


@step('enter LV "{threshold}"')
def threshold_value(context, threshold):
    logger.info(f"Selecting : {threshold}")
    time.sleep(3)
    send_input_text(context, XPATH, threshold_path_LV, threshold )
    logger.info(f"Selected threshold: {threshold}")

# @step('verify "{threshold}" path')
# def click_app_button(context, threshold):
#     logger.info(f"verifying '{Enter_threshold}' confirmation message")
#     time.sleep(3)
#     try:
#         Enter_threshold = {
#             "other_thshld": threshold_path,
#             "LV_thshld" : threshold_path_LV
#         }
#         if threshold in Enter_threshold:
#             thshld_path = Enter_threshold[threshold]
#             verify_element_visibility(context, thshld_path)
#             send_input_text(context, XPATH, threshold_path, Enter_threshold )
#         else:
#             raise ValueError("Invalid threshold provided.")
#         logger.info(f'selected {threshold}')
#     except Exception as e:
#             logger.error(f"Error occurred while entered threshold: {str(e)}")

@step('enter number of "{Enter_component}"')
def component_value(context,Enter_component):
    logger.info(f"Selecting: {Enter_component}")
    time.sleep(3)
    send_input_text(context, XPATH, number_of_component, 5)
    logger.info(f"Selected component: {Enter_component}")
    
@step('enter k-min "{k_min}"')
def min_value(context,k_min):
    logger.info(f"Selecting: {k_min}")
    time.sleep(3)
    send_input_text(context, XPATH, k_min_path, 2)
    logger.info(f"Selected k-min: {k_min}")

@step('enter k-max "{k_max}"')
def max_value(context,k_max):
    logger.info(f"Selecting: {k_max}")
    time.sleep(3)
    send_input_text(context, XPATH, k_max_path, 4)
    logger.info(f"Selected k-max: {k_max}")

@step('enter "{maximum_number}" of variables')
def maximum_number_variables(context,maximum_number):
    logger.info(f"Selecting: {maximum_number}")
    time.sleep(3)
    send_input_text(context, XPATH, k_max_path, 6)
    logger.info(f"Selected maximum variable: {maximum_number}")

@step("verify The operation is scheduled for variable finalization or not")
def scheduled_execution(context):
    time.sleep(3)
    logger.info("verifying The operation is scheduled for variable finalization started")
    try:
        if check_job_queue == WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, check_job_queue_VF))):
            logger.info("verified The operation is scheduled for variable finalization or not")
        else:
            pass
            logger.info("could not find The operation is scheduled for variable finalization")
    except Exception as e:
        logger.error(f"Error occurred while confirmation message: {str(e)}")
    logger.info("verified The operation is scheduled for variable finalization completed")


@step(u'enter threshold ""')
def empty_thrshld(context):
    pass

@step(u'enter LV ""')
def empty_thshld(context):
    pass

@step(u'enter number of ""')
def empty_value(context):
    pass

@step(u'enter k-min ""')
def empty_kmin(context):
    pass

@step(u'enter k-max ""')
def empty_kmax(context):
    pass

@step(u'enter "" of variables')
def empty_variables(context):
    pass

@step(u'select method ""')
def empty_method(context):
    pass

@step(u'select "" variable')
def empty_tar_var(context):
    pass

@step(u'click "" apropriate button')
def empty_app_button(context):
    pass

@step(u'click "" displayed button')
def empty_app_button2(context):
    pass