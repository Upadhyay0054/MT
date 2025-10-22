from behave import *
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Utilities.utils import *
from PageObjects.create_project_path import *
from random import *
from random import randint
import random
import string
import time
from Utilities.assertions import *
from configuration.typical_config import *
from selenium.webdriver.common.action_chains import ActionChains
from behave import step


@step('verify nimbus welcome page')
def verify_hello(context):
    logger.info("verifying nimbus welcome page")
    WebDriverWait(context.driver, 90).until(EC.visibility_of_element_located((By.XPATH, hello_path)))
    verify_element_visibility(context, hello_path)
    logger.info("verified nimbus welcome page")


@step('click on the create project button')
def click_create_project_button(context):
    logger.info("Clicking on the create project button")
    time.sleep(3)
    verify_element_visibility(context, xpath_createProject_button)
    WebDriverWait(context.driver, 90).until(EC.element_to_be_clickable((By.XPATH, xpath_createProject_button)))
    click_on_element_with_retry(context, XPATH, xpath_createProject_button)
    logger.info("Clicked on the create project button")


@step('provide random project name')
def provide_random_project_name(context):
    logger.info("Providing random project name")
    prefix = "Project_"
    suffix = ''.join(random.choices(string.digits, k=6))
    project_name = prefix + suffix
    send_input_text(context, XPATH, xpath_projectname_textbox, project_name)
    context.project_name = project_name
    element_check_assertion(project_name)
    logger.info("Provided random project name")


@step('provide random description related to project name')
def provide_random_description(context):
    logger.info(f"Providing random project description")
    verify_element_visibility_with_retry(context, xpath_description_textbox)
    project_description = "Description for " + context.project_name
    send_input_text(context, XPATH, xpath_description_textbox, project_description)
    context.project_description = project_description
    logger.info(f"Provided random project description")


@step('select project type')
def select_project_type(context):
    logger.info(f"Selecting project type:")
    verify_element_visibility_with_retry(context, xpath_projecttype_dropdown)
    click_on_element_with_retry(context, XPATH, xpath_projecttype_dropdown)
    verify_element_visibility(context, xpath_projecttype_list_dropdown)
    project_type_list = context.driver.find_elements(By.XPATH, xpath_projecttype_list_dropdown)
    select_drop_down_element(context, "Model Monitoring", project_type_list)


@step('select Model Type')
def select_model_type(context):
    logger.info(f"Selecting regulation:")
    verify_element_visibility_with_retry(context, xpath_modeltype_dropdown)
    click_on_element_with_retry(context, XPATH, xpath_modeltype_dropdown)
    verify_element_visibility_with_retry(context, xpath_modelType_list_dropdown)
    Regulation_type_list = context.driver.find_elements(By.XPATH, xpath_modelType_list_dropdown)
    time.sleep(3)
    select_drop_down_element(context, "Classification", Regulation_type_list)

@step('click Project submit button')
def click_submit_button(context):
    logger.info("verifying project created successfully")
    WebDriverWait(context.driver, 90).until(EC.visibility_of_element_located((By.XPATH, xpath_submit_button))).click()
    logger.info("project created successfully")

@step('verify project created successfully and select created project')
def verify_project_created(context):
    logger.info(f"Verifying project created successfully and selecting project")
    time.sleep(3)
    project_name = context.project_name
    prj_created_msg = context.driver.find_element(By.XPATH, xpath_prj_created_successfully)
    assert prj_created_msg.is_displayed(), f'Project "{project_name}" is not created successfully'
    logger.info(f"{project_name} created successfully")
    print (project_name)
    logger.info("selecting XPath based on the project name")
    # Constructing XPath based on the project_name
    xpath_project = f"//*[contains(text(), '{project_name}')]"

    verify_element_visibility_with_retry(context, xpath_project)
    click_on_element_with_retry(context, XPATH, xpath_project)

    logger.info(f"Selected project: {project_name}")



@step('delete the project')
def delete_project(context):
    project_name = context.project_name
    logger.info(f"Deleting project: {project_name}")
    time.sleep(3)
    try:
        # Constructing XPath based on the project_name
        xpath_project = f"//*[contains(text(), '{project_name}')]"

        # Constructing XPath for description area
        xpath_projectId = "//*[@aria-label='Project ID']"

        # Locating description area element
        projectId_element = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, xpath_projectId)))

        # Hovering over the description area element
        ActionChains(context.driver).move_to_element(projectId_element).perform()

        # Locating project title element
        project_title_element = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, xpath_project)))

        # Hovering over the project title element
        ActionChains(context.driver).move_to_element(project_title_element).perform()
        
        # Locate the "more" button for the project
        Option_button = WebDriverWait(context.driver, 30).until(EC.visibility_of_element_located((By.XPATH, xpath_option_button)))
        Option_button.click()

        delete_button = WebDriverWait(context.driver, 60).until(EC.element_to_be_clickable((By.XPATH, xpath_delete_button)))
        delete_button.click()
        logger.info(f"Clicked on delete button for project: {project_name}")
    except Exception as e:
        logger.info(f"error while clicking on delete button for project: {project_name}: {str(e)}")


@step('click yes to delete')
def click_yes(context):
    project_name = context.project_name
    logger.info("Clicking on yes button")
    time.sleep(3)
    verify_element_visibility(context, delete_confirmation_path)
    WebDriverWait(context.driver, 60).until(EC.element_to_be_clickable((By.XPATH, delete_confirmation_path)))
    click_on_element_with_retry(context, XPATH, delete_confirmation_path)
    logger.info(f"Clicked on 'Yes' to delete project: {project_name}")


@step('verify project deleted successfully')
def verify_project_deleted(context):
    WebDriverWait(context.driver, 60).until(EC.visibility_of_element_located((By.XPATH, deleted_msg_path)))
    project_name = context.project_name
    logger.info("verifying project deleted successfully")
    verify_element_visibility(context, deleted_msg_path)
    logger.info(f"Project: {project_name} deleted successfully")


@step('click on project overview')
def project_overview(context):
    logger.info("Clicking on project overview")
    WebDriverWait(context.driver, 60).until(EC.element_to_be_clickable((By.XPATH, project_overview_path)))
    verify_element_visibility_with_retry(context, project_overview_path)
    click_on_element_with_retry(context, XPATH, project_overview_path)
    logger.info("Clicked on project overview")

@step('Select created project')
def Select_created_project(context):
    logger.info(f"Select created project")
    project_name = "ME Testing"
    context.driver.find_element(By.XPATH, "//input[@placeholder='Search']").send_keys(project_name)
    xpath_project = f"//div[@title='{project_name}']"
    WebDriverWait(context.driver, 90).until(
        EC.element_to_be_clickable((By.XPATH, xpath_project))
    )
    time.sleep(0.5)
    verify_element_visibility_with_retry(context, xpath_project)
    click_on_element_with_retry(context, XPATH, xpath_project)
    logger.info(f"Selected created project: {project_name}")
