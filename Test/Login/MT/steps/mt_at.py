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

# @step('click MT module')
# def click_MT_module(context):
#     logger.info(f"clicking on MT module ")
#     verify_element_visibility(context, MT_path)
#     click_on_element(context, XPATH, MT_path)
#     time.sleep(2)
#     logger.info(f"Clicked on MT module ")
#     time.sleep(2)

@step('click MT module')
def click_MT_module(context):
    logger.info("clicking on MT module")
    verify_element_visibility(context, MT_path)
    try:
        WebDriverWait(context.driver, 10).until(
            EC.invisibility_of_element_located((By.CLASS_NAME, "MuiBackdrop-root"))
        )
        logger.info("Backdrop overlay is gone. Proceeding to click.")
    except Exception as e:
        logger.warning(f"Backdrop overlay may still be visible: {e}")
    try:
        element = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, MT_path))
        )
        element.click()
        logger.info("Clicked on MT module")
    except Exception as e:
        logger.critical(f"Failed to click on MT module: {e}")
        raise
    time.sleep(2)

@step('click assumption-testing sub-module')
def select_assumption_testing(context):
    logger.info(f"selecting assumption-testing sub-module")
    verify_element_visibility(context, assumption_testing_path)
    click_on_element(context, XPATH, assumption_testing_path)
    time.sleep(2)
    logger.info(f"selected assumption-testing sub-module")
    time.sleep(2)

@step('select assumption testing operation')
def select_assumption_testing_operation(context):
    logger.info(f"selecting assumption testing operation ")
    verify_element_visibility(context, assumption_testing_path_operation)
    click_on_element(context, XPATH, assumption_testing_path_operation)
    time.sleep(2)
    logger.info(f"selected assumption testing operation ")
    time.sleep(2)

@step('select goodness of fit test operation')
def select_goodness_of_fit_test_operation(context):
    logger.info(f"selecting goodness of fit test operation ")
    verify_element_visibility(context, goodness_of_fit_path)
    click_on_element(context, XPATH, goodness_of_fit_path)
    time.sleep(2)
    logger.info(f"selected goodness of fit test operation ")
    time.sleep(2)

@step('select any random HL test from dropdown')
def select_random_hl_test(context):
    logger.info("Selecting random HL test from dropdown")

    verify_element_visibility(context, HL_test_xpath)
    click_on_element(context, XPATH, HL_test_xpath)
    time.sleep(2)
    ActionChains(context.driver).send_keys(
        Keys.ARROW_DOWN, Keys.ENTER
    ).perform()
    logger.info("Random HL test clicked successfully")
    time.sleep(2)

