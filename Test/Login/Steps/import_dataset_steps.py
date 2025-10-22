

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
# from pywinauto import Application, ElementNotFoundError
from configuration.credentials import *
import os



@step('click on the dropdown button Data Management')
def click_on_Data_Management(context):
    logger.info(f"Clicking on the dropdown button Data Management")
    verify_element_visibility_with_retry(context, data_mgmt_drdwn)
    # time.sleep(3)
    click_on_element_with_retry(context, XPATH, data_mgmt_drdwn)
    # time.sleep(3)
    selected_validation(context, XPATH, data_mgmt_drdwn)
    logger.info(f"Clicked on the dropdown button Data Management")


@step("select an option Data Ingestion")
def select_Data_Ingestion(context):
    logger.info(f"clicking on the Data Ingestion")
    verify_element_visibility_with_retry(context, data_ingestion)
    click_on_element_with_retry(context, XPATH, data_ingestion)
    logger.info(f"clicked on the Data Ingestion")


@step('click on the button Import Dataset')
def click_on_Import_Dataset(context):
    logger.info(f"clicking on the button Import Dataset")
    verify_element_visibility_with_retry(context, imprt_dataset)
    time.sleep(3)
    click_on_element_with_retry(context, XPATH, imprt_dataset)
    logger.info(f"clicked on the button Import Dataset")


@step('click on the Flat Files')
def click_on_Flat_Files(context):
    logger.info("clicking on the Flat Files")
    verify_element_visibility_with_retry(context, import_flat_files)
    click_on_element_with_retry(context, XPATH, import_flat_files)
    logger.info("clicked on the Flat Files")

@step('select file to upload')
def select_file_to_upload(context):
    logger.info("selecting file to upload")
    verify_element_visibility_with_retry(context, choose_file_to_imprt_flat_file)
    click_on_element_with_retry(context, XPATH, choose_file_to_imprt_flat_file)
    logger.info("selected file to upload")



@step('select the file from browser window')
def open_browser_window(context):
    time.sleep(2)
    logger.info("Selecting dataset file from local system")

    # make sure the file exists
    if not os.path.exists(DM_DS_import_file_loc):
        raise FileNotFoundError(f"Dataset not found at: {DM_DS_import_file_loc}")

    # find the file input element
    file_input = context.driver.find_element(By.XPATH, "//input[@type='file']")

    # send local file path to input
    file_input.send_keys(DM_DS_import_file_loc)

    logger.info(f"Uploaded file successfully: {DM_DS_import_file_loc}")


@step('click on the Import Dataset to upload the file')
def verify_dataset_import(context):
    logger.info(f"clicking on the button Import Dataset")
    verify_element_visibility_with_retry(context, Upload_dataset)
    time.sleep(2)
    click_on_element_with_retry(context, XPATH, Upload_dataset)
    logger.info(f"clicked on the button Import Dataset")


@step('verify the element after upload completion')
def verify_element_after_upload(context):
    logger.info ("verifying element after upload completion")
    verify_element_visibility_with_retry(context, upload_complete_confirmation)
    logger.info("verified element after upload completion")