import pytest
from playwright.sync_api import Page
from utils.config import BASE_URL

@pytest.fixture()
def homepage(page:Page):
    page.goto(BASE_URL, wait_until="load", timeout=10000)
    yield page
    page.close()
