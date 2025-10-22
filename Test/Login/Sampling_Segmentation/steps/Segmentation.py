import time
from behave import *


from selenium.common import NoSuchElementException
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Nimbus_UI_Automation.PageObjects.Segmentation import Clustering_button, Decision_tree_button, Segmentation_path
from Utilities.utils import *
import logging
from PageObjects.DM.data_preparation_path import *
from Utilities.log import logger
from Test.Login.Data_management.steps.data_preparation_steps import *

from PageObjects.Segmentation import *
import time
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
from PageObjects.FE.Numerical_transformation_path import *
from Test.Login.FE.steps.Numerical_transformation_step import *
from Test.Login.Steps.global_steps import *
from behave import step
import random


@step('select Segmentation')
def select_Sampling(context):
    logger.info("selecting Segmentation")
    verify_element_visibility(context, Segmentation_path)
    click_on_element_with_retry(context, XPATH, Segmentation_path)
    logger.info("selected Segmentation")
    
    
    
@step('select Clustering operation')
def select_Clustering(context):
    logger.info("selecting Clustering operation")
    WebDriverWait(context.driver, 90).until(
        EC.visibility_of_element_located((By.XPATH, Clustering_button)))
    verify_element_visibility(context, Clustering_button)
    click_on_element_with_retry(context, XPATH, Clustering_button)
    logger.info("selected Clustering operation")
    
@step('select technique and technique type')
def select_technique_and_type(context):
    logger.info("Selecting technique directly")

    # Click dropdown
    dropdown = WebDriverWait(context.driver, 30).until(
        EC.element_to_be_clickable((By.XPATH, technique_path))
    )
    time.sleep(3)
    dropdown.click()

    # Click the first option ("K-Means")
    first_option = WebDriverWait(context.driver, 30).until(
        EC.element_to_be_clickable((By.XPATH, "//span[normalize-space()='K-Means']"))
    )
    context.driver.execute_script("arguments[0].click();", first_option)

    logger.info("Technique selected successfully")
    
@step("Enter number of clusters")
def number_of_clusters(context):
    logger.info("Adding number of clusters")
    input_box = WebDriverWait(context.driver, 20).until(EC.visibility_of_element_located((By.XPATH, number_of_clusters_path)))
    value = round(random.uniform(2, 10))
    input_box.clear()
    input_box.send_keys(str(value))
    time.sleep(3)
    logger.info(f"number of clusters: {value}")
    
@step("Enter maximum iterations")
def add_lag_order(context):
    logger.info("Adding maximum iterations")
    input_box = WebDriverWait(context.driver, 20).until(EC.visibility_of_element_located((By.XPATH, maximum_iterations_path)))
    value = round(random.uniform(1, 500))
    input_box.clear()
    input_box.send_keys(str(value))
    time.sleep(3)
    logger.info(f"Added maximum iterations: {value}")
    
@step('select Decision tree operation')
def select_vDecision_tree(context):
    logger.info("selecting Decision tree operation")
    WebDriverWait(context.driver, 60).until(
        EC.visibility_of_element_located((By.XPATH, Decision_tree_button )))
    verify_element_visibility(context, Decision_tree_button)
    click_on_element_with_retry(context, XPATH, Decision_tree_button)
    logger.info("selected Decision tree operation")
    
@step('select tree type option')
def select_tree_type(context):
    logger.info("Selecting tree type option")

    # Wait for dropdown to be clickable
    dropdown = WebDriverWait(context.driver, 30).until(
        EC.element_to_be_clickable((By.XPATH, tree_type_dropdown_path))
    )
    time.sleep(3)  # small wait before clicking
    dropdown.click()

    # Wait for the first option in the list
    first_option = WebDriverWait(context.driver, 30).until(
        EC.element_to_be_clickable((By.XPATH, "//span[normalize-space()='Cart']"))  # Replace with actual option text
    )
    context.driver.execute_script("arguments[0].click();", first_option)

    logger.info("Tree type option selected successfully")

 
    
@step('select Rule Based operation')
def select_Rule_Based(context):
    logger.info("selecting Rule Based operation")
    WebDriverWait(context.driver, 60).until(
        EC.visibility_of_element_located((By.XPATH, Rule_Based_button)))
    verify_element_visibility(context, Rule_Based_button)
    click_on_element_with_retry(context, XPATH, Rule_Based_button)
    logger.info("selected Rule Based operation")  
    
    
@step("Enter number of segments")
def number_of_clusters(context):
    logger.info("Adding number of segments")
    input_box = WebDriverWait(context.driver, 90).until(EC.visibility_of_element_located((By.XPATH, number_of_segment_path)))
    value = round(random.uniform(2, 10))
    input_box.clear()
    input_box.send_keys(str(value))
    time.sleep(3)
    logger.info(f"number of segments: {value}")
    

@step('select rule type')
def select_rule_type(context):
    options = ['Dates Occurring', 'Specific Text', 'Cell Value']
    chosen = random.choice(options)

    logger.info(f"Selecting Rule Type: {chosen}")
    WebDriverWait(context.driver, 90).until(
        EC.presence_of_element_located((By.XPATH, rule_type_dropdown_xpath))
    )
    verify_element_visibility(context, rule_type_dropdown_xpath)
    click_on_element_with_retry(context, XPATH, rule_type_dropdown_xpath)
    verify_element_visibility(context, rule_type_list_xpath)

    elements = context.driver.find_elements(By.XPATH, rule_type_list_xpath)
    select_drop_down_element(context, chosen, elements)
    logger.info(f"Selected Rule Type: {chosen}")

@step('select Overlaping rule')
def select_Overlaping_rule(context):
    options = ['Intersection', 'Priority',  'Create Copy']
    chosen = random.choice(options)

    logger.info(f"Selecting Rule Application: {chosen}")
    WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, rule_application_dropdown_xpath))
    )
    verify_element_visibility(context, rule_application_dropdown_xpath)
    click_on_element_with_retry(context, XPATH, rule_application_dropdown_xpath)
    verify_element_visibility(context, rule_application_list_xpath)
    time.sleep(5)
    elements = context.driver.find_elements(By.XPATH, rule_application_list_xpath)
    select_drop_down_element(context, chosen, elements)
    logger.info(f"Selected Overlaping rule: {chosen}")
