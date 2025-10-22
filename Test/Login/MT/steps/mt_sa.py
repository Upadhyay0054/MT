import time
import logging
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
from PageObjects.MT.mt_path import *
from Test.Login.FE.steps.Numerical_transformation_step import *
from Test.Login.Steps.global_steps import *
from behave import step
import random

@step('click on sensitivity-analysis sub-module')
def click_sensitivity_analysis(context):
    logger.info("Clicking on sensitivity-analysis sub-module")
    verify_element_visibility(context, sensitivity_xpath)
    click_on_element(context, XPATH, sensitivity_xpath)
    time.sleep(2)
    logger.info("Clicked sensitivity-analysis sub-module tab successfully")

@step('click on sensitivity-analysis operation')
def click_sensitivity_analysis_operation(context):
    logger.info("Clicking on 'sensitivity-analysis operation'")
    verify_element_visibility(context, sensitivity_analysis_operation_path)
    click_on_element(context, XPATH, sensitivity_analysis_operation_path)
    time.sleep(2)
    logger.info("Clicked 'sensitivity-analysis operation' successfully")

@step('select a random shock type')
def select_random_shock_type(context):
    logger.info("Selecting a random shock type")
    selected_shock = random.choice(shock_types)
    context.selected_shock_type = selected_shock
    shock_dropdown = context.driver.find_element(By.XPATH, shock_type_dropdown_xpath)
    Select(shock_dropdown).select_by_visible_text(selected_shock)

    logger.info(f"Shock type selected: {selected_shock}")

@step('enter value based on selected shock type')
def enter_shock_type_value(context):
    selected_shock = getattr(context, 'selected_shock_type', None)

    if not selected_shock:
        raise Exception("Shock type not selected before entering value.")

    if selected_shock == "Percentage":
        logger.info("Handling value for Percentage shock type")

        slider = context.driver.find_element(By.XPATH, slider_xpath)
        value = random.randint(0, 100)

        context.driver.execute_script("arguments[0].value = arguments[1]", slider, value)
        context.driver.execute_script("arguments[0].dispatchEvent(new Event('change'))", slider)

        logger.info(f"Set percentage slider value to: {value}")

    elif selected_shock == "Standard Deviation":
        logger.info("Handling value for Standard Deviation shock type")

        std_dev_dropdown_xpath = "//select[@placeholder='Select standard deviation']"
        dropdown = context.driver.find_element(By.XPATH, std_dev_dropdown_xpath)
        value = str(random.randint(1, 5))

        Select(dropdown).select_by_visible_text(value)
        logger.info(f"Selected standard deviation value: {value}")

    else:
        raise Exception(f"Unknown shock type: {selected_shock}")
    
