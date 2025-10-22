Feature: Model  Testing

        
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

        Then click on model recalibration
        Then select model calibiration operation
        Then click on dataset dropdown button
        And select dataset
        Then select random model from given options
        Then click submit button
        Then verify for operation started message
        Then navigate to the Job queue
        Then select recent operation tab
        Then click refresh button until the progress reaches 100 percent
        Then close job queue window