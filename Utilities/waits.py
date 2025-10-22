import traceback

from configuration.typical_config import XPATH, CSS_SELECTOR
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Utilities.log import logger


def wait_for_located_element(context, located_by, desire_element):
    located_by = located_by.lower()
    logger.info(f"Waiting for presence of required element.")
    try:
        if located_by == XPATH:
            element = WebDriverWait(context.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, desire_element)))
            return element
        elif located_by == "id":
            element = WebDriverWait(context.driver, 10).until(
                EC.presence_of_element_located((By.ID, desire_element)))
            return element
        elif located_by == CSS_SELECTOR:
            element = WebDriverWait(context.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, desire_element)))
            return element
        elif located_by == "link_text":
            element = WebDriverWait(context.driver, 10).until(
                EC.presence_of_element_located((By.LINK_TEXT, desire_element)))
            return element
        elif located_by == "partial_link_text":
            element = WebDriverWait(context.driver, 10).until(
                EC.presence_of_element_located((By.PARTIAL_LINK_TEXT, desire_element)))
            return element
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while fetching required element : \n{exp}\n")
        assert False, f"FAILED !!! wait_for_located_element : \n{traceback.format_exc()}\n"


def wait_for_visible_element(context, located_by, desire_element):
    located_by = located_by.lower()
    logger.info(f"Waiting for presence of required element.")
    try:
        if located_by == XPATH:
            element = WebDriverWait(context.driver, 10).until(
                EC.visibility_of_element_located((By.XPATH, desire_element)))
            return element
        elif located_by == "id":
            element = WebDriverWait(context.driver, 10).until(
                EC.visibility_of_element_located((By.ID, desire_element)))
            return element
        elif located_by == CSS_SELECTOR:
            element = WebDriverWait(context.driver, 10).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, desire_element)))
            return element
        elif located_by == "link_text":
            element = WebDriverWait(context.driver, 10).until(
                EC.visibility_of_element_located((By.LINK_TEXT, desire_element)))
            return element
        elif located_by == "partial_link_text":
            element = WebDriverWait(context.driver, 10).until(
                EC.visibility_of_element_located((By.PARTIAL_LINK_TEXT, desire_element)))
            return element
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while fetching required element : \n{exp}\n")
        assert False, f"FAILED !!! wait_for_located_element : \n{traceback.format_exc()}\n"


def wait_for_page_title(context, title):
    logger.info(f"Waiting for required element")
    try:
        page_title = WebDriverWait(context.driver, 10).until(EC.title_is(title))
        return page_title
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while validating the page Title : \n{exp}\n")
        assert False, f"FAILED !!! wait_for_page_title : \n{traceback.format_exc()}\n"


def wait_for_clickable_element(context, element_locator):
    logger.info(f"Waiting for clickable element.")
    try:
        clickable_element = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, element_locator)))
        return clickable_element
    except Exception as exp:
        logger.critical(f"Getting EXCEPTION while validating the clickable element : \n{exp}\n")
        assert False, f"FAILED !!! wait_for_clickable_element : \n{traceback.format_exc()}\n"
