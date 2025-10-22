import time
import re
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

from PageObjects.ME.Model_initiation_path import *
from Test.Login.FE.steps.Numerical_transformation_step import *
from Test.Login.Steps.global_steps import *
from behave import step


@step('click ME module')
def ME_module(context):
    logger.info(f"selecting ME module")
    verify_element_visibility(context, mt_path)
    click_on_element(context, XPATH, mt_path)
    logger.info(f"clicked on the ME module")
    
@step('Select Mi Operation')
def MI_Operation(context):
    logger.info(f"selecting MI Operation")
    verify_element_visibility(context, mi_path)
    click_on_element(context, XPATH, mi_path)
    logger.info(f"Selected  the MI Operation")
    
@step('Select classification Modeling Type')
def fe(context):
    logger.info("Selecting classification Modeling Type")
    dropdown = WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, modeling_type_path))
    )
    time.sleep(4)
    dropdown.click() 
    
    option = WebDriverWait(context.driver, 50).until(
        EC.visibility_of_element_located((By.XPATH, classification_path))
    )
    option.click()

    logger.info("Selected the classification Modeling Type")
    
    
@step('Select class Modeling Technique')
def fe(context):
    logger.info("Selecting Modeling Technique")
    click= WebDriverWait(context.driver, 50).until(EC.visibility_of_element_located((By.XPATH, modeling_technique_path)))
    click.click()
    options_to_select = ["Decision Tree Classifier","ExtraTrees Classifier (Gini)", "Logistic Regression Classifier", "Random Forest Classifier (Entropy)"]
    for option_text in options_to_select:
        option_element = WebDriverWait(context.driver, 50).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
        )
        option_element.click()
    logger.info("Selected the Modeling Technique")
    
@step('select target variable name')
def select_target_variable(context):
    target_variable = "Gender(BIGINT)"
    logger.info(f"Selecting target variable")

    # Wait for and open the dropdown
    WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, select_target_var))
    )
    verify_element_visibility(context, select_target_var)
    click_on_element_with_retry(context, XPATH, select_target_var)
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info(f"Selected target variable: {target_variable}")
    
    


logger = logging.getLogger(__name__)
@step('select Exog variable name')
def select_exog_variable(context):
    dropdown = WebDriverWait(context.driver, 60).until(
        EC.element_to_be_clickable((By.XPATH, select_exog_var)) )
    dropdown.click()
    options_to_select = ["Home_Owner (BIGINT)", "Loan_Amount (float)"]
    for option_text in options_to_select:
        option_element = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
        )
        option_element.click()
        logger.info(f"Selected Exog variables")
        
@step('select model metrics')
def select_model_metrics(context):
    
    logger.info(f"Selecting model metrics:")
    dropdown = WebDriverWait(context.driver, 50).until(EC.presence_of_element_located((By.XPATH, select_metric_path))
    )
    dropdown.click()
    options_to_select = ["Ks", "Confusion Matrix", "Specificity & Sensitivity", "PSI"]
    for option_text in options_to_select:
        option_element = WebDriverWait(context.driver, 50).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
        )
        option_element.click()
    logger.info(f"Selected metrics")
    
    
    
@step("Enter number of Thresholds")
def number_of_clusters(context):
    logger.info("Adding number of Thresholds")
    input_box = WebDriverWait(context.driver, 90).until(EC.visibility_of_element_located((By.XPATH, Threshold_path)))
    value = round(random.uniform(0, 1))
    input_box.clear()
    input_box.send_keys(str(value))
    time.sleep(3)
    logger.info(f"number of Thresholds: {value}")    
    

import time

@step("Select test dataset")
def test_dataset(context):
    dropdown = WebDriverWait(context.driver, 90).until(
            EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Select test dataset']"))
        )
    dropdown.click()
    time.sleep(5)
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()

@step("Click on Define Autosave for Classification model")
def define_autosave_for_all_models(context):
    # Click the Define Autosave button to open the popup
    define_btn = WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'DEFINE AUTOSAVE')]"))
    )
    define_btn.click()
    
    model_tabs = [
        "Decision Tree Classifier",
        "ExtraTrees Classifier (Gini)",
        "Logistic Regression Classifier",
        "Random Forest Classifier (Entropy)"
    ]

    for model_name in model_tabs:
        # Click the model tab
        tab = WebDriverWait(context.driver, 50).until(
            EC.element_to_be_clickable((By.XPATH, f"//button[text()='{model_name}']"))
        )
        tab.click()
        time.sleep(3)

        # Toggle Auto save ON
        toggle = WebDriverWait(context.driver, 90).until(
            EC.element_to_be_clickable((By.XPATH, "(//span[@class='MuiSwitch-root MuiSwitch-sizeMedium css-1q1bx0g'])[2]"))
        )
        actions = ActionChains(context.driver)
        actions.move_to_element(toggle).click().perform()

        # Sanitize model name: remove spaces and brackets
        clean_model_name = re.sub(r"[ ()]", "", model_name)

        # Fill Model name
        model_input = WebDriverWait(context.driver, 90).until(
            EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter model name']"))
        )
        model_input.clear()
        model_input.send_keys(clean_model_name)

        # Fill Description
        desc_input = WebDriverWait(context.driver, 90).until(
            EC.visibility_of_element_located((By.XPATH, "//textarea[@placeholder='Enter description']"))
        )
        desc_input.clear()
        desc_input.send_keys(f"This is the autosave for {model_name}")

        time.sleep(0.5)  # slight delay for UI updates

    # Optionally, click 'Close' button after all models
    Close_btn = WebDriverWait(context.driver, 50).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@title='Close']"))
    )
    Close_btn.click()

    
        
