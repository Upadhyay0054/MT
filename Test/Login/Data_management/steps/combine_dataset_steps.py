# import time
# from behave import given, when, then
# from selenium.common import NoSuchElementException
# from selenium.webdriver import Keys
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from Utilities.utils import *
# import logging
# from PageObjects.DM.data_preparation_path import *
# from Utilities.log import logger
# from Test.Login.Steps.login_steps import *
# from Test.Login.Data_management.Steps.data_preparation_steps import *
# from Test.Login.Steps.create_project_steps import *
# from Test.Login.Steps.import_dataset_steps import *
# from Test.Login.Steps.data_ingestion_steps import *
# from Test.Login.Steps.change_DataType_steps import *
# from PageObjects.DM.combine_dataset_path import *


# @step("click combine datasets")
# def combine_datasets(context):
#     logger.info("clicking on combine datasets")
#     combine_button = WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, combine_dataset_button)))
#     combine_button.click()
#     time.sleep(4)
#     logger.info("clicked on combine datasets")


# @step("select first dataset option")
# def first_dataset_option(context):
#     logger.info("selecting first dataset option")
#     dropdown_element = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, first_dataset_dropdown)))
#     ActionChains(context.driver).click(dropdown_element).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
#     selected_text = dropdown_element.text
#     time.sleep(3)
#     logger.info("selected first dataset option")
#     return selected_text


# @step(u'select second dataset option')
# def second_dataset(context):
#     logger.info("selecting second dataset option")
#     dropdown_element_2 = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, second_dataset_dropdown)))
#     ActionChains(context.driver).click(dropdown_element_2).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
#     time.sleep(3)
#     logger.info("selected second dataset option")


# @step(u'select first key variable type')
# def first_key_variable(context):
#     logger.info("selecting first key variable type")
#     dropdown_element_2 = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, first_key_variable_type)))
#     ActionChains(context.driver).click(dropdown_element_2).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
#     time.sleep(3)
#     logger.info("selected first key variable type")

# @step(u'select second key variable type')
# def second_key_variable(context):
#     logger.info("selecting second key variable type")
#     dropdown_element_2 = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, second_key_variable_type)))
#     ActionChains(context.driver).click(dropdown_element_2).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
#     time.sleep(3)
#     logger.info("selected second key variable type")


# @step(u'select join type')
# def join_type(context):
#     logger.info(f"Selecting full join:")
#     click_on_element(context, XPATH, join_type_dropdown)
#     WebDriverWait(context.driver, 10).until(EC.element_to_be_clickable((By.XPATH, join_type_list)))
#     join_type = context.driver.find_elements(By.XPATH, join_type_list)
#     select_drop_down_element(context, "Full Join", join_type)
#     time.sleep(3)
#     logger.info(f"Selected full join:")


# @step(u'provide resulting dataset name')
# def resulting_dataset(context):
#     logger.info(f"Providing random resulting dataset name")
#     logger.info(f"Providing random project name")
#     prefix = "dataset_"
#     suffix = ''.join(random.choices(string.digits, k=4))
#     dataset_name = prefix + suffix
#     send_input_text(context, XPATH, resulting_dataset_path, dataset_name)
#     context.selected_text = dataset_name
#     element_check_assertion(dataset_name)
#     logger.info(f"Provided random dataset name")
#     time.sleep(3)
#     return dataset_name


# @step("click combine dataset submit button")
# def combine_dataset(context):
#     logger.info("clicking on submit button")
#     submit_button = WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, combine_dataset_submit_button)))
#     submit_button.click()
#     time.sleep(3)


# @step("verify The operation is scheduled for execution or not")
# def scheduled_execution(context):
#     logger.info("verifying The operation is scheduled for execution or not")
#     try:
#         element = context.driver.find_element(By.XPATH, check_job_queue)
#         assert element.is_displayed(), "operation execution unsuccessful"
#         logger.info("The operation is scheduled for execution. Please check the job queue for further updates")
#     except NoSuchElementException as e:
#         logger.error(f"operation execution type error: {e} ")
#         assert False, "scheduled job queue element not found or not displayed."
#     time.sleep(3)
