import time
from behave import *
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from Utilities.utils import *
from random import randint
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
from PageObjects.EDA.prelimSteps_summary_stat_path import *
from Test.Login.EDA.steps.prelimSteps_summary_stat_steps import *
from PageObjects.EDA.outlier_detection_path import *
from Test.Login.Steps.global_steps import *
from Test.Login.EDA.steps.outlier_detection_step import *
from PageObjects.EDA.missing_value_imputation_path import *
from selenium.common.exceptions import StaleElementReferenceException


@step('select Missing value imputation')
def select_missing_value_imputation(context):
    logger.info("Selecting Missing value imputation")
    verify_element_visibility(context, missing_value_option_path)
    click_on_element(context, XPATH, missing_value_option_path)
    logger.info("Selecting Missing value imputation")
time.sleep(3)

@step('select Missing Value operation')
def select_missing_value_operation(context):
    logger.info("Selecting Missing value operation")
    verify_element_visibility(context, missing_value_imputation_operation_path)
    click_on_element(context, XPATH, missing_value_imputation_operation_path)
    logger.info("Selecting Missing value operation")


@step('verify missing value not present is displayed')
def verify_missing_value_not_present(context):
    logger.info("verifying missing value not present is displayed")
    verify_element_visibility(context, missing_value_not_present_path)
    logger.info("verified missing value not present is displayed")


@step('verify operation is added for execution is displayed')
def verifyo_peration_is_added_for_execution_is_displayed(context):
    logger.info("verifying operation is added for execution is displayed")
    verify_element_visibility(context, operation_scheduled_for_execution_msg)
    logger.info("verified operation is added for execution is displayed")


@step('refresh dataset')
def refresh_dataset(context):
    logger.info("refreshing dataset")
    verify_element_visibility(context, manual_refresh_dataset)
    click_on_element(context, XPATH, back_to_dataset_path)
    logger.info("refreshed dataset")


@step('verify missing value is present')
def refresh_dataset(context):
    logger.info("verifying missing value is present")
    verify_element_visibility(context, missing_value_present_path)
    logger.info("verified missing value is present")


@step('select "{method}" method')
def select_method(context, method):
    logger.info(f"Selecting method: {method}")
    WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, select_method_path)))
    verify_element_visibility(context, select_method_path)
    click_on_element_with_retry(context, XPATH, select_method_path)
    displayed_validation(context, XPATH, select_method_path)
    verify_element_visibility(context, select_method_path_list)
    
    method_elements = {
        'Mean': 'Mean',
        'Median': 'Median',
        'Mode': 'Mode'
    }

    if method in method_elements:
        method_element = method_elements[method]
        logger.info(f"Attempting to select method: {method_element}")
        method_elements = context.driver.find_elements(By.XPATH, select_method_path_list)
        select_drop_down_element(context, method_element, method_elements)
        logger.info(f"Selected method: {method}")
    else:
        logger.info("Invalid method")


@step('select "{variable_type}" operation')
def variables_operation(context, variable_type):
    logger.info(f"Selecting variable type: {variable_type}")
    if variable_type == 'continuous':
        verify_element_visibility(context, contineous_variable_path)
        element2 = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, contineous_variable_path)))
        ActionChains(context.driver).click(element2).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER, Keys.ARROW_DOWN, Keys.ENTER).perform()
    else:
        verify_element_visibility(context, categorical_variable_path)
        element3 = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, categorical_variable_path)))
        ActionChains(context.driver).click(element3).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER, Keys.ARROW_DOWN, Keys.ENTER).perform()
    