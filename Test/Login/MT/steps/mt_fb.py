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

@step('click on fairness & biasness sub-module')
def click_fairness_biasness_sub_module(context):
    logger.info(f"clicking on fairness & biasness sub-module ")
    verify_element_visibility(context, fairness_biasness_path)
    click_on_element(context, XPATH, fairness_biasness_path)
    time.sleep(2)
    logger.info(f"Clicked on fairness & biasness sub-module ")
    time.sleep(2)

@step('select biasness operation')
def select_biasness_operation(context):
    logger.info(f"selecting biasness operation ")
    verify_element_visibility(context, biasness_paht)
    click_on_element(context, XPATH, biasness_paht)
    time.sleep(2)
    logger.info(f"selected biasness operation ")
    time.sleep(2)

@step('select fairness operation')
def select_fairness_operation(context):
    logger.info(f"selecting fairness operation ")
    verify_element_visibility(context, fairness_path)
    click_on_element(context, XPATH, fairness_path)
    time.sleep(2)
    logger.info(f"selected fairness operation ")
    time.sleep(2)


@step('select technique')
def select_technique(context):
    logger.info("selecting technique")
    technique_element = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, technique_dropdown_path)))
    verify_element_visibility(context, technique_dropdown_path)
    time.sleep(3)
    ActionChains(context.driver).click(technique_element).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("selected technique")

@step('select algorithm')
def select_algorithm(context):
    logger.info("selecting algorithm")
    algorithm_element = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, algorithm_dropdown_path)))
    verify_element_visibility(context, technique_dropdown_path)
    time.sleep(3)
    ActionChains(context.driver).click(algorithm_element).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("selected algorithm")
