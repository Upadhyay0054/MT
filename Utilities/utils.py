import time
import traceback

from selenium import webdriver
from Utilities.log import logger
from Utilities.waits import wait_for_visible_element
from configuration.typical_config import XPATH, CSS_SELECTOR
from selenium.webdriver.common.by import By
from selenium.webdriver.support.color import Color
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException



def clear_fields(context, located_by, element_locator):
    logger.info(f"VACATING the field before using it.")
    try:
        if located_by == "xpath":
            field_element = context.driver.find_element(By.XPATH, element_locator)
            field_element.clear()
        elif located_by == "css_selector":
            field_element = context.driver.find_element(By.CSS_SELECTOR, element_locator)
            field_element.clear()
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while vacating textbox or field element : \n{exp}\n")
        assert False, f"FAILED !!! clear_fields : \n{traceback.format_exc()}\n"


def send_input_text(context, located_by, element_locator, input_text):
    logger.info(f"Sending INPUT to the given element.")
    try:
        if located_by == XPATH:
            input_element = context.driver.find_element(By.XPATH, element_locator)
            input_element.send_keys(input_text)
        elif located_by == CSS_SELECTOR:
            input_element = context.driver.find_element(By.CSS_SELECTOR, element_locator)
            input_element.send_keys(input_text)
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while sending input to textbox or field element : \n{exp}\n")
        assert False, f"FAILED !!! send_input_text : \n{traceback.format_exc()}\n"


def click_on_element(context, located_by, element_locator):
    logger.info(f"CLICK on element.")
    try:
        if located_by == XPATH:
            clickable_element = context.driver.find_element(By.XPATH, element_locator)
            clickable_element.click()
            logger.info(f"CLICKED on element.")
        elif located_by == CSS_SELECTOR:
            clickable_element = context.driver.find_element(By.CSS_SELECTOR, element_locator)
            clickable_element.click()
            logger.info(f"CLICKED on element.")
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while clicking on element : \n{exp}\n")
        assert False, f"FAILED !!! click_on_element : \n{traceback.format_exc()}\n"


def displayed_validation(context, located_by, element_locator):
    logger.info(f"Verifying that element is DISPLAYED or not.")
    try:
        if located_by == XPATH:
            displayed_element = context.driver.find_element(By.XPATH, element_locator).is_displayed()
            return displayed_element
        elif located_by == CSS_SELECTOR:
            displayed_element = context.driver.find_element(By.CSS_SELECTOR, element_locator).is_displayed()
            return displayed_element
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while display validation : \n{exp}\n")
        assert False, f"FAILED !!! displayed_validation : \n{traceback.format_exc()}\n"


def selected_validation(context, located_by, element_locator):
    logger.info(f"Verifying that element is SELECTED or not.")
    try:
        if located_by == XPATH:
            selected_element = context.driver.find_element(By.XPATH, element_locator).is_selected()
            return selected_element
        elif located_by == CSS_SELECTOR:
            selected_element = context.driver.find_element(By.CSS_SELECTOR, element_locator).is_selected()
            return selected_element
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while select validation : \n{exp}\n")
        assert False, f"FAILED !!! selected_validation : \n{traceback.format_exc()}\n"


def enabled_validation(context, located_by, element_locator):
    logger.info(f"Verifying that element is ENABLED or not.")
    try:
        if located_by == XPATH:
            enabled_element = context.driver.find_element(By.XPATH, element_locator).is_selected()
            return enabled_element
        elif located_by == CSS_SELECTOR:
            enabled_element = context.driver.find_element(By.CSS_SELECTOR, element_locator).is_selected()
            return enabled_element
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while enabled validation : \n{exp}\n")
        assert False, f"FAILED !!! enabled_validation : \n{traceback.format_exc()}\n"


def cursor_move_to_element(context, located_by, element_locator):
    logger.info(f"Moving the control to another element.")
    try:
        shift_to_element = None
        action = webdriver.ActionChains(context.driver)
        if located_by == XPATH:
            shift_to_element = context.driver.find_element(By.XPATH, element_locator).is_selected()
        elif located_by == CSS_SELECTOR:
            shift_to_element = context.driver.find_element(By.CSS_SELECTOR, element_locator)
        action.move_to_element(shift_to_element)
        action.perform()
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while moving the cursor : \n{exp}\n")
        assert False, f"FAILED !!! cursor_move_to_element : \n{traceback.format_exc()}\n"


def cursor_move_and_click(context, located_by, element_locator):
    logger.info(f"Moving the control to another element.")
    try:
        shift_to_element = None
        action = webdriver.ActionChains(context.driver)
        if located_by == XPATH:
            shift_to_element = context.driver.find_element(By.XPATH, element_locator).is_selected()
        elif located_by == CSS_SELECTOR:
            shift_to_element = context.driver.find_element(By.CSS_SELECTOR, element_locator)
        action.move_to_element(shift_to_element)
        action.perform()
        shift_to_element.click()
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while moving the cursor : \n{exp}\n")
        assert False, f"FAILED !!! cursor_move_to_element : \n{traceback.format_exc()}\n"


