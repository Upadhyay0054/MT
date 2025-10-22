Feature: Positive login scenarios

    Background: Common steps
      Given   launching browser
      And     launch Nimbus org dashboard

    @elements_of_Org_form
    Scenario: Org and Login form validation
      When    verify the org form on dashboard
      Then    enter org and select product

      Then    verify the login page
      And     login to Nimbus
