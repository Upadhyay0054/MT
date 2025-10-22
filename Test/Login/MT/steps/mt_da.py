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

@step('click on drift analysis sub-module')
def click_drift_analysis_sub_module(context):
    logger.info(f"clicking on drift analysis sub-module ")
    verify_element_visibility(context, drift_analysis_path)
    click_on_element(context, XPATH, drift_analysis_path)
    time.sleep(2)
    logger.info(f"Clicked on drift analysis sub-module ")
    time.sleep(2)

@step('select data drift operation')
def select_data_drift_operation(context):
    logger.info(f"selecting data drift operation ")
    verify_element_visibility(context, data_drift_path)
    click_on_element(context, XPATH, data_drift_path)
    time.sleep(2)
    logger.info(f"selected data drift operation ")
    time.sleep(2)

@step('select reference dataset')
def select_reference_dataset(context):
    logger.info("selecting reference dataset")
    dataset_element = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, refrence_dataset_path)))
    verify_element_visibility(context, dataset_option_xpath)
    time.sleep(3)
    ActionChains(context.driver).click(dataset_element).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("selected reference dataset")

@step('select monitoring variable')
def select_monitoring_variable(context):
    logger.info("selecting monitoring dataset")
    dataset_element = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, monitoring_variable_path)))
    verify_element_visibility(context, dataset_option_xpath)
    time.sleep(3)
    ActionChains(context.driver).click(dataset_element).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("selected monitoring dataset")
