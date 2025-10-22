import logging
from multiprocessing import context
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
from Test.Login.Steps.global_steps import *
import random, string
from Test.Login.Steps.login_steps import *
from Test.Login.Data_management.steps.data_preparation_steps import *
from Test.Login.Steps.create_project_steps import *
from Test.Login.Steps.import_dataset_steps import *
from Test.Login.Steps.data_ingestion_steps import *
from Test.Login.Steps.change_DataType_steps import *
from PageObjects.EDA.statistical_test_path import *
from PageObjects.global_path import *




@step("select statistical test")
def statistical(context):
    logger.info("selecting statistical test")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, Statistical_Tests_path)))
    verify_element_visibility(context, Statistical_Tests_path)
    click_on_element_with_retry(context, XPATH, Statistical_Tests_path)
    logger.info("selected statistical test")


@step("select Non -Parameteric Test operation")
def select_Non_Parameteric_Test(context):
    logger.info("selecting  Non -Parameteric Test operation")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, Non_Parametric_Tests_path)))
    verify_element_visibility(context, Non_Parametric_Tests_path)
    click_on_element(context, XPATH, Non_Parametric_Tests_path)
    logger.info("selected  Non -Parameteric Test operation")

@step("select Test for normality operation")
def select_Test_for_normality_operation(context):
    logger.info("selecting Test for normality operation")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, Test_For_Normality_path)))
    verify_element_visibility(context, Test_For_Normality_path)
    time.sleep(5)
    click_on_element(context, XPATH, Test_For_Normality_path)
    logger.info("selected Test for normality operation")

@step("select Parameteric Test operation")
def select_Parameteric_Test(context):
    logger.info("selecting Parameteric Test operation")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, Parametric_Tests_path)))
    verify_element_visibility(context, Parametric_Tests_path)
    time.sleep(8)
    click_on_element(context, XPATH, Parametric_Tests_path)
    logger.info("selected Parameteric Test operation")

@step("select Homogenity of variances operation")
def select_Homogenity_of_variances_operation(context):
    logger.info("selecting Homogenity of variances operation")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, Homogeneity_Of_Variances_path)))
    verify_element_visibility(context, Homogeneity_Of_Variances_path)
    time.sleep(6)
    click_on_element(context, XPATH, Homogeneity_Of_Variances_path)
    logger.info("selected Homogenity of variances operation")

@step('select significance "{significance_level}"')
def significance_lvl(context, significance_level):
    logger.info(f"Selecting : {significance_level} for statistical test")
    if significance_level == '0 or 1':
        verify_element_visibility(context, significance_level_path)
        element3 = WebDriverWait(context.driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, significance_level_path)))
        ActionChains(context.driver).click(element3).send_keys(Keys.ARROW_UP, Keys.ENTER).perform()
    else:
        pass


@step('select num bin "{Enter_number_of_bins}"')
def num_bin(context, Enter_number_of_bins):
    logger.info(f"Selecting : {Enter_number_of_bins} for statistical test")
    if Enter_number_of_bins == '25':
        verify_element_visibility(context, Enter_number_of_bins_path)
    else:
        pass



@step("Add significance level")
def add_significance_level(context):
    logger.info("Adding significance level")

    # wait until the input box is visible
    input_box = WebDriverWait(context.driver, 20).until(
        EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter significance level value (0-1)']")))
    value = round(random.uniform(0, 1), 2)
    input_box.clear()
    input_box.send_keys(str(value))
    logger.info(f"Added significance level: {value}")


@step("select first categorical variable")
def select_first_continous_variable(context):
    logger.info("selecting first categorical variable")
    time.sleep(5) 
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, first_categorical_path)))
    verify_element_visibility(context, first_categorical_path)
    click_on_element(context, XPATH,first_categorical_path)
    logger.info("selected first categorical variable")


@step("select second categorical variable")
def select_second_categorical_variable(context):
    logger.info("selecting second categorical variable")

    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, second_categorical_path)))
    verify_element_visibility(context,second_categorical_path)
    time.sleep(5)
    click_on_element(context, XPATH, second_categorical_path)
    logger.info("selected second categorical variable")



@step(u'select var type "{variable_type}"')
def sel_empty_var(context,variable_type):
    pass


@step(u'select num bin ""')
def sel_empty_num(context):
    pass


@step(u'select significance ""')
def sel_empty_significance(context):
    pass


@step(u'select method ""')
def sel_empty_method(context):
    pass

