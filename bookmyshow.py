from playwright.sync_api import sync_playwright 
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo=1000)
    page = browser.new_page()

    page.goto("https://in.bookmyshow.com")
    page.wait_for_load_state("load")

    page.locator("li").filter(has_text="Bengaluru").click()
    page.wait_for_timeout(2000)
    
    print(page.title())
    page.wait_for_timeout(5000)
    browser.close()