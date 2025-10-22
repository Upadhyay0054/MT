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
from datetime import datetime, timedelta


@step('click on Back Testing')
def click_model_comparison_tab(context):
    logger.info("Clicking on 'Back Testing'")
    verify_element_visibility(context, back_testing_xpath)
    click_on_element(context, XPATH, back_testing_xpath)
    time.sleep(2)
    logger.info("Clicked 'Back Testing' tab successfully")

@step('click on Rank order operation')
def click_rank_order_operation(context):
    logger.info("Clicking on 'Rank order operation'")
    verify_element_visibility(context, rank_order_operation_path)
    click_on_element(context, XPATH, rank_order_operation_path)
    time.sleep(2)
    logger.info("Clicked 'Rank order operation' successfully")

@step('click on K fold operation')
def click_k_fold_operation(context):
    logger.info("Clicking on 'K fold operation'")
    verify_element_visibility(context, k_fold_operation_path)
    click_on_element(context, XPATH, k_fold_operation_path)
    time.sleep(2)
    logger.info("Clicked 'K fold operation' successfully")    

# @step('select a random fold count')
# def select_random_fold_count(context):
#     logger.info("Selecting a random fold count")
#     verify_element_visibility(context, fold_count_dropdown_path)
#     dropdown = context.driver.find_element(By.XPATH, fold_count_dropdown_path)
#     select = Select(dropdown)
#     options = [option.text for option in select.options if option.text.strip() and "select" not in option.text.lower()]
#     if not options:
#         raise Exception("No valid fold count options found in the dropdown.")
    
#     chosen_option = random.choice(options)
#     select.select_by_visible_text(chosen_option)
    
#     logger.info(f"Randomly selected fold count: {chosen_option}")

@step('select a random fold count from dropdown')
def select_random_test_case(context):
    logger.info("Selecting random fold count from dropdown")
    time.sleep(2)
    dropdown = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, fold_count_dropdown_path)))
    ActionChains(context.driver).click(dropdown).send_keys(Keys.ARROW_DOWN,Keys.ARROW_DOWN, Keys.ENTER).perform()



@step('select a random shuffle option')
def select_random_shuffle_option(context):
    logger.info("Selecting a random shuffle option")
    verify_element_visibility(context, shuffle_dropdown_path)
    
    dropdown = context.driver.find_element(By.XPATH, shuffle_dropdown_path)
    select = Select(dropdown)
    
    shuffle_choice = random.choice(["True", "False"])
    select.select_by_visible_text(shuffle_choice)
    
    logger.info(f"Randomly selected shuffle option: {shuffle_choice}")

@step('click on Back Testing operation')
def click_back_testing_operation(context):
    logger.info("Clicking on 'Back Testing operation'")
    verify_element_visibility(context, b_testing_xpath)
    click_on_element(context, XPATH, b_testing_xpath)
    logger.info("Clicked 'Back Testing operation' successfully")

@step('fill start pre downturn period with a random date')
def fill_start_pre_downturn(context):
    logger.info("Filling start pre downturn period")
    start_date = datetime.today() - timedelta(days=900)
    end_date = datetime.today() - timedelta(days=700)
    random_date = generate_random_date(start_date, end_date)

    context.driver.find_element(By.XPATH, "//input[@placeholder='Enter start pre downturn period']").send_keys(random_date.strftime('%Y-%m-%d'))
    logger.info(f"Start pre downturn period set to: {random_date.strftime('%Y-%m-%d')}")

@step('fill end pre downturn period with a random date after start pre period')
def fill_end_pre_downturn(context):
    logger.info("Filling end pre downturn period")
    start = datetime.today() - timedelta(days=890)
    end = start + timedelta(days=90)
    random_date = generate_random_date(start, end)

    context.driver.find_element(By.XPATH, "//input[@placeholder='Enter end pre downturn period']").send_keys(random_date.strftime('%Y-%m-%d'))
    logger.info(f"End pre downturn period set to: {random_date.strftime('%Y-%m-%d')}")

@step('fill start downturn period with a random date after end pre period')
def fill_start_downturn(context):
    logger.info("Filling start downturn period")
    start = datetime.today() - timedelta(days=790)
    end = start + timedelta(days=30)
    random_date = generate_random_date(start, end)

    context.driver.find_element(By.XPATH, "//input[@placeholder='Enter start downturn period']").send_keys(random_date.strftime('%Y-%m-%d'))
    logger.info(f"Start downturn period set to: {random_date.strftime('%Y-%m-%d')}")

@step('fill end downturn period with a random date after start downturn')
def fill_end_downturn(context):
    logger.info("Filling end downturn period")
    start = datetime.today() - timedelta(days=770)
    end = start + timedelta(days=90)
    random_date = generate_random_date(start, end)

    context.driver.find_element(By.XPATH, "//input[@placeholder='Enter end downturn period']").send_keys(random_date.strftime('%Y-%m-%d'))
    logger.info(f"End downturn period set to: {random_date.strftime('%Y-%m-%d')}")

@step('fill start post downturn period with a random date after end downturn')
def fill_start_post_downturn(context):
    logger.info("Filling start post downturn period")
    start = datetime.today() - timedelta(days=670)
    end = start + timedelta(days=30)
    random_date = generate_random_date(start, end)

    context.driver.find_element(By.XPATH, "//input[@placeholder='Enter start post downturn period']").send_keys(random_date.strftime('%Y-%m-%d'))
    logger.info(f"Start post downturn period set to: {random_date.strftime('%Y-%m-%d')}")

@step('fill end post downturn period with a random date after start post')
def fill_end_post_downturn(context):
    logger.info("Filling end post downturn period")
    start = datetime.today() - timedelta(days=650)
    end = start + timedelta(days=90)
    random_date = generate_random_date(start, end)

    context.driver.find_element(By.XPATH, "//input[@placeholder='Enter end post downturn period']").send_keys(random_date.strftime('%Y-%m-%d'))
    logger.info(f"End post downturn period set to: {random_date.strftime('%Y-%m-%d')}")
