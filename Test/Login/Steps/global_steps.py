import random
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from behave import *
from Utilities.assertions import *
from configuration.driver_config import initialize_browser
from configuration.typical_config import *
from configuration.credentials import *
from Utilities.waits import *
from Utilities.utils import *
from selenium.webdriver import Keys
from PageObjects.global_path import *
from selenium.webdriver.common.action_chains import ActionChains
from behave import step
import logging
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException
# import send_keys_to_element

@step('click manual refresh')
def click_manual_refresh(context):
    logger.info("clicking manual refresh")
    verify_element_visibility(context, jobqueue_refresh_button_path)
    click_on_element_with_retry(context, XPATH, jobqueue_refresh_button_path)
    logger.info("clicked manual refresh")


@step('click submit button')
def click_global_submit(context):
    logger.info("clicking global submit button")
    
    try:
        time.sleep(5)
        verify_element_visibility(context, submit_button_path)
        click_on_element_with_retry(context, XPATH, submit_button_path)
        logger.info("clicked  global submit button")
        logger.info("submit button not visible")
    except Exception as e:
        logger.error(f"Error occurred while Clicking submit: {str(e)}")
    



@step('click save button')
def click_save(context):
    logger.info("clicking save button")
    verify_element_visibility(context, save_button_path)
    time.sleep(5)
    click_on_element_with_retry(context, XPATH, save_button_path)
    logger.info("clicked save button")


@step('close job queue window')
def close_job_queue_window(context):
    logger.info("closing job queue window")
    verify_element_visibility(context, jobqueue_close_window_path)
    click_on_element_with_retry(context, XPATH, jobqueue_close_window_path)
    logger.info("closed job queue window")


@step('click refresh button until the progress reaches 100 percent')
def click_refresh_button(context):
    logger.info("checking the status of the process")
    verify_element_visibility(context, jobqueue_refresh_button_path)
    max_retries = 10
    retries = 0

    while retries < max_retries:
        try:
            refresh_button_element = WebDriverWait(context.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, jobqueue_refresh_button_path)))
            refresh_button_element.click()

            element_completed = WebDriverWait(context.driver, 10).until(
                EC.visibility_of_element_located((By.XPATH, progressbar_path)))
            if element_completed.is_displayed():
                logger.info("The progress reached 100 percent successfully.")
                break
        except Exception as e:
            logger.info(f"The progress didn't reach 100 percent.")
        finally:
            retries += 1
            time.sleep(5)
    else:
        logger.error("Maximum retries reached without progress reaches 100 percent")

    logger.info("checked the status of the process")


@step('select recent operation tab')
def select_recent_operation(context):
    logger.info("clicking on recent operation tab")
    verify_element_visibility(context, recent_operations_path)
    click_on_element_with_retry(context, XPATH, recent_operations_path)
    logger.info("clicked on recent operation tab")


@step('navigate to the Job queue')
def Job_queue(context):
    logger.info("clicking on Job queue")
    time.sleep(3)
    WebDriverWait(context.driver, 30).until(EC.element_to_be_clickable((By.XPATH, job_queue_button_path)))
    click_on_element_with_retry(context, XPATH, job_queue_button_path)
    logger.info("clicked on Job queue")


@step('verify for operation started message')
def summary_statistics_operation(context):
    logger.info("verifying for operation started message")
    verify_element_visibility(context, operation_started_path)
    logger.info("verified for operation started message")


@step('click reset button')
def click_reset_button(context):
    logger.info("clicking reset button")
    verify_element_visibility(context, reset_button_path)
    click_on_element_with_retry(context, XPATH, reset_button_path)
    logger.info("clicked reset button")


@step('verify operation tab')
def verify_operation(context):
    logger.info("verifying operation tab")
    verify_element_visibility(context, operation_tab)
    logger.info("verified operation tab")


