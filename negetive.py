from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.saucedemo.com")

    page.get_by_placeholder("Username").fill("locked_out_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    page.wait_for_timeout(3000)
    #error = page.locator("[data-test='error']")
    #expect(error).to_be_visible()
    #expect(error).to_contain_text("locked out")
    #expect(error).to_contain_text("locked in")
    #expect(page).to_have_url("https://www.saucedemo.com/")