Feature: As a User
    I analyse what substring is unique in list of strings

Scenario: Substing is in the middle string
    Given the list of strings [ 'Aa', 'aaa', 'aaaaa', 'BbBb', 'Aaaa', 'AaAaAa', 'a' ]
    When analyze the list
    Then the element is 'BbBb'
