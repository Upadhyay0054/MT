Feature: Model  Interpretation

    Background: Login to Nimbus
        Given launching browser
        And launch Nimbus org dashboard
        When verify the org form on dashboard
        Then enter org and select product
        Then verify the login page
        And login to Nimbus
        Then Select created project
        Then click MT module

    Scenario: Select dataset, model and test case in ongoing comparison

        Then click on Back Testing
        Then click on Rank order operation
        Then click on dataset dropdown button
        And select dataset
        Then select random model from given options
        Then select any monitoring dataset from dropdown
        Then click submit button
        Then verify for operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window


    ##################################################################### 
    # K fold plot

        Then click on K fold operation
        Then Then select target variable name
        Then select different model from given options
        Then select random model from given options
        Then select a random fold count from dropdown
        Then select a random shuffle option
        Then click submit button
        Then verify for operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window

    ##################################################################### 
    # Back testing 
    
        Then click on K fold operation
        Then Then select target variable name
        Then select different model from given options
        Then select random model from given options
        Then select a random fold count from dropdown
        Then select a random shuffle option
        Then click submit button
        Then verify for operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window