@step('select variable')
def variable_option(context):
    logger.info("Selecting 3rd variable option")
    time.sleep(2)

    # Wait for dropdown and click it
    variable_element = WebDriverWait(context.driver, 30).until(
        EC.element_to_be_clickable((By.XPATH, select_var))
    )
    variable_element.click()
    time.sleep(2)

    # Wait for dropdown options to appear
    options = WebDriverWait(context.driver, 30).until(
        EC.presence_of_all_elements_located((By.XPATH, "//ul[@role='listbox']/li"))
    )

    # Click the 3rd option (index 2, since list starts at 0)
    context.driver.execute_script("arguments[0].click();", options[2])
    variable_element.click()

    logger.info("3rd variable option selected successfully")
    
@step('select Target variable')
def variable_option(context):
    logger.info("selecting Target  variable option")
    variable_element = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, Target_path)))
    time.sleep(3)
    variable_element.click()
    time.sleep(4)
    ActionChains(context.driver).click(variable_element).send_keys(Keys.ARROW_DOWN,Keys.ARROW_DOWN,Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("selected Target variable option")
    time.sleep(2)


@step('select categorical variables')
def categorical_variable(context):
    logger.info("selecting categorical variable")
    variable_element = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, select_cat_var)))
    verify_element_visibility(context, select_cat_var)
    time.sleep(3)
    ActionChains(context.driver).click(variable_element).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("selected categorical variable")


@step('select operation "{operation}"')
def sel_operation(context, operation):
    logger.info(f'selecting {operation}')
    time.sleep(3)
    try:
        operation_mapping = {
            "Univariate": Univariate_path,
            "Bivariate": Bivariate_path,
            "Multivariate": Multivariate_path,

            "Non-Parametric Tests": Non_Parametric_Tests_path,
            "Test For Normality": Test_For_Normality_path,
            "Parametric Tests": Parametric_Tests_path,
            "Homogeneity Of Variances": Homogeneity_Of_Variances_path
        }
        if operation in operation_mapping:
            operation_path = operation_mapping[operation]
            verify_element_visibility(context, operation_path)
            click_on_element(context, XPATH, operation_path)
        else:
            raise ValueError("Invalid operation provided.")
        logger.info(f'selected {operation}')
    except Exception as e:
            logger.error(f"Error occurred while Selecting operation: {operation}: {str(e)}")

# @step('select method "{method}"')
# def sel_method(context, method):
#     logger.info(f"Selecting method: {method}")
#     time.sleep(5)
#     try:
#         verify_element_visibility_with_retry(context, method_path)
#         click_on_element_with_retry(context, XPATH, method_path)
#         time.sleep(2)
#         verify_element_visibility_with_retry(context, method_list_path)
#         time.sleep(2)
#         method_elements = {
#             'Histogram': 'Histogram',
#             'Density': 'Density',
#             'Count': 'Count',
#             'Pareto': 'Pareto',
#             'Distribution Fitting Histogram': 'Distribution Fitting Histogram',
#             'Box Plot': 'Box Plot',
#             'Joint Distribution': 'Joint Distribution',
#             'Continuous Heat Map': 'Continuous Heat Map',
#             'Categorical Heat Map': 'Categorical Heat Map',
#             'Co-Relation Heat Map': 'Co-Relation Heat Map',
#             '3D Scatter Plot': '3D Scatter Plot',

#             'Chi-Square Test': 'Chi-Square Test',
#             'Anderson-Darling Test': 'Anderson-Darling Test',
#             "D'Agostino's K-squared test": "D'Agostino's K-squared test",
#             'Q-Q Plot': 'Q-Q Plot',
#             'Shapiro Wilk': 'Shapiro Wilk',

#             'Hierarchical': 'Hierarchical',
#             'K-means': 'K-means',

#         }

