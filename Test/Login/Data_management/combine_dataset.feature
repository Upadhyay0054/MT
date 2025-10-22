# Feature: Data Preparation and Adjustment - Combine Operation
#
#   Background: Login to Nimbus
#     Given launching browser
#      And launch Nimbus org dashboard
#     When verify the org form on dashboard
#     Then enter org and select product
#     Then verify the login page
#     And login to Nimbus
#     When  click on the create project button
#     And   provide random project name
#     And   provide random description related to project name
#     And   select project type
#     And   select Model Type
#     And   click submit button
#     Then  verify project created successfully and select created project
#     Then  click on the dropdown button Data Management
#     Then  select an option Data Ingestion
#     Then complete dataset import twice
#     Then  click on the button Import Dataset
#     Then  click on the Flat Files
#     Then  select file to upload
#     Then  select the file from browser window
#     And   click on the Import Dataset to upload the file
#     Then  verify the element after upload completion
#     And click on recent dataset
#     Then  reload until status changes to Pre-processing completed successfully
#     Then  right-clicks on the row containing Pre-processing completed successfully
#     And   user clicks on Mark ready to use
#     And   user clicks on Yes in the popup
#     Then  dataset ready to use
#     Then Click on Data Prepration & Adjustment
#
# Scenario:
#    Then  click operations dropdown button
#    Then  click combine datasets
#    Then  select first dataset option
#    Then  select second dataset option
#    Then  select first key variable type
#    Then  select second key variable type
#    Then  select join type
#    Then  provide resulting dataset name
#    Then  click combine dataset submit button
#    Then  verify The operation is scheduled for execution or not
