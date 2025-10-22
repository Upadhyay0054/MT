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
from behave import step
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import random
from Utilities.utils import verify_element_visibility, click_on_element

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
from PageObjects.EDA.time_series_analysis_path import *
@step("select continuous variable options")
def continuous_option(context):
    logger.info("Selecting continuous variable options")
    time.sleep(6)
    # Wait for dropdown to be visible
    verify_element_visibility(context, contineous_variable_path)
    variable_element = WebDriverWait(context.driver, 30).until(
        EC.visibility_of_element_located((By.XPATH, contineous_variable_path))
    )
    
    # Open dropdown
    time.sleep(2)
    variable_element.click()
    time.sleep(1)
    
    # Skip "Select all" (first option), then select the 2nd option
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("Selected first continuous variable (skipped 'Select all')")
    
    time.sleep(2)
    
    # # Reopen dropdown if it closes
    # variable_element.click()
    # time.sleep(1)
    
    # Skip "Select all" again, then move down to the 3rd option
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("Selected second continuous variable (skipped 'Select all')")
    
    time.sleep(2)
    logger.info("Finished selecting two continuous variable options")
    
@step("select continuous variable  with options")
def continuous_option(context):
    logger.info("Selecting continuous variable options")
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
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("Selected first continuous variable (skipped 'Select all')")
    
    # time.sleep(2)
    
    # # # Reopen dropdown if it closes
    # # variable_element.click()
    # # time.sleep(1)
    
    # # Skip "Select all" again, then move down to the 3rd option
    # ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
    # logger.info("Selected second continuous variable (skipped 'Select all')")
    
    # time.sleep(2)
    logger.info("Finished selecting two continuous variable options")
    
@step("select Time variable analysis")
def variable_analysis(context):
    logger.info("selecting variable analysis")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, timevariable_analysis_tab)))
    verify_element_visibility(context, timevariable_analysis_tab)
    click_on_element(context, XPATH, timevariable_analysis_tab)
    logger.info("selected variable analysis")



@step("select Stationary Test operation")
def Stationary_Test_operation(context):
    logger.info("selecting Stationary Test operations")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, Stationary_Test_path)))
    verify_element_visibility(context, Stationary_Test_path)
    click_on_element(context, XPATH,Stationary_Test_path)
    logger.info("selected Stationary Test operation")

@step("add lag order")
def add_lag_order(context):
    logger.info("Adding add lag order")
    input_box = WebDriverWait(context.driver, 20).until(EC.visibility_of_element_located((By.XPATH, lag_order_path)))
    value = round(random.uniform(1, 6))
    input_box.clear()
    input_box.send_keys(str(value))
    time.sleep(3)
    logger.info(f"Added lag order level: {value}")



@step("select ACF PACF Plot operation")
def ACF_PACF_Plot_path(context):
    logger.info("select ACF PACF Plot operation ")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, ACF_Plot_path)))
    verify_element_visibility(context, ACF_Plot_path)
    time.sleep(5)
    
    click_on_element(context, XPATH, ACF_Plot_path)
    time.sleep(5)
    logger.info("selected ACF PACF Plot operation ")

    
# def time_variable(context):
#     logger.info("Selecting time_variable")

#     # Wait until the element is clickable
#     element = WebDriverWait(context.driver,20).until(EC.element_to_be_clickable((By.XPATH, time_variable_path)))
#     time.sleep(3)
#     # Click the element directly
#     element.click()

#     logger.info("Time_variable selected")

@step("select time variablesoptions")
def select_categorical_variable_options(context):
    options = context.driver.find_elements(By.XPATH, "//li[@class='MuiAutocomplete-option Mui-focused']")

    total = len(options)
    if total == 0:
        raise Exception("No options found in dropdown")

    times = random.randint(1, total)

    actions = ActionChains(context.driver)
    for _ in range(times):
        actions.send_keys(Keys.ARROW_DOWN)
    actions.send_keys(Keys.ENTER)
    actions.perform()