#         if method in method_elements:
#             element = context.driver.find_elements(By.XPATH, method_list_path)
#             select_drop_down_element(context, method_elements[method], element)
#             logger.info(f"Selected method: {method}")
#         else:
#             logger.info("Invalid method")
#     except Exception as e:
#             logger.error(f"Error occurred while Selecting method: {method}: {str(e)}")



    
@step(u'select the var type {variable_type}') 
def sel_var_type(context, variable_type):
    logger.info(f"Selecting variable_type: {variable_type} variable")
    time.sleep(5)
    try:
        variable_paths = {
            'continuous': continuous_var_path,
            'categorical': categorical_var_path,
            'first_continuous_var': first_continuous_var_path,
            'first_categorical_var': first_categorical_var_path,
            'continuous_variables': continuous_variables_path
        }
        if variable_type in variable_paths:
            path = variable_paths[variable_type]
            verify_element_visibility(context, path)
            element2 = WebDriverWait(context.driver, 60).until(
                EC.element_to_be_clickable((By.XPATH, path)))
            if variable_type == 'continuous_variables':
                ActionChains(context.driver).click(element2).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER,
                                                                       Keys.ARROW_DOWN, Keys.ENTER).perform()
                logger.info(f"Selected variable_type: {variable_type} variable")
            else:
                ActionChains(context.driver).click(element2).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN,
                                                                       Keys.ENTER).perform()
                logger.info(f"Selected variable_type: {variable_type} variable")
        else:
            pass
    except Exception as e:
        logger.info(f"error occurred while selecting variable type '{variable_type}': {str(e)}")


@step('select first var type "{first_variable_type}"')
def first_variable_type_va(context, first_variable_type):
    logger.info(f"Selecting first var type : {first_variable_type}")
    time.sleep(4)
    try:
        variable_paths = {
            'continuous': continuous_var_path,
            'categorical': categorical_var_path,
            'second_continuous_var': second_continuous_var_path,
            'second_categorical_var': second_categorical_var_path,
            'first_categorical_var': first_categorical_var_path
        }
        if first_variable_type in variable_paths:
            path = variable_paths[first_variable_type]
            verify_element_visibility(context, path)
            element_va = WebDriverWait(context.driver, 60).until(
                EC.element_to_be_clickable((By.XPATH, path)))
            ActionChains(context.driver).click(element_va).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
            logger.info(f"Selected first var type : {first_variable_type}")
        else:
            pass
    except Exception as e:
        logger.info(f"error occurred while selecting {first_variable_type}: {str(e)}")


@step('select sec var type "{second_variable_type}"')
def second_variable_type_va(context, second_variable_type):
    logger.info(f"Selecting sec var type : {second_variable_type}")
    time.sleep(4)
    try:
        variable_paths = {
            'third_continuous_var': third_continuous_var_path,
            'first_categorical_var': first_categorical_var_path,
            'second_continuous_var': second_continuous_var_path,
            'second_categorical_var': second_categorical_var_path
        }
        if second_variable_type in variable_paths:
            path = variable_paths[second_variable_type]
            verify_element_visibility(context, path)
            element_st = WebDriverWait(context.driver, 60).until(
                EC.element_to_be_clickable((By.XPATH, path)))
            ActionChains(context.driver).click(element_st).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
            logger.info(f"Selected sec var type: {second_variable_type}")
        else:
            pass
    except Exception as e:
        logger.info(f"error occurred while selecting: {second_variable_type}: {str(e)}")


@step(u'select third var type "{third_variable_type}"')
def third_variable_type_va(context, third_variable_type):
    logger.info(f"Selecting third var type : {third_variable_type} for variable analysis")
    time.sleep(4)
    try:
        if third_variable_type == 'colour_var':
            verify_element_visibility(context, color_var_path)
            element2 = WebDriverWait(context.driver, 15).until(
                EC.element_to_be_clickable((By.XPATH, color_var_path)))
            ActionChains(context.driver).click(element2).send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ENTER).perform()
            logger.info(f"Selected third var type : {third_variable_type}")
        else:
            pass
    except Exception as e:
        logger.info(f"error occurred while selecting: {third_variable_type}: {str(e)}")


@step('click proceed button')
def click_global_proceed(context):
    logger.info("clicking global proceed button")
    time.sleep(3)
    try:
        verify_element_visibility(context, proceed_button_path)
        click_on_element_with_retry(context, XPATH, proceed_button_path)
        logger.info("clicked global proceed button")
        # logger.error("proceed button not visible")
    except Exception as e:
        logger.error(f"Error occurred while Clicking proceed: {str(e)}")
    
    