def fetching_popup_text(context):
    logger.info(f"Fetching text from a popup.")
    try:
        alert_text = context.driver.switch_to.alert.text
        logger.info(f"Pop-up text : {alert_text}")
        return alert_text
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while fetching text from popup : \n{exp}\n")
        assert False, f"FAILED !!! fetching_popup_text : \n{traceback.format_exc()}\n"


def fetching_element_color(context, located_by, element_locator):
    logger.info(f"Fetching text from a popup.")
    try:
        element = wait_for_visible_element(context, located_by, element_locator)
        assert element.is_displayed()
        back_color = element.value_of_css_property('background-color')
        hex_color = Color.from_string(back_color).rgba
        return hex_color
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while fetching color of popup : \n{exp}\n")
        assert False, f"FAILED !!! fetching_popup_color : \n{traceback.format_exc()}\n"


def fetching_elements_text(context, located_by, element_locator):
    logger.info(f"Fetching text from an element.")
    try:
        element = wait_for_visible_element(context, located_by, element_locator)
        assert element.is_displayed()
        return element.text
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while fetching element text : \n{exp}\n")
        assert False, f"FAILED !!! fetching_elements_text : \n{traceback.format_exc()}\n"

# def select_drop_down_element(context, value, element_locator):
#     try:
#         value_clean = value.strip().lower()
#         for option in element_locator:
#             text = option.text.strip().lower()
#             logger.info(f"Checking option: {option.text}")
#             if text == value_clean:
#                 logger.info(f"Found matching option: {option.text}")
#                 option.click()
#                 return option  # return the clicked element
#         # If loop finishes without clicking
#         raise Exception(f"Option '{value}' not found in dropdown")
#     except Exception as err:
#         logger.critical(f"EXCEPTION while selecting an element: {err}")
#         assert False, f"FAILED !!! select_drop_down_element : \n{traceback.format_exc()}\n"

def select_drop_down_element(context, value, element_locator):
    try:
        for option in element_locator:
            logger.info(f"Checking option: {option.text}")
            if option.text == value:
                logger.info(f"Found matching option: {value}")
                option.click()
                break
    except Exception as err:
        logger.critical(f"Getting EXCEPTION while selecting an element : {err}")
        assert False, f"FAILED !!! select_drop_down_element : \n{traceback.format_exc()}\n"


def verify_element_visibility(context, element_locator):
    logger.info("Verifying the element visibility.")
    try:
        WebDriverWait(context.driver, 180).until(EC.visibility_of_element_located((By.XPATH, element_locator)))
        # context.driver.implicitly_wait(30)
        logger.info("Element is visible.")
    except TimeoutException:
        logger.error("Element not found or not displayed within the specified timeout.")
        assert False, "Element not found or not displayed."
    except Exception as e:
        logger.error(f"Error occurred while verifying element visibility: \n{traceback.format_exc(e)}\n")
        raise


def verify_element_clickable(context, element_locator):
    logger.info("Verifying the element click ability.")
    try:
        WebDriverWait(context.driver, 180).until(EC.element_to_be_clickable((By.XPATH, element_locator)))
        logger.info("Element is clickable.")
    except TimeoutException:
        logger.error("Element not found or not clickable within the specified timeout.")
        assert False, "Element not found or not clickable."
    except Exception as e:
        logger.error(f"Error occurred while verifying element click ability: \n{traceback.format_exc()}\n")
        raise


def verify_element_visibility_with_retry(context, element_locator, max_retries=10):
    logger.info("Verifying the element visibility.")
    retry_count = 0
    while retry_count < max_retries:
        try:
            WebDriverWait(context.driver, 180).until(EC.visibility_of_element_located((By.XPATH, element_locator)))
            logger.info("Element is visible.")
            assert context.driver.find_element(By.XPATH, element_locator).is_displayed(), "Element is not visible"

            return
        except TimeoutException:
            logger.error("Element not found or not displayed within the specified timeout.")
            retry_count += 1
            if retry_count < max_retries:
                logger.info(f"Retrying after 5 seconds...{retry_count}/{max_retries}")
                time.sleep(5)
            else:
                assert False, "Element not found or not displayed after maximum retries."
        except Exception as e:
            logger.error(f"Error occurred while verifying element visibility: \n{traceback.format_exc()}\n")


def click_on_element_with_retry(context, located_by, element_locator, max_retries=10):
    logger.info(f"CLICK on element.")
    retry_count = 0
    while retry_count < max_retries:
        try:
            if located_by == XPATH:
                clickable_element = context.driver.find_element(By.XPATH, element_locator)
                clickable_element.click()
                logger.info(f"CLICKED on element.")
                return
            elif located_by == CSS_SELECTOR:
                clickable_element = context.driver.find_element(By.CSS_SELECTOR, element_locator)
                clickable_element.click()
                logger.info(f"CLICKED on element.")
                return
        except Exception as exp:
            logger.error(f"Error occurred while clicking on element")
            retry_count += 1
            if retry_count < max_retries:
                logger.info(f"Retrying after 5 seconds... Retry {retry_count}/{max_retries}")
                time.sleep(3)
            else:
                logger.critical("Max retries reached. Failed to click on element.")
                assert False, f"FAILED !!! click_on_element_with_retry: \n{traceback.format_exc()}\n"