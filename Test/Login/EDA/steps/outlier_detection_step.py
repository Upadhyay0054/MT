import time
from behave import *
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from Utilities.utils import *
from random import randint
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
from PageObjects.EDA.prelimSteps_summary_stat_path import *
from Test.Login.EDA.steps.prelimSteps_summary_stat_steps import *
from PageObjects.EDA.outlier_detection_path import *
from Test.Login.Steps.global_steps import *


@step('select Treating Outliers')
def Treating_Outliers(context):
    logger.info(f"selecting Treating Outliers")
    WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, treating_outliers_path)))
    click_on_element(context, XPATH, treating_outliers_path)
    logger.info(f"clicked on the Data Ingestion")


@step('select Outlier Detection')
def Outlier_Detection(context):
    logger.info(f"selecting Outlier Detection")
    time.sleep(6)
    WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, outlier_detection)))
    click_on_element(context, XPATH, outlier_detection)
    logger.info(f"clicked on the Data Ingestion")


@step('select continuous variables')
def continuous_variables(context):
    logger.info(f"selecting continuous variables")
    time.sleep(3)
    continuous_var = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, contineous_variable_dropdown_path)))
    ActionChains(context.driver).click(continuous_var).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER, Keys.ARROW_DOWN, Keys.ENTER).perform()
    click_on_element(context, XPATH, dropdown_var_close)
    logger.info(f"selected continuous variables")

@step('select detection method')
def detection_method(context):
    logger.info(f"Selecting detection method:")
    time.sleep(3)
    click_on_element(context, XPATH, select_detection_method_dropdown)
    WebDriverWait(context.driver, 10).until(EC.element_to_be_clickable((By.XPATH, select_detection_method_dropdown)))
    detection_method_element = context.driver.find_elements(By.XPATH, detection_method_list)
    select_drop_down_element(context, "Z_score", detection_method_element)
    time.sleep(3)
    logger.info(f"Selected Z_score:")


@step('provide threshold value from 0 to 5')
def provide_threshold(context):
    logger.info("Providing threshold value from 0 to 5")
    time.sleep(3)
    threshold_input = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, threshold_value_path)))
    threshold_input.clear()  
    threshold_input.send_keys(str(random.randint(0, 5)))
    logger.info("Threshold value provided successfully")


@step('select treatment method')
def treatment_method(context):
    logger.info(f"Selecting treatment method:")
    time.sleep(3)
    click_on_element(context, XPATH, treatment_method_dropdown)
    WebDriverWait(context.driver, 10).until(EC.element_to_be_clickable((By.XPATH, treatment_method_dropdown)))
    treatment_method_element = context.driver.find_elements(By.XPATH, treatment_method_list)
    select_drop_down_element(context, "Mean", treatment_method_element)
    logger.info(f"Selected Mean:")


@step('select perform operation by')
def perform_operation_by(context):
    logger.info(f"Selecting perform operation by:")
    time.sleep(2)
    click_on_element(context, XPATH, perform_operation_by_dropdown)
    WebDriverWait(context.driver, 10).until(EC.element_to_be_clickable((By.XPATH, perform_operation_by_dropdown)))
    perform_operation_element = context.driver.find_elements(By.XPATH, perform_operation_by_list)
    select_drop_down_element(context, "Creating a new dataset", perform_operation_element)
    logger.info(f"Selected Creating a new dataset:")


@step('provide new dataset')
def provide_new_dataset(context):
    logger.info("Providing new dataset:")
    time.sleep(2)
    random_dataset_name = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    dataset_name = "Dataset_" + random_dataset_name

    dataset_input_element = context.driver.find_element(By.XPATH, dataset_input_xpath)
    dataset_input_element.send_keys(dataset_name)
    logger.info(f"Provided dataset name: {dataset_name}")