Feature: Contact Form
  As a hotel visitor
  I want to send an inquiry through the contact form
  So that the hotel staff can respond to my request

  Scenario: Visitor submits a valid contact inquiry
    Given the visitor is on the hotel homepage
    When the visitor submits the contact form with valid details
    Then a personalized confirmation message should be visible

  Scenario: Visitor submits an empty contact form
    Given the visitor is on the hotel homepage
    When the visitor submits the contact form without filling any fields
    Then a validation error alert should be visible