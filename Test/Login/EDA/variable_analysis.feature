Feature: EDA Variable analysis steps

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
    Then click EDA dropdown button
    Then select variable analysis

  Scenario: Perform summary statistics operation with method
    Then click operations dropdown button
    Then select univariate operation
    Then click on dataset dropdown button
    And  select dataset
    Then select  Method
    Then select Method_option
    Then select coninous variable 
    Then select continuous variable options
    Then click submit button
    Then verify for  operation started message
    Then navigate to the Job queue
    Then select recent operation tab
    Then click refresh button until the progress reaches 100 percent
    Then close job queue window
    Then select Bivariate operation
    Then select  Method
    Then select Method_option
    Then select first continous variable 
    Then select continuous variable options
    Then select second continous variable 
    Then select continuous variable options
    Then click submit button
    Then verify for  operation started message
    Then navigate to the Job queue
    Then select recent operation tab
    Then click refresh button until the progress reaches 100 percent
    Then close job queue window
    Then select Multivariate Operation
    Then select  Method
    Then select Method_option
    Then select first continous variable 
    Then select continuous variable  with options
    Then select second continous variable 
    Then select continuous variable  with options
    Then select third continous variable 
    Then select continuous variable  with options
    Then select Color variable
    Then select Color variable options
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

#   Examples:
#     | operation    | method                         | variable_type         | first_variable_type    | second_variable_type   | third_variable_type | 
#     | Univariate   | Histogram                      | continuous            |                        |                        |                     |
#     | Univariate   | Density                        | continuous            |                        |                        |                     |
#     | Univariate   | Count                          | categorical           |                        |                        |                     |
#     | Univariate   | Pareto                         | categorical           |                        |                        |                     |
#     | Univariate   | Distribution Fitting Histogram | continuous            |                        |                        |                     |
#     | Univariate   | Box Plot                       | continuous            |                        |                        |                     |
#     | Bivariate    | Joint Distribution             | continuous            | categorical            |                        |                     |
#     | Bivariate    | Continuous Heat Map            | first_continuous_var  | second_continuous_var  |                        |                     |
#     | Bivariate    | Categorical Heat Map           | first_categorical_var | second_categorical_var |                        |                     |
#     | Bivariate    | Box Plot                       | continuous            | categorical            |                        |                     |
#     | Multivariate | Co-Relation Heat Map           | continuous_variables  |                        |                        |                     |
#     | Multivariate | 3D Scatter Plot                | first_continuous_var  | second_continuous_var  | third_continuous_var   | colour_var          |
