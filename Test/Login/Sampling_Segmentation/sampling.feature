Feature: Sampling operations
    Background: Login to Nimbus
        Given launching browser
        And launch Nimbus org dashboard
        When verify the org form on dashboard
        Then enter org and select product
        Then verify the login page
        And login to Nimbus
        When click on the create project button
        And provide random project name
        And provide random description related to project name
        And select project type
        And select Model Type
        And click submit button
        Then verify project created successfully and select created project
        Then click on the dropdown button Data Management
        Then select an option Data Ingestion
        Then click on the button Import Dataset
        Then click on the Flat Files
        Then select file to upload
        Then select the file from browser window
        And click on the Import Dataset to upload the file
        Then verify the element after upload completion
        And click on recent dataset
        Then reload until status changes to Pre-processing completed successfully
        Then right-clicks on the row containing Pre-processing completed successfully
        And user clicks on Mark ready to use
        And user clicks on Yes in the popup
        Then dataset ready to use
        Then right click on dataset
        Then user clicks on change datatype and select target variable
        Then select time variable
        Then select submit button
        Then reload until status changes to Pre-processing completed successfully
        Then click on Sampling&Segmentation dropdown
        Then select Sampling

    Scenario: Sampling operations

# Visual imbalance operation
        Then  click on dataset dropdown button
        And   select dataset
        Then  click operations dropdown button
        And   select visual imbalance operation
        Then  select variable
        And   select visualization type
        Then  click submit button
        Then  verify for  operation started message
        Then  navigate to the Job queue
        Then  select recent operation tab
        Then  click refresh button until the progress reaches 100 percent
        Then  close job queue window



# Sampling Operation:      
        Then  select sampling operation
        Then  select variable
        Then  select sampling method
        Then  click submit button
        Then  verify for  operation started message
        Then  navigate to the Job queue
        Then  select recent operation tab
        Then  click refresh button until the progress reaches 100 percent
        Then  close job queue window
        Then click save button
        Then verify for  operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window

# Resampling Operation:
        And  select resampling operation
        Then select categorical variable
        Then Select categorical variable options
        Then select resampling methodology
        And  select resampling method
        Then click submit button
        Then verify for  operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window
        Then  click save button
        Then  verify for  operation started message
        Then  navigate to the Job queue
        Then  select recent operation tab
        Then  click refresh button until the progress reaches 100 percent
        Then  close job queue window

# Splitting Operation:
        And   select splitting operation
        Then  select variable
        Then  select splitting method
        Then  click submit button
        Then verify for  operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window
        Then  click save button
        Then  verify for  operation started message
        Then  navigate to the Job queue
        Then  select recent operation tab
        Then  click refresh button until the progress reaches 100 percent
        Then  close job queue window

# Sampling Timeseries Operation:
        And  select Sampling Timeseries operation
        Then select variable
        Then Select Time Variable
        Then select start date
        Then select end date
        Then click submit button
        Then verify for  operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window
        Then click save button
        Then verify for  operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window










