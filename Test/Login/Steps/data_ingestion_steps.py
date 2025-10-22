import time
from behave import *
from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from PageObjects.data_ingestion_path import *
from Utilities.log import logger
from Utilities.utils import *
from behave import given, when, then, step 
import logging
from behave import given, when, then, step
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

from PageObjects.data_ingestion_path import *
from Utilities.log import logger
from Utilities.utils import *
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from behave import *
import time
from behave import *
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Utilities.log import logger
from Utilities.utils import *


# # ---------------------------
# # Step 1: Click on the first dataset (first row)
# # ---------------------------
# @step('click on the first dataset')
# def click_on_first_dataset(context):
#     logger.info("Clicking on the first dataset (first row)")
    
#     # Wait for table to load
#     time.sleep(5)

#     try:
#         first_row = WebDriverWait(context.driver, 10).until(
#             EC.presence_of_element_located((By.XPATH, "(//table//tbody//tr)[1]"))
#         )
#         # Click the row (you can adjust if you want to click a specific cell)
#         first_row.click()
#         context.dataset_element = first_row
#         logger.info("First dataset row clicked successfully.")
#     except TimeoutException:
#         logger.error("First dataset row not found.")


# # ---------------------------
# # Step 2: Wait until status is completed
# # ---------------------------
# @step('wait until first dataset status is Pre-processing completed successfully')
# def wait_for_status_completed(context):
#     logger.info("Waiting for first dataset status to become 'Pre-processing completed successfully'")

#     max_retries = 20
#     retries = 0

#     while retries < max_retries:
#         try:
#             first_row = WebDriverWait(context.driver, 10).until(
#                 EC.presence_of_element_located((By.XPATH, "(//table//tbody//tr)[1]"))
#             )
#             # Look for the status cell inside the first row
#             status_cell = first_row.find_element(
#                 By.XPATH, ".//td[@title='Pre-processing completed successfully.']"
#             )
#             if status_cell.is_displayed():
#                 logger.info("First dataset pre-processing completed successfully.")
#                 context.dataset_element = first_row
#                 return
#         except NoSuchElementException:
#             logger.info("Status not yet completed. Retrying...")
#         except TimeoutException:
#             logger.info("First row not found. Retrying...")

#         # Click refresh if needed (replace `refresh_button_xpath` with actual XPath)
#         try:
#             refresh_button_element = WebDriverWait(context.driver, 5).until(
#                 EC.element_to_be_clickable((By.XPATH, "//button[@id='refresh']"))
#             )
#             refresh_button_element.click()
#             logger.info("Clicked refresh button")
#         except TimeoutException:
#             logger.info("No refresh button found, continuing...")

#         retries += 1
#         time.sleep(5)

#     logger.error("Maximum retries reached: First dataset did not complete.")


# # ---------------------------
# # Step 3: Right-click and mark ready
# # ---------------------------
# @step('right-click on first dataset and mark ready to use')
# def right_click_and_mark_ready(context):
#     logger.info("Right-clicking on first dataset and marking ready to use")

#     try:
#         first_row = context.dataset_element
#         ActionChains(context.driver).context_click(first_row).perform()
#         time.sleep(1)
#         ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
#         logger.info("Dataset marked as ready successfully.")
#     except Exception as e:
#         logger.error(f"Failed to right-click and mark dataset ready: {e}")


# # ---------------------------
# # Step 4: Click Yes in confirmation popup
# # ---------------------------
# @step('click Yes in the confirmation popup')
# def click_yes_popup(context):
#     logger.info("Clicking Yes in confirmation popup")
#     try:
#         verify_element_visibility(context, "//button[text()='Yes']")
#         click_on_element_with_retry(context, By.XPATH, "//button[text()='Yes']")
#         time.sleep(2)
#         logger.info("Clicked Yes in popup successfully.")
#     except Exception as e:
#         logger.error(f"Failed to click Yes in popup: {e}")


# # ---------------------------
# # Step 5: Verify dataset is ready
# # ---------------------------
# @step('verify first dataset is ready to use')
# def verify_dataset_ready(context):
#     logger.info("Verifying that first dataset is ready to use")
#     try:
#         first_row = context.dataset_element
#         ready_cell = first_row.find_element(By.XPATH, ".//td[@title='Ready to use']")
#         if ready_cell.is_displayed():
#             logger.info("First dataset is successfully marked as 'Ready to use'")
#         else:
#             logger.error("First dataset is not marked as 'Ready to use'")
#     except NoSuchElementException:
#         logger.error("Ready to use status not found for first dataset")

# @step("Click on Data Prepration & Adjustment")
# def click_on_data_prepration_adjustment(context):
#     logger.info("checking that the 'Data Prepration & Adjustment' sub-module is visible")
#     verify_element_visibility(context, Click_on_Data_Prepration_Adjustment_path)

#     element = WebDriverWait(context.driver, 30).until(
#         EC.element_to_be_clickable((By.XPATH, Click_on_Data_Prepration_Adjustment_path))
#     )
#     element.click()
#     logger.info("clicked and opened the 'Data Prepration & Adjustment' sub-module")

@step('click on recent dataset')
def recent_dataset(context):
    logger.info("user is waiting here")
    time.sleep(6)
    context.driver.implicitly_wait(5)
    logger.info("user waiting completed")

