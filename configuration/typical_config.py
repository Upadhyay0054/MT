from Utilities.log import logger

browser = "Chrome"
XPATH = 'xpath'
CSS_SELECTOR = 'css_selector'
#env = "e2eonprem"
# env = "preprod"
# env = "qa"
env = "qa1"
# env = "openshift"


if env == "qa":
    # dashboard_url = "https://qa.solytics.us/login"
    dashboard_url = "https://nimbus-uno-qa.ap.solyticspartners.com/launcher"

elif env == "qa1":
    # dashboard_url = "https://qa.solytics.us/login"
    dashboard_url = "https://nimbus-uno-qa.ap.solyticspartners.com/launcher"

elif env == "dev":
    dashboard_url = "https://nimbus-uno-dev.ap.solyticspartners.com/launcher"

elif env == "preprod":
    dashboard_url = "https://nimbus-uno.uat.solytics.us/org"

# elif env == "openshift":
#     dashboard_url = "https://nimbus-firstrand.apps.nimbus-cluster.ds6t.p1.openshiftapps.com/login"

# elif env == "e2eonprem":
#     dashboard_url = "https://nimbus-onprem.solytics.us"

# else:
#     logger.info(f"Invalid Environment selected.")