@step('Select Regression Modeling Type')
def fe(context):
    logger.info(f"selecting Regression Modeling Type")
    dropdown = WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, modeling_type_path))
    )
    time.sleep(4)
    dropdown.click() 
    
    option = WebDriverWait(context.driver, 50).until(
        EC.visibility_of_element_located((By.XPATH, regression_path))
    )
    option.click()
    logger.info(f"Selected the Regression Modeling Type")    

@step('Select Reg Modeling Technique')
def fe(context):
    logger.info("Selecting Regression Modeling Technique")
    click= WebDriverWait(context.driver, 50).until(EC.visibility_of_element_located((By.XPATH, modeling_technique_path)))
    click.click()
    options_to_select = ["OLS Regression", "XGB Regression", "Random Forest Regression"]
    for option_text in options_to_select:
        option_element = WebDriverWait(context.driver, 50).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
        )
        option_element.click()
    logger.info("Selected the Reg Modeling Technique")    
    
@step('select Reg target variable name')
def select_target_variable(context):
    target_variable = "Gender(BIGINT)"
    logger.info(f"Selecting target variable")

    # Wait for and open the dropdown
    WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, select_target_var))
    )
    verify_element_visibility(context, select_target_var)
    click_on_element_with_retry(context, XPATH, select_target_var)
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info(f"Selected target variable: {target_variable}")
    
    


logger = logging.getLogger(__name__)
@step('select Reg Exog variable name')
def select_exog_variable(context):
    dropdown = WebDriverWait(context.driver, 60).until(
        EC.element_to_be_clickable((By.XPATH, select_exog_var)) )
    dropdown.click()
    options_to_select = ["Home_Owner (BIGINT)", "Loan_Amount (float)"]
    for option_text in options_to_select:
        option_element = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
        )
        option_element.click()
        logger.info(f"Selected Exog variables")
        
@step('select Reg model metrics')
def select_model_metrics(context):
    
    logger.info(f"Selecting model metrics:")
    dropdown = WebDriverWait(context.driver, 50).until(EC.presence_of_element_located((By.XPATH, select_metric_path))
    )
    dropdown.click()
    options_to_select = ["CSI", "PSI", "Vif Test", "QQ Plot"]
    for option_text in options_to_select:
        option_element = WebDriverWait(context.driver, 50).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
        )
        option_element.click()
    logger.info(f"Selected metrics")
    

@step("Click on Define Autosave for Regression model")
def define_autosave_for_all_models(context):
    # Click the Define Autosave button to open the popup
    define_btn = WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'DEFINE AUTOSAVE')]"))
    )
    define_btn.click()
    
    model_tabs = ["OLS Regression", "XGB Regression", "Random Forest Regression"]

    for model_name in model_tabs:
        # Click the model tab
        tab = WebDriverWait(context.driver, 50).until(
            EC.element_to_be_clickable((By.XPATH, f"//button[text()='{model_name}']"))
        )
        tab.click()
        time.sleep(3)

        # Toggle Auto save ON
        toggle = WebDriverWait(context.driver, 90).until(
            EC.element_to_be_clickable((By.XPATH, "(//span[@class='MuiSwitch-root MuiSwitch-sizeMedium css-1q1bx0g'])[2]"))
        )
        actions = ActionChains(context.driver)
        actions.move_to_element(toggle).click().perform()

        # Sanitize model name: remove spaces and brackets
        clean_model_name = re.sub(r"[ ()]", "", model_name)

        # Fill Model name
        model_input = WebDriverWait(context.driver, 90).until(
            EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter model name']"))
        )
        model_input.clear()
        model_input.send_keys(clean_model_name)

        # Fill Description
        desc_input = WebDriverWait(context.driver, 90).until(
            EC.visibility_of_element_located((By.XPATH, "//textarea[@placeholder='Enter description']"))
        )
        desc_input.clear()
        desc_input.send_keys(f"This is the autosave for {model_name}")

        time.sleep(0.5)  # slight delay for UI updates

    # Optionally, click 'Close' button after all models
    Close_btn = WebDriverWait(context.driver, 50).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@title='Close']"))
    )
    Close_btn.click()


@step('Select Timeseris Modeling Type')
def fe(context):
    logger.info("Selecting Timeseries Modeling Type")
    dropdown = WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, modeling_type_path))
    )
    time.sleep(4)
    dropdown.click() 
    
    option = WebDriverWait(context.driver, 50).until(
        EC.visibility_of_element_located((By.XPATH, timeseries_path))
    )
    option.click()
    logger.info(f"Selected Timeseries Modeling Type")
    
