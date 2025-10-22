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
from Test.Login.Steps.create_project_steps import *
from Test.Login.Steps.import_dataset_steps import *
from Test.Login.Steps.data_ingestion_steps import *
from Test.Login.Steps.login_steps import *
from Test.Login.Steps.global_steps import *
from PageObjects.global_path import *



# @step('click Data preparation and Adjustment')
# def Data_preparation(context):
#     logger.info("clicking data preparation and adjustment")
#     verify_element_visibility_with_retry(context, data_preparation_button)
#     click_on_element_with_retry(context, XPATH, data_preparation_button)
#     logger.info("clicked data preparation and adjustment")

@step('click on dataset dropdown button')
def dataset_dropdown(context):
    logger.info("clicking dataset dropdown button")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, dataset_dropdown_button)))
    verify_element_visibility(context, dataset_dropdown_button)
    
    click_on_element_with_retry(context, XPATH, dataset_dropdown_button)
    logger.info("clicked dataset dropdown button")


@step('select dataset')
def select_dataset(context):
    logger.info("selecting recent dataset")
    time.sleep(3)
    verify_element_visibility(context, latest_dataset_button)
    click_on_element_with_retry(context, XPATH, latest_dataset_button)
    logger.info("selected recent dataset")


@step('click operations dropdown button')
def operations_dropdown(context):
    logger.info("selecting operations dropdown button")
    WebDriverWait(context.driver, 120).until(EC.element_to_be_clickable((By.XPATH, operations_dropdown_button)))
    verify_element_visibility(context, operations_dropdown_button)
    time.sleep(6)
    click_on_element_with_retry(context, XPATH, operations_dropdown_button)
    logger.info("selected operations dropdown button")

# @step('select transpose operation')
# def transpose_operation(context):
#     logger.info("selecting transpose operation")
#     time.sleep(3)
#     verify_element_visibility(context, transpose_button)
#     click_on_element_with_retry(context, XPATH, transpose_button)
#     logger.info("selected transpose operation")


# # @step('select perform operation by')
# # def perform_operation_by(context):
# #     logger.info(f"Selecting perform operation by:")
# #     time.sleep(2)
# #     click_on_element(context, XPATH, perform_operation_by_dropdown)
# #     WebDriverWait(context.driver, 10).until(EC.element_to_be_clickable((By.XPATH, perform_operation_by_dropdown)))
# #     perform_operation_element = context.driver.find_elements(By.XPATH, perform_operation_by_list)
# #     select_drop_down_element(context, "Creating a new dataset", perform_operation_element)
# #     logger.info(f"Selected Creating a new dataset:")


# @step('provide new dataset')
# def provide_new_dataset(context):
#     logger.info("Providing new dataset:")
#     time.sleep(2)
#     random_dataset_name = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
#     dataset_name = "Dataset_" + random_dataset_name

#     dataset_input_element = context.driver.find_element(By.XPATH, dataset_input_xpath)
#     dataset_input_element.send_keys(dataset_name)
#     logger.info(f"Provided dataset name: {dataset_name}")


# @step('verify the operation is scheduled for execution')
# def operation_scheduled(context):
#     logger.info("verifying the operation is scheduled for execution successful or not")
#     verify_element_visibility(context, operation_scheduled_for_execution_msg)
#     logger.info("verified the operation is scheduled for execution successful or not")



# @step("click combine datasets")
# def combine_datasets(context):
#     logger.info("clicking on combine datasets")
#     time.sleep(3)
#     verify_element_visibility(context, combine_dataset_button)
#     click_on_element_with_retry(context, XPATH, combine_dataset_button)
#     logger.info("clicked on combine datasets")


# @step("select first dataset option")
# def first_dataset_option(context):
#     logger.info("selecting first dataset option")
#     time.sleep(3)
#     dropdown_element = WebDriverWait(context.driver, 60).until(EC.element_to_be_clickable((By.XPATH, first_dataset_dropdown)))
#     ActionChains(context.driver).click(dropdown_element).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
#     selected_text = dropdown_element.text
#     logger.info("selected first dataset option")
#     return selected_text


# @step('select second dataset option')
# def second_dataset(context):
#     logger.info("selecting second dataset option")
#     time.sleep(3)
#     dropdown_element_2 = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, second_dataset_dropdown)))
#     ActionChains(context.driver).click(dropdown_element_2).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
#     logger.info("selected second dataset option")


# @step('select first key variable type')
# def first_key_variable(context):
#     logger.info("selecting first key variable type")
#     time.sleep(3)
#     dropdown_element_3 = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, first_key_variable_type)))
#     ActionChains(context.driver).click(dropdown_element_3).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
#     logger.info("selected first key variable type")

# @step('select second key variable type')
# def second_key_variable(context):
#     logger.info("selecting second key variable type")
#     time.sleep(3)
#     dropdown_element_2 = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, second_key_variable_type)))
#     ActionChains(context.driver).click(dropdown_element_2).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
#     logger.info("selected second key variable type")


# @step('select join type')
# def join_type(context):
#     logger.info(f"Selecting full join:")
#     time.sleep(3)
#     click_on_element(context, XPATH, join_type_dropdown)
#     join_type_element = context.driver.find_elements(By.XPATH, join_type_list)
#     select_drop_down_element(context, "Full Join", join_type_element)
#     logger.info(f"Selected full join:")


# @step('provide resulting dataset name')
# def resulting_dataset(context):
#     logger.info(f"Providing random dataset name")
#     time.sleep(3)
#     verify_element_visibility(context, resulting_dataset_path)
#     prefix = "dataset_"
#     suffix = ''.join(random.choices(string.digits, k=4))
#     dataset_name = prefix + suffix
#     send_input_text(context, XPATH, resulting_dataset_path, dataset_name)
#     context.selected_text = dataset_name
#     element_check_assertion(dataset_name)
#     logger.info(f"Provided random dataset name")
#     return dataset_name


# @step("verify The operation is scheduled for execution or not")
# def scheduled_execution(context):
#     logger.info("verifying The operation is scheduled for execution or not")
#     verify_element_visibility(context, check_job_queue)


# @step('click append operation')
# def append_operation(context):
#     logger.info("clicking on append operation")
#     time.sleep(3)
#     verify_element_visibility(context, append_button_path)
#     click_on_element_with_retry(context, XPATH, append_button_path)
#     logger.info("clicked on append operation")


# @step('select dataset for append')
# def select_dataset_append(context):
#     logger.info("selecting first dataset option")
#     time.sleep(3)
#     dropdown_element = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, append_dataset_dropdown)))
#     ActionChains(context.driver).click(dropdown_element).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
#     logger.info("selected first dataset option")

# @step("verify append operation scheduled for execution or not")
# def verify_append_operation(context):
#     logger.info("verifying append operation scheduled for execution or not")
#     verify_element_visibility(context, append_sucessful_msg)
#     logger.info("verified append operation scheduled for execution or not")


# @step("verify dataset has access rows")
# def verify_access_Rows(context):
#     logger.info("verifying access row is visible")
#     verify_element_visibility(context, dataset_has_access_rows)
#     logger.info("verified access row is visible")