@step('reload until status changes to Pre-processing completed successfully')
def reload_until_status_changes(context):
    logger.info("checking the status of the process")

    max_retries = 10
    retries = 0

    while retries < max_retries:
        try:
            refresh_button_element = WebDriverWait(context.driver,10).until(EC.element_to_be_clickable((By.XPATH, refresh_button)))
            refresh_button_element.click()
            time.sleep(5)
            element_completed = WebDriverWait(context.driver,10).until(EC.visibility_of_element_located((By.XPATH, pre_processing_completed_status)))
            if element_completed.is_displayed():
                logger.info("pre-processing completed successfully")
                break
        except Exception as e:
            logger.info(f"The pre-processing status hasn't completed successfully.")
        finally:
            retries += 1
            time.sleep(5)
    else:
        logger.error("Maximum retries reached without completing pre-processing")


@step("right-clicks on the row containing Pre-processing completed successfully")
def right_clicks_on_the_row(context):
    logger.info("user right-clicks on the recent uploaded Dataset")
    verify_element_visibility(context, pre_processing_completed_status)
    element = context.driver.find_element(By.XPATH, pre_processing_completed_status)
    ActionChains(context.driver).context_click(element).perform()


@step("user clicks on Mark ready to use")
def Mark_ready_to_use(context):
    logger.info("user clicks on mark ready to use")
    verify_element_visibility(context, pre_processing_completed_status)
    markReadytouse= context.driver.find_element(By.XPATH, readytouse)
    markReadytouse.click()
    # ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()

@step("user clicks on Yes in the popup")
def clicks_Yes_popup(context):
    logger.info("user clicking on yes option")
    time.sleep(5)
    verify_element_visibility(context, popup_yes_button)
    click_on_element_with_retry(context, XPATH, popup_yes_button)
    logger.info("user clicked on yes option")

@step("dataset ready to use")
def dataset_ready_to_use(context):
    logger.info("user checking if the dataset is ready to use")
    time.sleep(5)
    verify_element_visibility(context, dataset_marked_as_ready_use_successfully_path)
    logger.info("user checked the dataset is ready to use")

@step("select time variable")
def select_time_variable(context):
    logger.info("User selects time variable")
    
    checkbox = WebDriverWait(context.driver, 20).until(
        EC.presence_of_element_located((By.XPATH, "(//tr[td[contains(text(),'Date')]]//input[@type='checkbox'])[1]"))
    )
    
    # Focus on the checkbox and send SPACE to check it
    actions = ActionChains(context.driver)
    actions.move_to_element(checkbox).click().perform()  # or .send_keys(Keys.SPACE)
    
    logger.info("Time variable selected successfully")
    
# @step("select time variable")
# def select_time_variable(context):
#     logger.info("Step started: Selecting time variable")
#     print(">>> Step started: Selecting time variable")

#     try:
#         print(">>> Waiting for checkbox with 'Date' row")
#         logger.info("Waiting for checkbox with 'Date' row")
#         checkbox = WebDriverWait(context.driver, 20).until(
#             EC.element_to_be_clickable((By.XPATH, "(//tr[td[contains(text(),'Date')]]//input[@type='checkbox'])[1]"))
#         )
#         print(">>> Checkbox located")
#         logger.info("Checkbox located")

#         print(">>> Clicking checkbox")
#         context.driver.execute_script("arguments[0].click();", checkbox)
#         logger.info("Time variable checkbox clicked")
#         print(">>> Checkbox clicked successfully")

#         print(">>> Waiting for Submit button")
#         logger.info("Waiting for Submit button")
#         submit_button = WebDriverWait(context.driver, 20).until(
#             EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Submit') or contains(text(),'Go')]"))
#         )
#         print(">>> Submit button located")
#         logger.info("Submit button located")

#         print(">>> Clicking Submit button")
#         submit_button.click()
#         logger.info("Submit button clicked")
#         print(">>> Submit button clicked successfully")

#     except Exception as e:
#         print(f"!!! ERROR: {e}")
#         logger.error(f"Step failed: {e}")
#         raise
    
# Switch back to main content if needed

   
    # Update XPath: Example to target 2nd column's checkbox
    # select_time_Variable = "//table//tr[4]//td[2]//input[@type='checkbox']"

    # checkbox = WebDriverWait(context.driver, 50).until(
    #     EC.element_to_be_clickable((By.XPATH, select_time_Variable))
    # )

    # # Scroll into view
    # context.driver.execute_script("arguments[0].scrollIntoView(true);", checkbox)
    # time.sleep(1)

    # try:
    #     checkbox.click()
    #     logger.info("Checkbox clicked with Selenium .click()")
    # except Exception as e:
    #     logger.warning(f"Normal click failed: {e}. Retrying with JavaScript.")
    #     context.driver.execute_script("arguments[0].click();", checkbox)

  


@step("select submit button")
def click_time_variable_submit_button(context):
    logger.info("user selecting time variable submit button")

    # wait until button iEs clickable
    button = WebDriverWait(context.driver, 30).until(
        EC.element_to_be_clickable((By.XPATH, time_variable_submit_button))
    )
    verify_element_visibility(context, time_variable_submit_button)
    time.sleep(5)

    # Use ActionChains to click
    ActionChains(context.driver).move_to_element(button).click().perform()
    logger.info("user selected time variable submit button")
