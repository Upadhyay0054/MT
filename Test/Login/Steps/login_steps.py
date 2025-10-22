import time

from behave import *
from Utilities.assertions import *
from configuration.driver_config import initialize_browser
from configuration.typical_config import *
from configuration.credentials import *
from PageObjects.login import *
from Utilities.waits import *
from Utilities.utils import *


@step('launching browser')
def launching_browser(context):
    logger.info(f"Launching browser")
    context.driver = initialize_browser(browser)
    context.driver.maximize_window()
    context.driver.implicitly_wait(5)


@step('launch Nimbus org dashboard')
def launch_nimbus_dashboard(context):
    logger.info(f"Launch Nimbus dashboard")
    context.driver.get(dashboard_url)
    print(dashboard_url)
    actual_page_title = context.driver.title
    time.sleep(3)
    print(actual_page_title)
    page_title_assertion(actual_page_title, expected_login_page_title)

@Step('verify the org form on dashboard')
def verify_org_dashboard(context):
    time.sleep(3)
    logger.info(f"Vaerify org form on dashboard")
    wait_for_located_element(context, XPATH, xpath_welcome)
    text1 = displayed_validation(context, XPATH, xpath_organization_text)
    element_check_assertion(text1)
    box1 = displayed_validation(context, XPATH, xpath_org_textbox)
    element_check_assertion(box1)
    button1 = wait_for_clickable_element(context, xpath_org_button)
    element_check_assertion(button1)
    logger.info(f"Validation done for org txt elements on dashboard")



    # form = displayed_validation(context, CSS_SELECTOR, css_login_form)
    # element_check_assertion(form)
    # side_bar = displayed_validation(context, XPATH, xpath_login_side_bar)
    # element_check_assertion(side_bar)

@Step('enter org and select product')
def verify_org_form(context):
    time.sleep(3)
    logger.info(f"enter org and select product")
    send_input_text(context, XPATH, xpath_org_textbox, env)
    click_on_element_with_retry(context, XPATH, xpath_org_button)
    click_on_element_with_retry(context, XPATH, xpath_NimbusUno_button)
    logger.info(f"Nimbus product selected succesfully")


@Step('verify the login page')
def verify_org_dshbd_txt(context):
    time.sleep(3)
    logger.info(f"verify the login page")
    side_bar = displayed_validation(context, XPATH, xpath_login_side_bar)
    element_check_assertion(side_bar)
    text = displayed_validation(context, XPATH, xpath_your_client_text)
    element_check_assertion(text)
    button1 = wait_for_clickable_element(context, xpath_signin_button)
    element_check_assertion(button1)
    logger.info(f"Validation done for login form on dashboard")
    
@step('login to Nimbus')
def login_to_nimbus(context):
    logger.info(f"login to Nimbus")
    time.sleep(5)
    # wait_for_located_element(context, XPATH, xpath_get_started_now_text)
    send_input_text(context, XPATH, xpath_username_textbox, username)
    send_input_text(context, XPATH, xpath_password_textbox, password)
    click_on_element_with_retry(context, XPATH, xpath_signin_button)
    time.sleep(5)
    logger.info(f"Nimbus login successfully.")

# import time

# from behave import *
# from Utilities.assertions import *
# from configuration.driver_config import initialize_browser
# from configuration.typical_config import *
# from configuration.credentials import *
# from PageObjects.login import *
# from Utilities.waits import *
# from Utilities.utils import *


# @step('launching browser')
# def launching_browser(context):
#     logger.info(f"Launching browser")
#     context.driver = initialize_browser(browser)
#     context.driver.maximize_window()
#     context.driver.implicitly_wait(10)


# @step('launch Nimbus dashboard')
# def launch_nimbus_dashboard(context):
#     logger.info(f"Launch Nimbus dashboard")
#     context.driver.get(dashboard_url)
#     print(dashboard_url)
#     actual_page_title = context.driver.title
#     time.sleep(3)
#     print(actual_page_title)
#     page_title_assertion(actual_page_title, expected_login_page_title)
#     # login_button = wait_for_located_element(context, XPATH, xpath_login_button)
#     # element_check_assertion(login_button)

# @step('Verify org dashboard')
# def verify_org_dashboard(context):
#     time.sleep(10)
#     logger.info(f"Verify org dashboard")
#     logger.info(f"Validation done for org txt elements on dashboard")
#     time.sleep(10)
#     wait_for_located_element(context, XPATH, xpath_welcome)
#     # wait_for_located_element(context, XPATH, xpath_get_started_now_text)
#     # box1 = displayed_validation(context, XPATH, xpath_org_textbox)
#     # element_check_assertion(box1)
#     # button1 = wait_for_clickable_element(context, xpath_org_button)
#     # element_check_assertion(button1)
#     send_input_text(context, XPATH, xpath_org_textbox, env)
#     click_on_element_with_retry(context, XPATH, xpath_org_button)
#     click_on_element_with_retry(context, XPATH, xpath_NimbusUno_button)
#     # form = displayed_validation(context, CSS_SELECTOR, css_login_form)
#     # element_check_assertion(form)
#     # side_bar = displayed_validation(context, XPATH, xpath_login_side_bar)
#     # element_check_assertion(side_bar)

