from playwright.sync_api import Page, expect

def test_locked_out_user(page:Page):
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill("locked_out_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button",name="Login").click()

    error=page.locator("[data-test='error']")
    expect(error).to_be_visible()
    expect(error).to_contain_text("locked out")
    expect(page).to_have_url("https://www.saucedemo.com/")