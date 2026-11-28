from playwright.sync_api import Page, expect
import re
import allure


@allure.feature("Web Navigation")
@allure.story("Playwright Documentation")
@allure.title("Verify Playwright Python homepage")
def test_playwright_homepage(page: Page):

    with allure.step("Navigate to Playwright website"):
        page.goto("https://playwright.dev/python/")

    with allure.step("Verify page title"):
        expect(page).to_have_title(re.compile("Playwright Python"))

    with allure.step("Verify main heading"):
        expect(
            page.get_by_role(
                "heading",
                name="Playwright enables reliable web automation for testing, scripting, and AI agents."
            )
        ).to_be_visible()


@allure.feature("Web Navigation")
@allure.story("Python Documentation")
@allure.title("Verify Python documentation homepage")

def test_playwright_homepage(page: Page):
    page.goto("https://playwright.dev/python/")

    expect(page).to_have_title("Fast and reliable end-to-end testing for modern web apps | Playwright Python")
    expect(page).to_have_title(re.compile("Playwright Python"))


def test_python_documentation(page: Page):
    page.goto("https://docs.python.org/3/")

    print("Python documentation title:", page.title())