# @step('verify the org form on dashboard')
# def verify_org_form(context):
#     time.sleep(3)
#     logger.info(f"Validation done for org form on dashboard")
#     text1 = displayed_validation(context, XPATH, xpath_get_started_now_text)
#     time.sleep(5)
#     element_check_assertion(text1)
#     time.sleep(5)
#     text2 = displayed_validation(context, XPATH, xpath_your_credential_text)
#     time.sleep(5)
#     element_check_assertion(text2)

# @step('verify the presence of org textbox')
# def verify_org_dshbd_txt(context):
#     time.sleep(3)
#     logger.info(f"Validation done for org txt elements on dashboard")
#     wait_for_located_element(context, XPATH, xpath_get_started_now_text)
#     box1 = displayed_validation(context, XPATH, xpath_org_textbox)
#     element_check_assertion(box1)
#     button1 = wait_for_clickable_element(context, xpath_login_button)
#     element_check_assertion(button1)
#     wait_for_located_element(context, XPATH, xpath_get_started_now_text)


# @step('verify the presence of login buttons')
# def verify_org_dshbd(context):
#     logger.info(f"Validating the presence of login buttons on dashboard")
#     send_input_text(context, XPATH, xpath_org_textbox, env)
#     click_on_element_with_retry(context, XPATH, xpath_login_button)
#     time.sleep(5)


# # @Step('verify the login form on dashboard')
# # def verify_login_form(context):
# #     logger.info(f"Validating the login form on dashboard")
# #     # form = displayed_validation(context, CSS_SELECTOR, css_login_form)
# #     # element_check_assertion(form)
# #     side_bar = displayed_validation(context, XPATH, xpath_login_side_bar)
# #     element_check_assertion(side_bar)
# #     logger.info(f"Validation done for login form on dashboard")


# @step('verify the presence of string elements')
# def verify_dashboard_string(context):
#     logger.info(f"Validating the presence of string elements on dashboard")
#     text = displayed_validation(context, XPATH, xpath_your_client_text)
#     element_check_assertion(text)
#     logger.info(f"Validation done for string elements on dashboard")


# @step('verify the presence of textbox')
# def verify_dashboard_textbox(context):
#     logger.info(f"Validating the presence of textbox on dashboard")
#     box1 = displayed_validation(context, XPATH, xpath_username_textbox)
#     element_check_assertion(box1)
#     box2 = displayed_validation(context, XPATH, xpath_password_textbox)
#     element_check_assertion(box2)
#     logger.info(f"Validation done for textbox on dashboard")


# @step('verify the presence of SignIn buttons')
# def verify_dashboard_button(context):
#     logger.info(f"Validating the presence of buttons on dashboard")
#     button1 = wait_for_clickable_element(context, xpath_signin_button)
#     element_check_assertion(button1)
#     # button2 = wait_for_clickable_element(context, xpath_login_with_AD_button)
#     # element_check_assertion(button2)
#     # forget_element = wait_for_clickable_element(context, xpath_forget_password)
#     # element_check_assertion(forget_element)
#     logger.info(f"Validation done for the presence of buttons on dashboard")


# @step('login to Nimbus')
# def login_to_nimbus(context):
#     logger.info(f"login to Nimbus")
#     time.sleep(5)
#     # wait_for_located_element(context, XPATH, xpath_get_started_now_text)
#     send_input_text(context, XPATH, xpath_username_textbox, username)
#     send_input_text(context, XPATH, xpath_password_textbox, password)
#     click_on_element_with_retry(context, XPATH, xpath_signin_button)
# #
# #
# # @step('Validate for successful login')
# # def verify_successful_login(context):
#     # logger.info(f"Validating the successful login.")
#     # wait_for_located_element(context, XPATH, xpath_create_project_button)
#     # user = displayed_validation(context, XPATH, xpath_username)
#     # element_check_assertion(user)
#     # all_datasets = displayed_validation(context, XPATH, xpath_all_datasets)
#     # element_check_assertion(all_datasets)
#     # all_projects = displayed_validation(context, XPATH, xpath_all_projects)
#     # element_check_assertion(all_projects)
#     # click_on_element(context, XPATH, xpath_profile_button)
#     # logout = displayed_validation(context, XPATH, xpath_logout_link)
#     # element_check_assertion(logout)
#     # logger.info(f"Logged In successfully.")
# #
# #
# # @step('Logout to Nimbus')
# # def logout_to_nimbus(context):
#     # logger.info(f"Validating the successful logout.")
#     # click_on_element(context, XPATH, xpath_profile_button)
#     # click_on_element(context, XPATH, xpath_logout_link)
#     # wait_for_located_element(context, XPATH, xpath_login_button)
#     # logger.info(f"Logged Out successfully.")
# #
# #
# # @step('Invalid login to Nimbus with username {user} and password {pwd}')
# # def login_to_nimbus(context, user, pwd):
#     # logger.info(f"login to Nimbus with invalid username and password.")
#     # wait_for_located_element(context, XPATH, xpath_get_started_now_text)
#     # send_input_text(context, XPATH, xpath_username_textbox, user)
#     # send_input_text(context, XPATH, xpath_password_textbox, pwd)
#     # click_on_element(context, XPATH, xpath_login_button)
# #
# #
# # @step('Validate the invalid login to Nimbus')
# # def validate_invalid_login(context):
#     # logger.info(f"Validate the invalid login to Nimbus.")
#     # color = fetching_element_color(context, XPATH, xpath_popup)
#     # logger.info(f"Invalid login message COLOR :: {color}")
#     # text = fetching_elements_text(context, XPATH, xpath_popup)
#     # logger.info(f"Invalid login ERROR message :: {text}")
# #