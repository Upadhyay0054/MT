Feature: EDA Time series analysis steps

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
    Then click EDA dropdown button
    Then select Time variable analysis


    Scenario: Time series operation with method
    Then click operations dropdown button
    Then select Stationary Test operation
    Then click on dataset dropdown button
    And  select dataset
    Then select method option
    Then select continuous variable options
    Then add lag order
    Then Select Time Variable
    Then click submit button
    Then verify for  operation started message
    Then navigate to the Job queue
    Then select recent operation tab
    Then click refresh button until the progress reaches 100 percent
    Then close job queue window

    Then select ACF PACF Plot operation 
    Then select continuous variable options
    Then add lag order
    Then Select Time Variable
    Then click submit button
    Then verify for  operation started message
    Then navigate to the Job queue
    Then select recent operation tab
    Then click refresh button until the progress reaches 100 percent
    Then close job queue window


    Then select GrangerCausalityTest operation
    Then select method option
    Then select continuous variable options
    Then add lag order
    Then Select Time Variable
    Then click submit button
    Then verify for  operation started message
    Then navigate to the Job queue
    Then select recent operation tab
    Then click refresh button until the progress reaches 100 percent
    Then close job queue window

    Then select Cointegration Test operation
    Then select continuous variable options
    Then add lag order
    Then Select Time Variable
    Then click submit button
    Then verify for  operation started message
    Then navigate to the Job queue
    Then select recent operation tab
    Then click refresh button until the progress reaches 100 percent
    Then close job queue window

    Then select Seasonality Test operation
    Then select continuous variable  with options
    Then select Model & options
    Then select Period & options dropdown
    Then Select Time Variable
    Then click submit button
    Then verify for  operation started message
    Then navigate to the Job queue
    Then select recent operation tab
    Then click refresh button until the progress reaches 100 percent
    Then close job queue window


    Then click on project overview
    Then delete the project
    And click yes to delete
    Then verify project deleted successfully