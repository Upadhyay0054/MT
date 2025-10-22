Feature: Creating a project on Nimbus
#    As a user
#    I want to create a new project on the Nimbus dashboard
#    So that I can manage my projects efficiently

    Background: Login to Nimbus
        # Given launching browser
        And   launch Nimbus org dashboard
        When  verify the org form on dashboard
        Then  enter org and select product
        Then  verify the login page
        And   login to Nimbus

    Scenario: Create a new project
        When  click on the create project button
        And   provide random project name
        And   provide random description related to project name
        And   select project type
        And   select Model Type
        And   click submit button
        Then  verify project created successfully and select created project
        Then  delete the project
        And   click yes to delete
        Then  verify project deleted successfully
        Then  click on project overview