@step('click on view result')
def view_result(context):
    logger.info("clicking global view result")
    time.sleep(2)
    # Locating recent operation area element
    recent_operation = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, recent_operations_path)))
    # Hovering over the description area element
    ActionChains(context.driver).move_to_element(recent_operation).perform()
    view_result = WebDriverWait(context.driver, 60).until(EC.visibility_of_element_located((By.XPATH, view_result_path)))
    view_result.click()
    time.sleep(3)
    

@step('select "{target_variable}" variable')
def target_var1(context, target_variable):
    logger.info(f"selecting {target_variable} variable")
    time.sleep(5)
    try:
        # verify_element_visibility((By.XPATH, target_variable_path))
        # variable_element = verify_element_visibility(By.XPATH, target_variable_path)
        # verify_element_visibility(context, target_variable_path)
        time.sleep(3)
        variable_element = WebDriverWait(context.driver, 180).until(EC.visibility_of_element_located((By.XPATH, target_variable_path)))
        ActionChains(context.driver).click(variable_element).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
        logger.info(f"selected {target_variable} variable")
    except Exception as e:
        logger.info(f"error occurred while selecting: {target_variable}: {str(e)}") 


@step('click "{displayed_by}" apropriate button')
def click_app_button(context, displayed_by):
    logger.info("clicking global submit button")
    time.sleep(3)
    try:
        button_mapping = {
            "Submit" : submit_button_path,
            "Proceed": proceed_button_path
        }
        if displayed_by in button_mapping:
            button_path = button_mapping[displayed_by]
            verify_element_visibility(context, button_path)
            click_on_element(context, XPATH, button_path)
            time.sleep(2)
        else:
            raise ValueError("Invalid operation provided.")
        logger.info(f'selected {displayed_by}')
    except Exception as e:
            logger.error(f"Error occurred while Clicking submit: {str(e)}")

@step('click "{displayed_at}" displayed button')
def click_app_button(context, displayed_at):
    logger.info("clicking global submit button")
    time.sleep(3)
    try:
        button_mapping = {
            "Proceed": proceed_button_path,
            "Submit" : submit_button_path
        }
        if displayed_at in button_mapping:
            button_path = button_mapping[displayed_at]
            verify_element_visibility(context, button_path)
            click_on_element(context, XPATH, button_path)
        else:
            raise ValueError("Invalid button provided.")
        logger.info(f'selected {displayed_at}')
    except Exception as e:
            logger.error(f"Error occurred while Clicking submit: {str(e)}")
            
            

@step("select categorical variable")
def select_categorical_variable(context):
    logger.info("selecting categorical variable")
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, select_categorical_variable_path)))
    verify_element_visibility(context, select_categorical_variable_path)
    time.sleep(3)
    click_on_element(context, XPATH, select_categorical_variable_path)
    logger.info("selected categorical variable")
    
@step("Select categorical variable options")
def select_categorical_variable_options(context):
    options = context.driver.find_elements(By.XPATH, "//ul[@class='MuiAutocomplete-listbox css-1hd7akc']")

    total = len(options)
    if total == 0:
        raise Exception("No options found in dropdown")

    times = random.randint(1, total)

    actions = ActionChains(context.driver)
    for _ in range(times):
        actions.send_keys(Keys.ARROW_DOWN, Keys.ARROW_DOWN, Keys.ARROW_DOWN)
    actions.send_keys(Keys.ENTER)
    actions.perform()
    
    
# @step("Select Time Variable")
# def time_variable(context):
#     logger.info("Selecting time variable")
#     time.sleep(5)

#     dropdown = WebDriverWait(context.driver, 30).until(
#         EC.element_to_be_clickable((By.XPATH, time_variable_path))
#     )
#     dropdown.click()
#     print("dropdownclicked")
#     logger.info("Time variable dropdown clicked")
#     time.sleep(5)
#     # Example: skip "Select all" and move down to the desired option
#     ActionChains(context.driver).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()

#     logger.info("Time variable option selected")
    
