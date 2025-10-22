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

    Scenario: Select dataset, model, and test case and execute model

        Then click performance-testing sub-module
        Then select Ongoing Comparison
        Then click on dataset dropdown button
        And select dataset
        Then select random model from given options
        Then select any monitoring dataset from dropdown
        Then select any test case from dropdown
        Then click submit button
        Then verify for operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window

    #####################################################################
    # Classification plot

        Then select classification plot operation
        Then select random model from given options
        And enter random bin size value
        And enter random cutoff prediction probability
        Then click submit button
        Then verify for operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window
        
        ##################################################################
        ###### AUC/Lift Curves plot##############################################
        Then select AUC/Lift Curves operation
        Then select random model from given options
        And enter random threshold value between 0 and 1
        Then click submit button
        Then verify for operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window
