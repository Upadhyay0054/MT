# import time
# from behave import given, when, Then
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
# from Test.Login.Data_management.steps.data_preparation_steps import *
# from Test.Login.Steps.create_project_steps import *
# from Test.Login.Steps.import_dataset_steps import *
# from Test.Login.Steps.data_ingestion_steps import *
# from Test.Login.Steps.change_DataType_steps import *
# from PageObjects.DM.append_operation_path import *
# from Test.Login.Steps.import_dataset_steps import *
# from behave import step

# @step(u'click append operation')
# def step_impl(context):
#     logger.info("clicking on append operation")
#     append_button = WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, append_button_path)))
#     append_button.click()
#     time.sleep(3)
#     logger.info("clicked on append operation")

# @step(u'Click on Dataset')
# def Click_on_Dataset(context):
#     logger.info("clicking on dataset")
#     dataset_button = WebDriverWait(context.driver, 30).until(
#         EC.element_to_be_clickable((By.XPATH, dataset_button_path)))
#     dataset_button.click()
#     time.sleep(3)
#     logger.info("clicked on dataset")

# @step(u'select dataset for append')
# def step_impl(context):
#     logger.info("selecting first dataset option")
#     dropdown_element = WebDriverWait(context.driver, 15).until(EC.element_to_be_clickable((By.XPATH, append_dataset_dropdown)))
#     ActionChains(context.driver).click(dropdown_element).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
#     time.sleep(3)
#     logger.info("selected first dataset option")


# @step(u'perform operation for append')
# def step_impl(context):
#     logger.info("selecting transpose operation")
#     click_on_element(context, XPATH, append_operation_dropdown)
#     WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, append_operation_dropdown_list)))
#     perform_operation_element = context.driver.find_elements(By.XPATH, append_operation_dropdown_list)
#     select_drop_down_element(context, "Overwriting the existing dataset", perform_operation_element)
#     logger.info("selected transpose operation")


# @Then(u'click append submit button')
# def step_impl(context):
#     logger.info("clicking on append submit button")
#     append_submit = WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, append_submit_button)))
#     append_submit.click()
#     logger.info("clicked on append submit button")
#     time.sleep(8)


# @Then("verify append operation scheduled for execution or not")
# def step_impl(context):
#     logger.info("verifying append operation scheduled for execution or not")
#     try:
#         element = context.driver.find_element(By.XPATH, append_sucessful_msg)
#         assert element.is_displayed(), "The operation for scheduled execution is unsuccessful"
#         logger.info("The operation is scheduled for execution.")
#     except NoSuchElementException as e:
#         logger.error(f"scheduled execution type error: {e} ")
#         assert False, "operation for scheduled execution not found or not displayed."
#     time.sleep(3)
