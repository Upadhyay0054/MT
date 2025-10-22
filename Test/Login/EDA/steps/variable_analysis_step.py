import logging
from multiprocessing import context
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
from Test.Login.Steps.global_steps import *
import random, string
from Test.Login.Steps.login_steps import *
from Test.Login.Data_management.steps.data_preparation_steps import *
from Test.Login.Steps.create_project_steps import *
from Test.Login.Steps.import_dataset_steps import *
from Test.Login.Steps.data_ingestion_steps import *
from Test.Login.Steps.change_DataType_steps import *
from PageObjects.EDA.variable_analysis_path import *
from PageObjects.EDA.statistical_test_path import *
from PageObjects.global_path import *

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


@step("select variable analysis")
def variable_analysis(context):
    logger.info("selecting variable analysis")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, variable_analysis_tab)))
    verify_element_visibility(context, variable_analysis_tab)
    click_on_element(context, XPATH, variable_analysis_tab)
    logger.info("selected variable analysis")

# @step("select variable analysis")
# def variable_analysis(context):
#     logger.info("selecting variable analysis")
#     WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, variable_analysis_tab)))
#     verify_element_visibility(context, variable_analysis_tab)
#     click_on_element(context, XPATH, variable_analysis_tab)
#     logger.info("selected variable analysis")

@step("select univariate operation")
def select_univariate_operatione(context):
    logger.info("selecting univariate operation")
    time.sleep(5)
    WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, Univariate_path))
    )
    verify_element_visibility(context, Univariate_path)
    click_on_element(context, XPATH, Univariate_path)
    logger.info("selected univariate operation")




@step("select coninous variable")
def select_coninous_variable(context):
    logger.info("selecting coninous variable")
    time.sleep(4)
    WebDriverWait(context.driver, 10).until(EC.element_to_be_clickable((By.XPATH, contineous_variable_path)))
    element = context.driver.find_element(By.XPATH, contineous_variable_path)
    verify_element_visibility(context, contineous_variable_path)
    click_on_element(context, XPATH, contineous_variable_path)
    logger.info("selected coninous variable")


    @step("selecting coninous variables")
    def select_coninous_variables(context):
      logger.info("selecting coninous variables")

    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, contineous_variables_path)))
    element = context.driver.find_element(By.XPATH, contineous_variables_path)
    verify_element_visibility(context, contineous_variables_path)
    time.sleep(5)
    click_on_element(context, XPATH, contineous_variables_path)
    logger.info("selected coninous variables")

@step("select Bivariate operation")
def select_Bivariate_operatione(context):
    logger.info("selecting univariate operation")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, Bivariate_path)))
    verify_element_visibility(context, Bivariate_path)
    click_on_element(context, XPATH, Bivariate_path)
    logger.info("selected Bivariate operation")

@step('select method option')
def methodoption_option(context):
    logger.info("selecting method option")
    verify_element_visibility(context, method_path)
    variable_element = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, method_path)))

    time.sleep(5)
    ActionChains(context.driver).click(variable_element).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("selected method option")

# @step("select  Method")
# def select_Method(context):
#     logger.info("selecting Method")
#     WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, method_path)))
#     verify_element_visibility(context, method_path)
#     time.sleep(5)
#     click_on_element(context, XPATH, method_path)
#     logger.info("selected Method")
# @step("select Method_option")
# def select_Method_option(context):
#     logger.info("Selecting method option")

#     # 1. Click the "Select method" span to open dropdown
#     method_dropdown = WebDriverWait(context.driver, 20).until(
#         EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Select method')]"))
#     )
#     method_dropdown.click()
#     logger.info("Clicked on Method dropdown to open options")

#     # 2. Wait for options to appear
#     options = WebDriverWait(context.driver, 20).until(
#         EC.presence_of_all_elements_located((By.XPATH, "//ul[@role='listbox']/li"))
#     )

#     # 3. Select the first option (stable for tests)
#     option = options[0]
#     option_text = option.text.strip()
#     option.click()

#     logger.info(f"Selected method option: {option_text}")

@step("select first continous variable")
def select_first_continous_variable(context):
    logger.info("selecting first continous variable")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, first_continuous_var_path))
    )
    verify_element_visibility(context, first_continuous_var_path)
    click_on_element(context, XPATH, first_continuous_var_path)
    logger.info("selected first continous variable")


@step("select second continous variable")
def select_second_continous_variable(context):
    logger.info("selecting second continous variable")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, second_continuous_var_path)))
    verify_element_visibility(context, second_continuous_var_path)
    click_on_element(context, XPATH, second_continuous_var_path)
    logger.info("selected second continous variable")


@step("select third continous variable")
def select_second_continous_variable(context):
    logger.info("selecting third continous variable")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, third_continuous_var_path)))
    verify_element_visibility(context, third_continuous_var_path)
    click_on_element(context, XPATH, third_continuous_var_path)
    logger.info("selected third continous variable")
    
@step("select Color variable")
def select_Color_variable(context):
    logger.info("selecting  Color variable")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, colorvariable_path))
    )
    verify_element_visibility(context, colorvariable_path)
    click_on_element(context, XPATH, colorvariable_path)
    logger.info("selected  Color variable")

@step("select Color variable options")
def select_Color_variable_options(context):
    logger.info("selecting  Color variable option")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, colorvariableoptions_path))
    )
    verify_element_visibility(context, colorvariableoptions_path)
    click_on_element(context, XPATH, colorvariableoptions_path)
    logger.info("selected  Color variable option")

@step("select Multivariate Operation")
def select_Univariate_Operation(context):
    logger.info("selecting Multivariate Operation")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, Multivariate_path))
    )
    verify_element_visibility(context, Multivariate_path)
    click_on_element(context, XPATH, Multivariate_path)
    logger.info("selected Multivariate Operation")
