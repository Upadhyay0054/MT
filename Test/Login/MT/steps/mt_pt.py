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



@step('click performance-testing sub-module')
def click_performance_testing_sub_module(context):
    logger.info(f"clicking on performance-testing sub-module ")
    verify_element_visibility(context, performance_testing_path)
    click_on_element(context, XPATH, performance_testing_path)
    time.sleep(2)
    logger.info(f"Clicked on performance-testing sub-module ")
    time.sleep(2)

@step('select ongoing comparison')
def select_ongoing_comparison(context):
    logger.info(f"selecting ongoing comparison ")
    verify_element_visibility(context, ongoing_path)
    click_on_element(context, XPATH, ongoing_path)
    time.sleep(2)
    logger.info(f"selected ongoing comparison ")
    time.sleep(2)

##############################################################################################################

# ---------- Enter Bin Size ----------

@step('select classification plot operation')
def select_ongoing_comparison(context):
    logger.info(f"selecting classification plot operation ")
    time.sleep(2)
    verify_element_visibility(context, classification_plot_path)
    click_on_element(context, XPATH, classification_plot_path)
    time.sleep(2)
    logger.info(f"selected selection plot operation ")
    time.sleep(2)


@step('enter random bin size value')
def enter_bin_size(context):
    logger.info("Entering Bin Size value")
    verify_element_visibility(context, bin_input_xpath)
    bin_input = context.driver.find_element(By.XPATH, bin_input_xpath)
    random_bin = round(random.uniform(0.1, 0.5), 2)
    bin_input.clear()
    bin_input.send_keys(str(random_bin))

    logger.info(f"Bin size entered: {random_bin}")
    time.sleep(1)

# ---------- Enter Cutoff Prediction Probability ----------

@step('enter random cutoff prediction probability')
def enter_cutoff_probability(context):
    logger.info("Entering Cutoff Prediction Probability value")
    verify_element_visibility(context, cutoff_input_xpath)

    cutoff_input = context.driver.find_element(By.XPATH, cutoff_input_xpath)

    # Generate random float in range (0, 1)
    random_cutoff = round(random.uniform(0.1, 1.0), 2)
    cutoff_input.clear()
    cutoff_input.send_keys(str(random_cutoff))

    logger.info(f"Cutoff prediction probability entered: {random_cutoff}")
    time.sleep(1)

##########################################################################################################################

@step('select AUC/Lift Curves operation')
def select_ongoing_comparison(context):
    logger.info(f"selecting AUC/Lift Curves operation ")
    verify_element_visibility(context, auc_lift_curves_path)
    click_on_element(context, XPATH, auc_lift_curves_path)
    time.sleep(2)
    logger.info(f"selected selection plot operation ")
    time.sleep(2)



@step('enter random threshold value between 0 and 1')
def enter_random_threshold(context):
    logger.info("Entering random threshold value between 0 and 1")

    verify_element_visibility(context, threshold_input_xpath)

    threshold_input = context.driver.find_element(By.XPATH, threshold_input_xpath)
    random_threshold = round(random.uniform(0.0, 1.0), 2)

    threshold_input.clear()
    threshold_input.send_keys(str(random_threshold))

    logger.info(f"Threshold value entered: {random_threshold}")

    time.sleep(1)