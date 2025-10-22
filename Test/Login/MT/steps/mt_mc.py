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

@step('click on Model Comparison sub-module')
def click_model_comparison_tab(context):
    logger.info("Clicking on Model Comparison sub-module")
    verify_element_visibility(context, model_comparison_xpath)
    click_on_element(context, XPATH, model_comparison_xpath)
    logger.info("Clicked Model Comparison sub-module tab successfully")

@step('select model comparison operation')
def select_model_comparison_operation(context):
    logger.info("Selecting Model Comparison operation")
    verify_element_visibility(context, model_comparison_xpath_operation)
    time.sleep(4)
    click_on_element(context, XPATH, model_comparison_xpath_operation)
    logger.info("Selected Model Comparison operation successfully")
    time.sleep(2)





