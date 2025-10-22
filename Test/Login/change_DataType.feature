Feature: Change Data Type And Select Target Variable
    Background: Login to Nimbus
        Given launching browser
        And   launch Nimbus org dashboard
        When  verify the org form on dashboard
        Then  enter org and select product
        Then  verify the login page
        And   login to Nimbus
        When  click on the create project button
        And   provide random project name
        And   provide random description related to project name
        And   select project type
        And   select Model Type
        And   click submit button
        Then  verify project created successfully and select created project

        Then  click on the dropdown button Data Management
        Then  select an option Data Ingestion
        Then  click on the button Import Dataset
        Then  click on the Flat Files
        Then  select file to upload
        Then  select the file from browser window
        And   click on the Import Dataset to upload the file
        Then  verify the element after upload completion

        Then  click on recent dataset
        Then  reload until status changes to Pre-processing completed successfully
        Then  right-clicks on the row containing Pre-processing completed successfully

    Scenario:
        Then  right click on the recent dataset and select change datatype & select target variable
        Then  check sample data for value 0 or 1 if not found on that page then click next page then select that radio button
        Then  click submit button
        Then  check if Changes saved successfully or not

        Then  click on project overview
        Then  delete the project
        And   click yes to delete
        Then  verify project deleted successfully