@step('select continuous variable option')
def continuous_variable_option(context):
    logger.info("Selecting 3rd continuous variable option")
    time.sleep(2)

    # Wait for dropdown and click it
    dropdown = WebDriverWait(context.driver, 30).until(
        EC.element_to_be_clickable((By.XPATH, continuous_variables_path))
    )
    dropdown.click()
    time.sleep(2)

    # Wait for dropdown options to appear
    options = WebDriverWait(context.driver, 30).until(
        EC.presence_of_all_elements_located((By.XPATH, "//ul[@role='listbox']/li"))
    )

    # Click the 3rd option (index 2, since list starts at 0)
    context.driver.execute_script("arguments[0].click();", options[2])
    dropdown.click()
    logger.info("3rd option selected successfully")

@step('select random model from given options')
def select_random_option(context):
    # Wait for dropdown and click to open
    dropdown = WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, select_model))
    )
    time.sleep(2)
    dropdown.click()
    options = WebDriverWait(context.driver, 90).until(
        EC.presence_of_all_elements_located(
            (By.XPATH, "//div[@class='MuiPopper-root MuiAutocomplete-popper css-d6bniv']")
        )
    )
    time.sleep(2)
    chosen_option = random.choice(options)
    context.driver.execute_script("arguments[0].scrollIntoView(true);", chosen_option)
    time.sleep(2)
    chosen_option.click()

    logger.info(f"Selected random option")

# @step('select different model from given options')
# def select_random_option(context):
    # # 1. Open the dropdown
    # dropdown_xpath = "//input[@placeholder='Select different models']"
    # dropdown = WebDriverWait(context.driver, 20).until(
    #     EC.element_to_be_clickable((By.XPATH, dropdown_xpath))
    # )
    # context.driver.execute_script("arguments[0].scrollIntoView(true);", dropdown)
    # dropdown.click()

    # # 2. Wait for the dropdown listbox <ul> to appear
    # WebDriverWait(context.driver, 10).until(
    #     EC.presence_of_element_located((By.XPATH, "//ul[contains(@class, 'MuiAutocomplete-listbox')]"))
    # )
    # time.sleep(2)

    # # 3. Now fetch all model options
    # options_xpath = "//ul[contains(@class, 'MuiAutocomplete-listbox')]/li"
    # options = WebDriverWait(context.driver, 20).until(
    #     EC.presence_of_all_elements_located((By.XPATH, options_xpath))
    # )

    # if len(options) < 2:
    #     raise Exception(f"Not enough options to select two different models. Found: {len(options)}")

    # print("Found options:")
    # for opt in options:
    #     print(opt.text.strip())

    # selected_options = random.sample(options, 2)

    # # 4. Click each selected model
    # for i, option in enumerate(selected_options, 1):
    #     context.driver.execute_script("arguments[0].scrollIntoView(true);", option)
    #     time.sleep(0.3)
    #     context.driver.execute_script("arguments[0].click();", option)
    #     print(f"✅ Selected model {i}: {option.text.strip()}")
    #     time.sleep(2)


    # # Open the dropdown
    # dropdown = WebDriverWait(context.driver, 90).until(
    #     EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Select different models']"))
    # )
    # dropdown.click()
    # time.sleep(1)

    # # Wait for the dropdown container and get all <li> options inside it
    # container = WebDriverWait(context.driver, 90).until(
    #     EC.presence_of_element_located(
    #         (By.XPATH, "//div[@class='MuiPopper-root MuiAutocomplete-popper css-d6bniv']")
    #     )
    # )
    # options = container.find_elements(By.TAG_NAME, "li")

    # # Pick 2 random options
    # selected = random.sample(options, 2)

    # for option in selected:
    #     context.driver.execute_script("arguments[0].scrollIntoView(true);", option)
    #     time.sleep(1)
    #     option.click()
    #     time.sleep(1)
    #     dropdown.click()  # Reopen dropdown after first click

# @step('select different model from given options')
# def select_random_option(context):
#     import random
#     from selenium.webdriver.common.by import By
#     from selenium.webdriver.support.ui import WebDriverWait
#     from selenium.webdriver.support import expected_conditions as EC
#     import time

#     # Open the dropdown
#     dropdown = WebDriverWait(context.driver, 90).until(
#         EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Select different models']"))
#     )
#     time.sleep(5)
#     dropdown.click()
    

