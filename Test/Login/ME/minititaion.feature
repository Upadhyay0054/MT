Feature: Model  Estimation--> MOdel Initiation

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
        Then  click ME module
        Then  click operations dropdown button

    Scenario:  model initiation Operation 
    #Classification
        Then  Select Mi Operation
        Then  click on dataset dropdown button
        And   select dataset
        Then  Select classification Modeling Type
        Then  Select class Modeling Technique
        Then  select target variable name
        Then  select Exog variable name
        Then  select model metrics
        Then  Enter number of Thresholds

        Then  Click on Define Autosave for Classification model
        Then click submit button
        Then verify for  operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window
          
    #Regression
        Then  Select Regression Modeling Type
        Then  Select Reg Modeling Technique
        Then  select Reg target variable name
        Then  select Reg Exog variable name
        Then  select Reg model metrics
        Then  Click on Define Autosave for Regression model
        Then  Select test dataset
        Then click submit button
        Then verify for  operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window


    #Time Series
        Then  Select Timeseris Modeling Type
        Then  Select Times Modeling Technique
        Then  select Times target variable name
        Then  select multiple Target variable names
        Then  select Times Exog variable name
        Then  select Times model metrics
        Then  select Group variable name
        Then  Select test dataset
        Then  Select Time Variable
        Then  Click on Define Autosave for Timeseries model
        Then  click submit button
        Then  verify for  operation started message
        Then  navigate to the Job queue
        Then  select recent operation tab
        Then  click refresh button until the progress reaches 100 percent
        Then  close job queue window

