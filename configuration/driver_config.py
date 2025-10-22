from selenium import webdriver
from Utilities.log import logger
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service

def initialize_browser(browser):
    if browser == "Chrome":
        logger.info(f"--------------- Initializing {browser} Browser ---------------")
        options = webdriver.ChromeOptions()
        options.add_argument('--ignore-certificate-errors')
        options.add_argument('--ignore-ssl-errors')
        prefs = {"profile.default_content_setting_values.notifications": 2}
        options.add_experimental_option("prefs", prefs)

        service = Service(rservice = Service(r"/home/prince/Downloads/chromedriver-linux64chromedriver.exe"))
  # path to downloaded driver
        driver = webdriver.Chrome(service=service, options=options)
        return driver

    elif browser == "Edge":
        logger.info(f"--------------- Initializing {browser} Browser ---------------")
        driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
        return driver

    elif browser == "Firefox":
        logger.info(f"--------------- Initializing {browser} Browser ---------------")
        profile = webdriver.FirefoxProfile()
        profile.accept_untrusted_certs = True
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
        return driver
    else:
        logger.info(f"NO browser is selected to invoke.")

        driver.quit()
