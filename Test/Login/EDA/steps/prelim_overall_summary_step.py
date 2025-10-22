# import time
# from behave import given, when, then
# from selenium.common import NoSuchElementException
# from selenium.webdriver import Keys
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from Utilities.utils import *
# import logging
# from PageObjects.DM.data_preparation_path import *
# from Utilities.log import logger
# from Test.Login.Steps.login_steps import *
# from Test.Login.Data_management.steps.data_preparation_steps import *
# from Test.Login.Steps.create_project_steps import *
# from Test.Login.Steps.import_dataset_steps import *
# from Test.Login.Steps.data_ingestion_steps import *
# from Test.Login.Steps.change_DataType_steps import *
# from PageObjects.EDA.prelim_overall_summary_path import *


# @step('select overall summary statistics')
# def overall_summary(context):
#     logger.info("selecting overall summary statistics")
#     summary_button = WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, overall_summary_path)))
#     time.sleep(4)
#     summary_button.click()
#     logger.info("selected overall summary statistics")
#     time.sleep(3)


# @step('click submit to perform overall summary statistics operation')
# def submit_overall_summary(context):
#     logger.info("clicking submit button to perform overall summary statistics operation")
#     submit_button = WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, submit_button_path)))
#     time.sleep(8)
#     submit_button.click()
#     logger.info("clicked on submit button to perform overall summary statistics operation")
#     WebDriverWait(context.driver, 30).until(EC.presence_of_element_located((By.XPATH, operation_started_path)))


# @step('verify for overall summary statistics operation started message')
# def verify_overall_summary(context):
#     logger.info("verifying for overall summary statistics operation started message")
#     verify_element_visibility(context, operation_started_path)
#     logger.info("verified for overall summary statistics operation started message")
#     time.sleep(5)
