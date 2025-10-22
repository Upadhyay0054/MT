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


@step('click on scoring-scaling sub-module')
def click_scoring_scaling_sub_module(context):
    logger.info(f"clicking on scoring-scaling sub-module ")
    verify_element_visibility(context, scoring_scaling_path)
    click_on_element(context, XPATH, scoring_scaling_path)
    time.sleep(2)
    logger.info(f"Clicked on scoring-scaling sub-module ")
    time.sleep(2)

@step('select socring operation')
def select_scoring_operation(context):
    logger.info(f"selecting scoring operation ")
    time.sleep(2)
    verify_element_visibility(context, scoring_path)
    click_on_element(context, XPATH, scoring_path)
    time.sleep(2)
    logger.info(f"selected scoring operation ")
    time.sleep(2)

@step('select scaling operation')
def select_scaling_operation(context):
    logger.info(f"selecting scaling operation ")
    time.sleep(2)
    verify_element_visibility(context, scaling_path)
    click_on_element(context, XPATH, scaling_path)
    time.sleep(2)
    logger.info(f"selected scaling operation ")
    time.sleep(2)
