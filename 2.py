import re
from playwright.sync_api import Page, expect

def test_open_site(page: Page):
    page.goto("https://online.jayathisoft.com/dashboard")
    print(page.title())
    print(page.url)
    expect(page).to_have_url(re.compile("jayathisoft"))
    page.wait_for_timeout(10000)