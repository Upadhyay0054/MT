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
from Test.Login.Data_management.steps.data_preparation_steps import *


from PageObjects.sampling_path import *

import time
from behave import *
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Utilities.utils import *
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
from PageObjects.FE.Numerical_transformation_path import *
from Test.Login.FE.steps.Numerical_transformation_step import *
from Test.Login.Steps.global_steps import *
from behave import step
import random
import random
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from behave import *
from Utilities.assertions import *
from configuration.driver_config import initialize_browser
from configuration.typical_config import *
from configuration.credentials import *
from Utilities.waits import *
from Utilities.utils import *
from selenium.webdriver import Keys
from PageObjects.global_path import *
from selenium.webdriver.common.action_chains import ActionChains

@step('click on Sampling&Segmentation dropdown')
def SS_dropdown_button(context):
    logger.info("clicking S&S dropdown button")
    verify_element_visibility(context, ss_path)
    click_on_element_with_retry(context, XPATH, ss_path)
    logger.info("clicked on S&S dropdown button")


@step('select Sampling')
def select_Sampling(context):
    logger.info("selecting Sampling")
    verify_element_visibility(context, sampling_path)
    click_on_element_with_retry(context, XPATH, sampling_path)
    logger.info("selected Sampling")


@step('select visual imbalance operation')
def select_visual_imbalance(context):
    logger.info("selecting visual imbalance operation")
    WebDriverWait(context.driver, 60).until(
        EC.visibility_of_element_located((By.XPATH, visualize_button)))
    verify_element_visibility(context, visualize_button)
    click_on_element_with_retry(context, XPATH, visualize_button)
    verify_element_visibility(context, visualize_method_dd_path)
    logger.info("selected visual imbalance operation")



@step('select visualization type')
def visualization_type(context):
    options = ['Shannon Entropy', 'Count Plot']
    chosen = random.choice(options)

    logger.info(f"Selecting visualization type: {chosen}")
    WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, select_var))
    )
    verify_element_visibility(context, visualize_method_dd_path)
    click_on_element_with_retry(context, XPATH, visualize_method_dd_path)
    verify_element_visibility(context, visualize_method_dd_list)

    elements = context.driver.find_elements(By.XPATH, visualize_method_dd_list)
    select_drop_down_element(context, chosen, elements)
    logger.info(f"Selected visualization type: {chosen}")



@step('select sampling operation')
def select_sampling(context):
    logger.info("selecting sampling operation")
    WebDriverWait(context.driver, 60).until(
        EC.visibility_of_element_located((By.XPATH, sampling_button)))
    verify_element_visibility(context, sampling_button)
    click_on_element_with_retry(context, XPATH, sampling_button)
    verify_element_visibility(context, sampling_ratio)
    logger.info("selected sampling operation")



@step('select sampling method')
def sampling_type(context):
    options = ['Random', 'Stratified', 'Systematic', 'Clustered']
    chosen = random.choice(options)

    logger.info(f"Selecting sampling method: {chosen}")
    WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, select_var))
    )
    verify_element_visibility(context, sampling_method_dd_path)
    click_on_element_with_retry(context, XPATH, sampling_method_dd_path)
    verify_element_visibility(context, sampling_method_dd_list)

    elements = context.driver.find_elements(By.XPATH, sampling_method_dd_list)
    select_drop_down_element(context, chosen, elements)
    logger.info(f"Selected sampling method: {chosen}")




@step('select resampling operation')
def select_resampling(context):
    logger.info("selecting resampling operation")
    WebDriverWait(context.driver, 90).until(
        EC.visibility_of_element_located((By.XPATH, resampling_button)))
    verify_element_visibility(context, resampling_button)
    click_on_element_with_retry(context, XPATH, resampling_button)
    logger.info("selected resampling operation")

@step('select resampling methodology')
def resampling_methodology(context):
    options = ['Over Sampling', 'Under Sampling']
    chosen = random.choice(options)

    logger.info(f"Selecting resampling methodology: {chosen}")
    WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, select_cat_var))
    )
    verify_element_visibility(context, resampling_methodology_dd_path)
    click_on_element_with_retry(context, XPATH, resampling_methodology_dd_path)
    verify_element_visibility(context, resampling_methodology_dd_list)

    elements = context.driver.find_elements(By.XPATH, resampling_methodology_dd_list)
    select_drop_down_element(context, chosen, elements)
    logger.info(f"Selected resampling methodology: {chosen}")


@step('select resampling method')
def resampling_method(context):
    options = ['Random oversampling', 'Random undersampling']
    chosen = random.choice(options)

    logger.info(f"Selecting resampling method type: {chosen}")
    WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, select_cat_var))
    )
    verify_element_visibility(context, resampling_method_dd_path)
    click_on_element_with_retry(context, XPATH, resampling_method_dd_path)
    verify_element_visibility(context, resampling_method_dd_list)

    elements = context.driver.find_elements(By.XPATH, resampling_method_dd_list)
    select_drop_down_element(context, chosen, elements)
    logger.info(f"Selected resampling method type: {chosen}")
    



@step('select splitting operation')
def select_splitting(context):
    logger.info("selecting splitting operation")
    WebDriverWait(context.driver, 60).until(
        EC.visibility_of_element_located((By.XPATH, splitting_button)))
    verify_element_visibility(context, splitting_button)
    click_on_element_with_retry(context, XPATH, splitting_button)
    time.sleep(3)
    verify_element_visibility(context, splitting_slider)
    logger.info("selected splitting operation")



@step('select splitting method')
def splitting_method(context):
    options = ['Random Split', 'Stratified Split']
    chosen = random.choice(options)

    logger.info(f"Selecting splitting method: {chosen}")
    WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, select_var))
    )
    verify_element_visibility(context, splitting_method_dd_path)
    click_on_element_with_retry(context, XPATH, splitting_method_dd_path)
    verify_element_visibility(context, splitting_method_dd_list)

    elements = context.driver.find_elements(By.XPATH, splitting_method_dd_list)
    select_drop_down_element(context, chosen, elements)
    logger.info(f"Selected splitting method: {chosen}")
    
    
@step('select Sampling Timeseries operation')
def select_Sampling_Timeseries_operation(context):
    logger.info("selecting Sampling Timeseries operation")
    WebDriverWait(context.driver, 60).until(
        EC.visibility_of_element_located((By.XPATH, Sampling_Timeseries_button)))
    verify_element_visibility(context, Sampling_Timeseries_button)
    click_on_element_with_retry(context, XPATH, Sampling_Timeseries_button)
    logger.info("selected Sampling Timeseries operation")


@step('select start date')
def select_start_date(context):
    start_date = "31-12-1938"

    logger.info(f"Selecting start date: {start_date}")
    WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, start_date_input_path))
    )
    verify_element_visibility(context, start_date_input_path)

    start_date_element = context.driver.find_element(By.XPATH, start_date_input_path)
    start_date_element.clear()
    start_date_element.send_keys(start_date)

    logger.info(f"Selected start date: {start_date}")


@step('select end date')
def select_end_date(context):
    end_date = "31-12-1941"

    logger.info(f"Selecting end date: {end_date}")
    WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, end_date_input_path))
    )
    verify_element_visibility(context, end_date_input_path)

    end_date_element = context.driver.find_element(By.XPATH, end_date_input_path)
    end_date_element.clear()
    end_date_element.send_keys(end_date)

    logger.info(f"Selected end date: {end_date}")









