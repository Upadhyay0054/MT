Feature: Variable Reduction module

Background: Login to Nimbus
        Given launching browser
        And   launch Nimbus dashboard
        And   Verify org dashboard
        And   verify the presence of login buttons
        And   login to Nimbus
        Then  click on the create project button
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
        Then  reload until status changes to Pre-processing completed successfully
        Then  right-clicks on the row containing Pre-processing completed successfully
        And   user clicks on Mark ready to use
        And   user clicks on Yes in the popup
        Then  dataset ready to use 
        Then  click VR module
        Then  click operations dropdown button


Scenario Outline:  Variable Reduction Operations
    When  select "<operation>" for variable reduction
    Then  click on dataset dropdown button
    And   select dataset
    Then  select method "<method>"
    Then  enter threshold "<Enter_threshold>"
    Then  enter LV "<threshold>"
    Then  enter number of "<Enter_component>"
    Then  select "<target_variable>" variable 
    Then  enter k-min "<k_min>"
    Then  enter k-max "<k_max>"
    Then  enter "<maximum_number>" of variables
    Then  click "<displayed_by>" apropriate button
    Then  verify The operation is scheduled for execution or not
    Then  navigate to the Job queue
    Then  select recent operation tab
    Then  click refresh button until the progress reaches 100 percent
    Then  click on view result
    Then  click "<displayed_at>" displayed button
    Then  verify The operation is scheduled for variable finalization or not
    
    Then  click on project overview
    Then  delete the project
    And   click yes to delete
    Then  verify project deleted successfully

    Examples:
    | operation              |threshold  | Enter_threshold |   Enter_component  | k_min | k_max| maximum_number|method      |   target_variable          | displayed_by| displayed_at    |
    | Missing Values         |           |   5             |                    |       |      |               |            |                            | Proceed     |   Submit        |
    | PCA                    |           |  0.9            |      5             |       |      |               |            |  target_variable_path      | Submit      |                 |
    | Low Variance           |0.9        |                 |                    |       |      |               |            |                            |Proceed      |   Submit        |
    | High Correlation       |           |  0.9            |                    |       |      |               |            |  target_variable_path      |Proceed      |   Submit        |
    | Random Forest          |           |   5             |                    |       |      |               |            |  target_variable_path      |Proceed      |   Submit        |
    | Clustering             |           |   1             |                    |       |      |               |Hierarchical|  target_variable_path      |Proceed      |   Submit        |
    | Clustering             |           |                 |                    |   2   |   4  |    6          | K-means    |                            |Proceed      |   Submit        |
    | IV Value               |           |   0.9             |                    |       |      |               |            |  target_variable_path      |Proceed      |   Submit        |
    # | Variable Finalization|           |                 |                    |       |      |               |            |                            |Submit       |                 |
    