@step("select GrangerCausalityTest operation")
def Granger_Causality_Test(context):
    logger.info("selecting GrangerCausalityTest operation")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, Granger_Causality_Test_path)))
    verify_element_visibility(context, Granger_Causality_Test_path)
    click_on_element(context, XPATH, Granger_Causality_Test_path)
    logger.info("selected GrangerCausalityTest operation")


@step("select Cointegration Test operation")
def Cointegration_Test_operation(context):
    logger.info("selecting Cointegration Test operation")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, Cointegration_Test_path)))
    verify_element_visibility(context, Cointegration_Test_path)
    click_on_element(context, XPATH, Cointegration_Test_path)
    logger.info("selected Cointegration Test operation")


@step("select Seasonality Test operation")
def Seasonality_Test(context):
    logger.info("selecting Seasonality_Test operation")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, Seasonality_Test_path)))
    verify_element_visibility(context, Seasonality_Test_path)
    time.sleep(5)
    click_on_element(context, XPATH, Seasonality_Test_path)
    logger.info("selected Seasonality_Test operation")


@step("select Model & options")
def select_Model_options(context):
    logger.info("Selecting Model & options")
    time.sleep(6)
    # Wait for dropdown to be visible
    verify_element_visibility(context, model_path)
    variable_element = WebDriverWait(context.driver, 30).until(
        EC.visibility_of_element_located((By.XPATH, model_path))
    )
    
    # Open dropdown
    time.sleep(2)
    variable_element.click()
    time.sleep(1)
    
    # Skip "Select all" (first option), then select the 2nd option
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("Selected Model & options")
     
    # WebDriverWait(context.driver, 90).until(
    #     EC.element_to_be_clickable((By.XPATH, model_path))
    # )
    # verify_element_visibility(context, model_path)
    # click_on_element(context, XPATH, model_path)

    # options = context.driver.find_elements(
    #     By.XPATH, "//ul[@class='MuiList-root MuiList-padding MuiMenu-list css-1pe91p']"
    # )

    # total = len(options)
    # if total == 0:
    #     raise Exception("No options found in dropdown")

    # times = random.randint(1, total)

    # actions = ActionChains(context.driver)
    # for _ in range(times):
    #     actions.send_keys(Keys.ARROW_DOWN)
    # actions.send_keys(Keys.ENTER)
    # actions.perform()


@step("select Period & options dropdown")
def select_period_options(context):
    logger.info("Selecting Period & options")
    WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, period_path))
    )
    verify_element_visibility(context, period_path)
    click_on_element(context, XPATH, period_path)

    options = context.driver.find_elements(
        By.XPATH, "//ul[@class='MuiList-root MuiList-padding MuiMenu-list css-1pe91p']"
    )

    total = len(options)
    if total == 0:
        raise Exception("No options found in dropdown")

    times = random.randint(1, total)

    actions = ActionChains(context.driver)
    for _ in range(times):
        actions.send_keys(Keys.ARROW_DOWN)
    actions.send_keys(Keys.ENTER)
    actions.perform()

# @step("select Period & options dropdown")
# def select_period_options(context):
#     WebDriverWait(context.driver, 90).until(
#         EC.element_to_be_clickable((By.XPATH, period_path))
#     )
#     verify_element_visibility(context, period_path)
#     click_on_element(context, XPATH, period_path)

#     options = context.driver.find_elements(
#         By.XPATH, "//ul[@class='MuiList-root MuiList-padding MuiMenu-list css-1pe91p']"
#     )

#     total = len(options)
#     if total == 0:
#         raise Exception("No options found in dropdown")

#     times = random.randint(1, total)
#     actions = ActionChains(context.driver)
#     for _ in range(times):
#         actions.send_keys(Keys.ARROW_DOWN)
#     actions.send_keys(Keys.ENTER)
#     actions.perform()