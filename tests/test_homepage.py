from playwright.sync_api import sync_playwright, expect

#def test_this():
    #with sync_playwright() as p:
        #browser=p.chromium.launch(headless=False, slow_mo=1000)
        #page=browser.new_page()
        #page.goto("https://abc.com/")
        #browser.close()

#def test_browser():
    #with sync_playwright() as p:
        #for browser_type in [p.chromium, p.firefox, p.webkit]:
            #browser=browser_type.launch()
            #page=browser.new_page()
            #page.goto("https://abc.com/")
            #browser.close()

from playwright.sync_api import Page

#def test_homepage_title(page:Page):
    #page.goto("https://abc.com/")
    #expect(page).to_have_title("ABC Network - ABC.com")
    #expect(page).to_have_url("https://abc.com/")

from playwright.sync_api import Page

#def test_homepage_footer(page:Page):
    #page.goto("https://abc.com/")
    #footer=page.get_by_text("© 2025 ABC Entertainment")
    #expect(footer).to_be_visible()

from playwright.sync_api import Page, BrowserType
from utils.config import BASE_URL

def test_headless_and_slow_mo(browser_type: BrowserType):
    browser_type.launch(headless=True, slow_mo=50000)

def test_recommended_locators(page: Page):
    page.goto(BASE_URL)

    page.get_by_text("Log In").hover()
    page.get_by_text("Log in to Account", exact=True).click()

    # No need to extract the frame object — just chain methods on frame_locator
    iframe = page.frame_locator("#oneid-iframe")

    iframe.get_by_test_id("InputIdentityFlowValue").click()
    iframe.get_by_test_id("InputIdentityFlowValue").fill("gfhjfdgjm@gmail.com")
    iframe.get_by_test_id("BtnSubmit").click()

    iframe.get_by_test_id("InputFirstName").fill("Test123")
    iframe.get_by_test_id("InputLastName").fill("Kumar")
    iframe.locator("#input-text input-text-password-new").fill("Test@12345")

from playwright.sync_api import Page, expect

#def test_this(page:Page):
    #page.goto(BASE_URL)

    # Locate the carousel container
    #carousel = page.locator(".Carousel.relative.show")  # Fix the selector

    # Click the carousel item with a specific data attribute
    # If it's a button or similar clickable item
    #item = page.locator('li[data-carousel-id="1
# "2.0]').nth(0)
    #item.click()









