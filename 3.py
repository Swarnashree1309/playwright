from getpass import getpass
from playwright.sync_api import sync_playwright, expect

email = input("Email: ")
password = getpass("Password: ")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=1000)
    page = browser.new_page()
    page.goto("https://online.jayathisoft.com/dashboard")

    page.locator("input[type=email], input[type=text]").first.fill(email)
    page.locator("input[type=password]").fill(password)
    page.get_by_role("button", name="Log in").click()

    expect(page.get_by_role("button", name="Log in")).to_be_hidden()
    print("Logged in:", page.url)

    page.wait_for_timeout(15000)
    browser.close()