#     # Wait for the dropdown container and get all <li> options inside it
#     container = WebDriverWait(context.driver, 90).until(
#         EC.presence_of_element_located(
#             (By.XPATH, "//div[@class='MuiPopper-root MuiAutocomplete-popper css-d6bniv']"))
#     )
#     options = container.find_elements(By.TAG_NAME, "li")

#     if len(options) < 2:
#         raise ValueError(f"Not enough options to select from. Found only {len(options)} option(s).")

#     # Pick 2 random options
#     selected = random.sample(options, 2)

#     for option in selected:
#         context.driver.execute_script("arguments[0].scrollIntoView(true);", option)
#         time.sleep(5)
#         option.click()
#         time.sleep(5)
#         dropdown.click()  # Reopen dropdown after first click


@step('select different model from given options')
def select_random_option(context):
    # Open the dropdown
    dropdown = WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Select different models']"))
    )
    dropdown.click()
    time.sleep(5)

    # Wait for <li> options to load (up to 10 seconds)
    try:
        options = WebDriverWait(context.driver, 10).until(
            lambda driver: container_options(driver)
        )
    except Exception:
        raise ValueError("Dropdown options did not load within timeout.")

    if len(options) < 2:
        raise ValueError(f"Not enough options to select from. Found only {len(options)} option(s).")

    selected = random.sample(options, 2)

    for option in selected:
        context.driver.execute_script("arguments[0].scrollIntoView(true);", option)
        time.sleep(5)
        option.click()
        time.sleep(5)
        dropdown.click()  # Reopen dropdown after first click


def container_options(driver):
    container = driver.find_element(By.XPATH, "//div[@class='MuiPopper-root MuiAutocomplete-popper css-d6bniv']")
    options = container.find_elements(By.TAG_NAME, "li")
    return options if len(options) >= 1 else False


@step('select any test case from dropdown')
def select_random_test_case(context):
    logger.info("Selecting random test case from dropdown")

    # verify_element_visibility(context, testcase_dropdown_xpath)
    # click_on_element(context, XPATH, testcase_dropdown_xpath)
    time.sleep(2)
    dropdown = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, testcase_dropdown_xpath)))
    ActionChains(context.driver).click(dropdown).send_keys(Keys.ARROW_DOWN,Keys.ARROW_DOWN, Keys.ENTER).perform()

    # options = context.driver.find_elements(By.XPATH, testcase_option_xpath)
    # assert options, "No test case options found!"

    # random_option = random.choice(options)
    # logger.info(f"Random Test Case Selected: {random_option.text}")
    # random_option.click()
    time.sleep(2)

# @step('select target variable name')
# def select_exog_variable(context):
#     dropdown = WebDriverWait(context.driver, 60).until(
#         EC.element_to_be_clickable((By.XPATH, target_dropdown_path)) )
#     dropdown.click()
#     options_to_select = ["Gender (BIGINT)"]
#     for option_text in options_to_select:
#         option_element = WebDriverWait(context.driver, 10).until(
#             EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
#         )
#         option_element.click()
#         logger.info(f"Selected target variable: {option_text}")

@step('select target variable name')
def select_exog_variable(context):
    dropdown = WebDriverWait(context.driver, 60).until(
        EC.element_to_be_clickable((By.XPATH, target_dropdown_path))
    )

    # Scroll to the dropdown in case it's out of view
    context.driver.execute_script("arguments[0].scrollIntoView(true);", dropdown)
    time.sleep(0.5)  # Give time for UI animation

    try:
        dropdown.click()
    except ElementClickInterceptedException:
        # Use JS click if normal click fails
        context.driver.execute_script("arguments[0].click();", dropdown)

    # Now select the option
    options_to_select = ["Gender (BIGINT)"]
    for option_text in options_to_select:
        option_element = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[text()='{option_text}']"))
        )
        option_element.click()
        logger.info(f"Selected target variable: {option_text}")


