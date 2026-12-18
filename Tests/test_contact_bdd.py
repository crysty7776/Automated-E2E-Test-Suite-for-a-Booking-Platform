import pytest
from faker import Faker
from playwright.sync_api import Page, expect
from pytest_bdd import scenarios, given, when, then
from Pages.home_page import HomePage

fake = Faker()

scenarios("../features/contact.feature")


@given("the visitor is on the hotel homepage")
def open_homepage(page: Page, base_url: str):
    HomePage(page).open(base_url)


@when(
    "the visitor submits the contact form with valid details",
    target_fixture="visitor_name",
)
def submit_valid_contact(page: Page) -> str:
    name = fake.name()
    HomePage(page).submit_contact_form(
        name=name,
        email=fake.email(),
        phone=fake.numerify("07##########"),
        subject=f"Booking inquiry {fake.word()}",
        description=fake.paragraph(nb_sentences=2),
    )
    return name


@when("the visitor submits the contact form without filling any fields")
def submit_empty_contact(page: Page):
    HomePage(page).submit_button.click()


@then("a personalized confirmation message should be visible")
def verify_confirmation(page: Page, visitor_name: str):
    expect(page.get_by_text(f"Thanks for getting in touch {visitor_name}")).to_be_visible()


@then("a validation error alert should be visible")
def verify_validation_error(page: Page):
    expect(HomePage(page).error_alert).to_be_visible()