@step('Select Times Modeling Technique')
def  Times_Modeling_Technique (context):
    logger.info("Selecting Timeseries Modeling Technique")
    click= WebDriverWait(context.driver, 50).until(EC.visibility_of_element_located((By.XPATH, modeling_technique_path)))
    click.click()
    options_to_select = ["ARIMA","ARIMAX", "ARDL", "Lasso Regression", "SARIMAX", "GLS Regression", "WLS Regression", "Quantile Regression", "GLSAR Regression", "VECM", "GEE", "GLM"]
    for option_text in options_to_select:
        option_element = WebDriverWait(context.driver, 50).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
        )
        option_element.click()
    logger.info("Selected the Timeseries Modeling Technique")    
    
@step('select Times target variable name')
def select_target_variable(context):
    # target_variable = "Income"
    logger.info(f"Selecting target variable")

    # Wait for and open the dropdown
    WebDriverWait(context.driver, 60).until(
        EC.presence_of_element_located((By.XPATH, select_target_var))
    )
    verify_element_visibility(context, select_target_var)
    click_on_element_with_retry(context, XPATH, select_target_var)
    ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info(f"Selected target variable")
    
@step('select multiple Target variable names')
def select_Multiple_target_variables(context):
    dropdown = WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, Multiple_target_variables))
    )
    dropdown.click()
    time.sleep(5)
    options_to_select = ["Age (BIGINT)","Income (BIGINT)"]
    for option_text in options_to_select:
        option_element = WebDriverWait(context.driver, 50).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
        )
        option_element.click()
        logger.info(f"Selected Target variable: {option_text}")

    logger.info("Successfully selected multiple Target variables")    


logger = logging.getLogger(__name__)
@step('select Times Exog variable name')
def select_exog_variable(context):
    dropdown = WebDriverWait(context.driver, 60).until(
        EC.element_to_be_clickable((By.XPATH, select_exog_var)) )
    dropdown.click()
    options_to_select = ["Home_Owner (BIGINT)", "Loan_Amount (float)"]
    for option_text in options_to_select:
        option_element = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
        )
        option_element.click()
        logger.info(f"Selected Exog variables")
        
@step('select Times model metrics')
def select_model_metrics(context):
    
    logger.info(f"Selecting model metrics:")
    dropdown = WebDriverWait(context.driver, 50).until(EC.presence_of_element_located((By.XPATH, select_metric_path))
    )
    dropdown.click()
    options_to_select = ["CSI", "PSI", "Vif Test", "QQ Plot"]
    for option_text in options_to_select:
        option_element = WebDriverWait(context.driver, 50).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
        )
        option_element.click()
    logger.info(f"Selected metrics")

@step('select Group variable name')
def select_group_variables(context):
    dropdown = WebDriverWait(context.driver, 60).until(
        EC.element_to_be_clickable((By.XPATH, select_group_var))
    )
    dropdown.click()

    options_to_select = ["Age (BIGINT)"]
    for option_text in options_to_select:
        option_element = WebDriverWait(context.driver, 50).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
        )
        option_element.click()
        logger.info(f"Selected Group variable: {option_text}")

    logger.info("Successfully selected Group variable")
    

@step("Click on Define Autosave for Timeseries model")
def define_autosave_for_all_models(context):
    # Click the Define Autosave button to open the popup
    define_btn = WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'DEFINE AUTOSAVE')]"))
    )
    define_btn.click()
    
    model_tabs = [
        "ARIMA","ARIMAX", "ARDL", "Lasso Regression", "SARIMAX", "GLS Regression", "WLS Regression", "Quantile Regression", "GLSAR Regression", "VECM", "GEE", "GLM"]

    for model_name in model_tabs:
        # Click the model tab
        tab = WebDriverWait(context.driver, 50).until(
            EC.element_to_be_clickable((By.XPATH, f"//button[text()='{model_name}']"))
        )
        tab.click()
        time.sleep(3)

        # Toggle Auto save ON
        toggle = WebDriverWait(context.driver, 90).until(
            EC.element_to_be_clickable((By.XPATH, "(//span[@class='MuiSwitch-root MuiSwitch-sizeMedium css-1q1bx0g'])[2]"))
        )
        actions = ActionChains(context.driver)
        actions.move_to_element(toggle).click().perform()

        # Sanitize model name: remove spaces and brackets
        clean_model_name = re.sub(r"[ ()]", "", model_name)

        # Fill Model name
        model_input = WebDriverWait(context.driver, 90).until(
            EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter model name']"))
        )
        model_input.clear()
        model_input.send_keys(clean_model_name)

        # Fill Description
        desc_input = WebDriverWait(context.driver, 90).until(
            EC.visibility_of_element_located((By.XPATH, "//textarea[@placeholder='Enter description']"))
        )
        desc_input.clear()
        desc_input.send_keys(f"This is the autosave for {model_name}")

        time.sleep(0.5)  # slight delay for UI updates

    # Optionally, click 'Close' button after all models
    Close_btn = WebDriverWait(context.driver, 50).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@title='Close']"))
    )
    Close_btn.click()

