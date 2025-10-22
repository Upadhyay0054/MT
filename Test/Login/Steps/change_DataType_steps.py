import time
from behave import given, when, then, step
from selenium.common import NoSuchElementException
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from PageObjects.change_DataType_path import *
from Utilities.log import logger
from PageObjects.data_ingestion_path import *
from Utilities.utils import *


@step("Wait for dataset to mark as ready to use")
def recent_dataset(context):
    time.sleep(5)
    logger.info("Waiting for dataset marked as ready to appear...")
    WebDriverWait(context.driver, 60).until(EC.presence_of_element_located((By.XPATH, dataset_marked_as_ready_use_successfully_path))
    )
    logger.info("Dataset marked as ready is visible. Moving to next step.")



@step("right click on dataset")
def right_click_on_dataset(context):
    time.sleep(3)
    logger.info("Right click on dataset")
    element = WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, click_on_dataset_path))
    )
    verify_element_visibility(context, click_on_dataset_path)
    time.sleep(2)  # short wait before interaction
    ActionChains(context.driver).context_click(element).perform()
    logger.info("Right clicked on dataset")


@step("user clicks on change datatype and select target variable")
def change_datatype_and_select_target_variable(context):
    logger.info("user clicks on change datatype and select target variable")
    time.sleep(3)
    # wait until element is clickable
    menu = WebDriverWait(context.driver, 30).until(
        EC.element_to_be_clickable((By.XPATH, change_datatype_and_select_target_variable_path))
    )
    verify_element_visibility(context, change_datatype_and_select_target_variable_path)
    time.sleep(2)

    # Use ActionChains to move to element and click
    actions = ActionChains(context.driver)
    actions.move_to_element(menu).click().perform()

    time.sleep(2)
    logger.info("user clicked on change datatype and select target variable")

@step("check sample data for value 0 or 1 if not found on that page then click next page then select that radio button")
def sample_data(context):
    logger.info("user check sample data for value 0 or 1")
    try:
        flag = True
        while flag:
            sample_data_row_with = context.driver.find_elements(By.XPATH, sample_data_containing_only_0_xpath)
            sample_data_row_with_0 = [i.text for i in sample_data_row_with]
            if "0" in sample_data_row_with_0:
                for sample_data in range(len(sample_data_row_with)):
                    logger.info(f"sample_data_row_with_0.text : {sample_data_row_with[sample_data].text}")
                    if 0 == int(sample_data_row_with[sample_data].text):
                        radio_buttons = context.driver.find_elements(By.XPATH, select_target_variable_rad_button)
                        radio_buttons[sample_data].click()
                        logger.info("Clicked on radio button for sample data row containing 0")
                        flag = False
            else:
                logger.info(f"Next Button")
                time.sleep(5)
                next_page_button = context.driver.find_element(By.XPATH, next_page_datatype_button)
                WebDriverWait(context.driver, 15).until(
                    EC.element_to_be_clickable((By.XPATH, next_page_datatype_button)))
                next_page_button.click()
                time.sleep(10)
    except:
        logger.error(f"No sample data row containing 0 found. clicking on next page button.")
        time.sleep(3)


@step("check if Changes saved successfully or not")
def Changes_saved_successfully(context):
    logger.info("checking if Changes saved successfully or not")
    logger.info("verifying for overall summary statistics operation started message")
    verify_element_visibility(context, changes_saved_successfully_msg)
    logger.info("verified for overall summary statistics operation started message")