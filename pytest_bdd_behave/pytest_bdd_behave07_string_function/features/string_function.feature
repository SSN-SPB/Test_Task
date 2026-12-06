Feature: As a User
    I analyse is sting is isogram
    So I could use this value in future

Scenario: Long string
    Given the tested string is "Dermatoglyphics"
    When calculating value
    Then the result is True
