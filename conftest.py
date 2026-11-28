import pytest


@pytest.fixture
def website_urls():
    return {
        "playwright": "https://playwright.dev/python/",
        "python_docs": "https://docs.python.org/3/",
    }