@step('select any monitoring dataset from dropdown')
def select_random_monitoring_dataset(context):
    logger.info("Selecting random monitoring dataset from dropdown")

    # verify_element_visibility(context, dataset_dropdown_xpath)
    # click_on_element(context, XPATH, dataset_dropdown_xpath)
    time.sleep(2)
    dropdown = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, dataset_dropdown_xpath)))
    ActionChains(context.driver).click(dropdown).send_keys(Keys.ARROW_DOWN,Keys.ARROW_DOWN, Keys.ENTER).perform()
    time.sleep(2)
    close_dropdown = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, "//button[@title='Close']")))
    close_dropdown.click()
    logger.info("Random monitoring dataset clicked successfully")

@step('enter min score')
def enter_min_score(context):
    logger.info("Entering min score")
    element = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, min_score_xpath))
    )
    element.clear()
    element.send_keys("100")
    logger.info("Min score entered")
    time.sleep(1)

@step('enter max score')
def enter_max_score(context):
    logger.info("Entering max score")
    element = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, max_score_xpath))
    )
    element.clear()
    element.send_keys("900")
    logger.info("Max score entered")
    time.sleep(1)

@step('Enter number between max and min score')
def enter_base_score(context):
    logger.info("Entering number between max and min score")
    element = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, base_score_xpath))
    )
    element.clear()
    element.send_keys("500")
    logger.info("Base score entered")
    time.sleep(2)

@step('enter old pod')
def enter_old_pdo(context):
    logger.info("Entering Old PDO")
    element = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, old_pdo_xpath))
    )
    time.sleep(5)
    value = round(random.uniform(1, 100))
    element.clear()
    element.send_keys(str(value))
    time.sleep(3)

@step('enter new pod')
def enter_new_pdo(context):
    logger.info("Entering New PDO")
    element = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, new_pdo_xpath))
    )
    time.sleep(5)
    value = round(random.uniform(1, 100))
    element.clear()
    element.send_keys(str(value))
    time.sleep(3)

@step('enter base pod')
def enter_base_pdo(context):
    logger.info("Entering Base PDO")
    element = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, base_pdo_xpath))
    )
    time.sleep(5)
    vaule = round(random.uniform(1, 100))
    element.clear()
    element.send_keys(str(vaule))
    time.sleep(3)

# @step('Enter old pod in the range 1-100')
# def enter_old_pdo_random(context):
#     logger.info("Entering random Old PDO (1-100)")
#     random_value = str(random.randint(1, 100))
#     logger.info(f"Generated Old PDO: {random_value}")

#     element = WebDriverWait(context.driver, 10).until(
#         EC.visibility_of_element_located((By.XPATH, old_pdo_xpath))
#     )
#     time.sleep(5)
#     element.clear()
#     element.send_keys(random_value)
#     time.sleep(3)

# @step('enter new pod in the range 1-100')
# def enter_new_pdo_random(context):
#     logger.info("Entering random New PDO (1-100)")
#     random_value = str(random.randint(1, 100))
#     logger.info(f"Generated New PDO: {random_value}")

#     element = WebDriverWait(context.driver, 10).until(
#         EC.visibility_of_element_located((By.XPATH, new_pdo_xpath))
#     )
#     time.sleep(5)
#     element.clear()
#     element.send_keys(random_value)
#     time.sleep(3)

@step('select refrence group')
def select_refrence_group(context):
    logger.info("Selecting refrence group")
    time.sleep(2)
    dropdown = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, refrence_group_xpath)))
    ActionChains(context.driver).click(dropdown).send_keys(Keys.ARROW_DOWN,Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("Refrence group selected successfully")
    time.sleep(2)

@step('select positive class')
def select_positive_class(context):
    logger.info("Selecting positive class")
    time.sleep(2)
    dropdown = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, positive_class_xpath)))
    ActionChains(context.driver).click(dropdown).send_keys(Keys.ARROW_DOWN,Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("Positive class selected successfully")
    time.sleep(2)

@step('select metric')
def select_metric(context):
    logger.info("Selecting metric")
    time.sleep(2)
    dropdown = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, metric_xpath)))
    ActionChains(context.driver).click(dropdown).send_keys(Keys.ARROW_DOWN,Keys.ARROW_DOWN, Keys.ENTER).perform()
    logger.info("Metric selected successfully")
    time.sleep(2)