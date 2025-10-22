import time
import re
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

from Test.Login.Steps.global_steps import *
from behave import step

from PageObjects.MI.fi_path import *

@step('click MI module')
def ME_module(context):
    logger.info(f"selecting MI module")
    verify_element_visibility(context, mi_path)
    click_on_element(context, XPATH, mi_path)
    logger.info(f"clicked on the MI module")
    
@step('Select FI  Submodule')
def FI_Submodule(context):
    logger.info(f"selecting FI  Submodule")
    verify_element_visibility(context, fi_mod_path)
    click_on_element(context, XPATH, fi_mod_path)
    logger.info(f"Selected  the FI  Submodule")
    
@step('Select FI Operation')
def FI_Operation(context):
    logger.info(f"selecting FI Operation")
    verify_element_visibility(context, fi_op_path)
    click_on_element(context, XPATH, fi_op_path)
    logger.info(f"Selected  the FI Operation")
    
@step('select permutation importance type')
def select_permutation_importance_type(context):
    logger.info(f"permutation importance type")
    WebDriverWait(context.driver, 60).until(EC.presence_of_element_located((By.XPATH, select_target_var)))
    verify_element_visibility(context, importance_type_path)
    click_on_element_with_retry(context, XPATH, select_permutation_importance_type)
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info(f"Selected target variable: permutation importance type")
    
@step('select model variable')
def select_model_variable(context):
    dropdown = WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, select_model_var)))
    dropdown.click()
  
    options = WebDriverWait(context.driver, 60).until(
        EC.presence_of_all_elements_located((By.XPATH, "//div[@class='MuiPopper-root MuiAutocomplete-popper css-d6bniv']"))
    )
    random.choice(options).click()
