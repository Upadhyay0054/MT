Feature: EDA Preliminary steps overall summary statistics Operation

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
    Then  select statistical test


    Scenario: Perform Non -Parameteric test operation
        Then  click operations dropdown button
        Then  select Non -Parameteric Test operation
        Then  click on dataset dropdown button
        And   select dataset
        Then select first categorical variable 
        Then select categorical variable options
        Then select second categorical variable 
        Then select categorical variable options
        Then  select method option
        Then Add significance level
        Then  click submit button
        Then  verify for  operation started message
        Then  navigate to the Job queue
        Then  select recent operation tab
        Then  click refresh button until the progress reaches 100 percent
        Then  close job queue window

        Then  select Test for normality operation
        Then  select method option
        Then  select continuous variable option
        Then  Add significance level
        Then  click submit button
        Then  verify for  operation started message
        Then  navigate to the Job queue
        Then  select recent operation tab
        Then  click refresh button until the progress reaches 100 percent
        Then  close job queue window

        Then  select Parameteric Test operation
        Then  select continuous variables options
        Then  select categorical variable
        Then  select categorical variable options
        Then  Add significance level
        Then  click submit button
        Then  verify for  operation started message
        Then  navigate to the Job queue
        Then  select recent operation tab
        Then  click refresh button until the progress reaches 100 percent
        Then  close job queue window

        Then  select Homogenity of variances operation
        Then  select continuous variable option
        Then  select categorical variable
        Then  select categorical variable options
        Then  Add significance level
        Then  click submit button
        Then  verify for  operation started message
        Then  navigate to the Job queue
        Then  select recent operation tab
        Then  click refresh button until the progress reaches 100 percent
        Then  close job queue window

        Then  click reset button

        Then  click on project overview
        Then  delete the project
        And   click yes to delete
        Then  verify project deleted successfully

    # Examples:
    #     | operation                | method                       | variable_type         | first_variable_type     | second_variable_type    | significance_level  | Enter_number_of_bins   |
    #     | Non-Parametric Tests     | Chi-Square Test              |                       | first_categorical_var   | second_categorical_var  |  0 or 1             |                        |
    #     | Test For Normality       | Anderson-Darling Test        | continuous_variables  |                         |                         |                     |                        |
    #     | Test For Normality       | D'Agostino's K-squared test  | continuous_variables  |                         |                         |  0 or 1             |                        |
    #     | Test For Normality       | Histogram                    | continuous_variables  |                         |                         |                     |  25                    |
    #     | Test For Normality       | Q-Q Plot                     | continuous_variables  |                         |                         |                     |                        |
    #     | Test For Normality       | Shapiro Wilk                 | continuous_variables  |                         |                         |  0 or 1             |                        |
    #     | Parametric Tests         |                              | continuous            | categorical             |                         |  0 or 1             |                        |
    #     | Homogeneity Of Variances |                              | continuous            | categorical             |                         |  0 or 1             |                        |
