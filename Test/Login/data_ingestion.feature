Feature: Process Pre-processing Status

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
    And click Project submit button
    Then verify project created successfully and select created project

  Scenario: Import multiple datasets to Nimbus project
    Then click on the dropdown button Data Management
    Then select an option Data Ingestion

    # Import first dataset
    Then import dataset "D:\sp\dataset\CombinedDataset 3.csv"
    Then click on the first dataset
    Then wait until first dataset status is Pre-processing completed successfully
    Then right-click on first dataset and mark ready to use
    Then click Yes in the confirmation popup
    Then verify first dataset is ready to use

    # Import second dataset
    Then import dataset "D:\sp\dataset\CombinedDataset 3.csv"
    Then click on the first dataset
    Then wait until first dataset status is Pre-processing completed successfully
    Then right-click on first dataset and mark ready to use
    Then click Yes in the confirmation popup
    Then verify first dataset is ready to use

    # Import third dataset
    Then import dataset "D:\sp\dataset\CombinedDataset 3.csv"
    Then click on the first dataset
    Then wait until first dataset status is Pre-processing completed successfully
    Then right-click on first dataset and mark ready to use
    Then click Yes in the confirmation popup
    Then verify first dataset is ready to use

    Then click on project overview
    Then delete the project
    And click yes to delete
    Then verify project deleted successfully
