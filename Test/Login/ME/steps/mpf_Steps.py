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

from PageObjects.ME.Model_initiation_path import *
from PageObjects.ME.mpf import *
from Test.Login.FE.steps.Numerical_transformation_step import *
from Test.Login.Steps.global_steps import *
from behave import step
import random


    
@step('Select Model Prediction and forecasting operation')
def MPF_Operation(context):
    logger.info(f"selecting  Model Prediction and forecasting operation ")
    verify_element_visibility(context, mpf_path)
    click_on_element(context, XPATH, mpf_path)
    logger.info(f"Selected  the  Model Prediction and forecasting operation ")
    
    



    
@step('select Prediction dataset name')
def select_random_option(context):
    # Click the dropdown to open it
    dropdown = WebDriverWait(context.driver, 60).until(
        EC.element_to_be_clickable((By.XPATH, prediction_dataset_xpath))
    )
    dropdown.click()
    actions = ActionChains(context.driver)
    actions.send_keys(Keys.ARROW_DOWN).perform()
    actions.send_keys(Keys.ENTER).perform()
    

    print(f"Randomly selected option")
    
@step('select MPF target variable name')
def select_target_variable(context):
    target_variable = "Gender(BIGINT)"
    logger.info(f"Selecting target variable")

    # Wait for and open the dropdown
    WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, select_target_var))
    )
    verify_element_visibility(context, select_target_var)
    click_on_element_with_retry(context, XPATH, select_target_var)
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info(f"Selected target variable: {target_variable}")

@step('select Output table name')
def generate_table_name(Context):
   input_field = WebDriverWait(Context.driver, 30).until(
        EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter table name']"))
    )

    # Clear existing text
   input_field.clear()

    # Send the table name
   input_field.send_keys("table_name")

   print("Table name entered: table_name")



