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

@step('click forecasting sub-module')
def click_on_forecasting(context):
    logger.info("clicking on forecasting sub-module")
    forecasting_element = WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, forecasting_path)))
    forecasting_element.click()
    time.sleep(3)
    logger.info("clicked on forecasting sub-module")

@step('select forecasting operation')
def select_forecasting_operation(context):
    logger.info("selecting forecasting operation")
    operation_element = WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, forecasting_operation_path)))
    operation_element.click()
    time.sleep(3)
    logger.info("selected forecasting operation")