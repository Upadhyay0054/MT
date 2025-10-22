import time
from behave import *
from selenium.common import NoSuchElementException
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Utilities.utils import *
import logging
from PageObjects.DM.data_preparation_path import *
from Utilities.log import logger
from Test.Login.Steps.login_steps import *
from Test.Login.Data_management.steps.data_preparation_steps import *
from Test.Login.Steps.create_project_steps import *
from Test.Login.Steps.import_dataset_steps import *
from Test.Login.Steps.data_ingestion_steps import *
from Test.Login.Steps.change_DataType_steps import *
from PageObjects.EDA.prelimSteps_summary_stat_path import *
from Test.Login.Steps.global_steps import *


@step('click EDA dropdown button')
def EDA_dropdown_button(context):
    logger.info("clicking EDA dropdown button")
    verify_element_visibility(context, eda_path)
    click_on_element_with_retry(context, XPATH, eda_path)
    logger.info("clicked on EDA dropdown button")
    

@step('select Preliminary Steps')
def select_Preliminary_steps(context):
    logger.info("selecting Preliminary Steps")
    verify_element_visibility(context, preliminary_steps_path)
    click_on_element_with_retry(context, XPATH, preliminary_steps_path)
    logger.info("selected Preliminary Steps")
    WebDriverWait(context.driver, 60).until(EC.visibility_of_element_located((By.XPATH, summary_statistics_button_path)))
    

@step('select summary statistics operation')
def select_summary_statistics(context):
    logger.info("selecting summary statistics operation")
    verify_element_visibility(context, summary_statistics_button_path)
    click_on_element_with_retry(context, XPATH, summary_statistics_button_path)
    logger.info("selected summary statistics operation")


@step('select variable type continuous variable')
def select_continuous_variable(context):
    logger.info(f"Selecting variable type continuous variable:")
    verify_element_visibility(context, variable_type_dropdown_path)
    click_on_element_with_retry(context, XPATH, variable_type_dropdown_path)
    WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, variable_type_dropdown_list_path)))
    variable_type = context.driver.find_elements(By.XPATH, variable_type_dropdown_list_path)
    select_drop_down_element(context, "Continuous Variable", variable_type)
    logger.info(f"Selected variable type continuous variable:")






@step('change variable type to categorical variable')
def categorical_variable(context):
    logger.info(f"changing variable type to categorical variable:")
    verify_element_visibility(context, variable_type_dropdown_path)
    click_on_element_with_retry(context, XPATH, variable_type_dropdown_path)
    WebDriverWait(context.driver, 10).until(EC.presence_of_element_located((By.XPATH, variable_type_dropdown_list_path)))
    variable_type = context.driver.find_elements(By.XPATH, variable_type_dropdown_list_path)
    select_drop_down_element(context, "Categorical Variable", variable_type)
    logger.info(f"changed variable type to categorical variable:")


@step('select categorical variable option')
def categorical_variable_option(context):
    logger.info("selecting categorical variable option")
    verify_element_visibility(context, categorical_variable_path)
    variable_element2 = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, categorical_variable_path)))
    ActionChains(context.driver).click(variable_element2).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("selected categorical variable option")


@step('select overall summary statistics')
def overall_summary(context):
    logger.info("selecting overall summary statistics")
    verify_element_visibility(context, overall_summary_path)
    click_on_element_with_retry(context, XPATH, overall_summary_path)
    logger.info("selected overall summary statistics")
