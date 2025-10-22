from configuration.typical_config import env
from Utilities.log import logger

if env == "qa":
    # username = "API_automation"
    # password = "API@auto1"
    # username = "QA_Tester"
    # password = "Qatester@1"
    username = "qa@gmail.com"
    password = "Test@123"


elif env == "qa1":
    username = "Testuser1@gmail.com"
    password = "Test@123"

elif env == "dev":
    username = "test@solytics-partners.com"
    password = "Solytics@123"

elif env == "e2eonprem":
    username = "automation"
    password = "Automation@123"

elif env == "preprod":
    username = "usecase_implementation2"
    password = "Nimbus@12345"

else:
    logger.info(f"Invalid Credential.")

# DM_DS_import_file_loc = (r"D:\US formet 1(1).csv")
# DM_DS_import_file_loc = (r"D:\EDA.csv")
DM_DS_import_file_loc = ("/home/prince/Downloads/CombinedDataset.csv")

