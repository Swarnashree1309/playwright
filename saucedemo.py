from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
       
    # NEW: context with video recording
    #context = browser.new_context(
      #  viewport={"width": 1500, "height": 800},
       # record_video_dir="videos/",
        #record_video_size={"width": 1500, "height": 800},
    #)
    #page = context.new_page()  #use context.new_page() for video recording 
    page = browser.new_page()
    page = browser.new_page(viewport={"width": 1500, "height": 800})
    page.goto("https://www.saucedemo.com")
    

    page.get_by_placeholder("Username").fill("standard_user")    
    #page.get_by_placeholder("Username").fill("standard_user_wrong")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.wait_for_timeout(2000)
    page.get_by_role("button", name="Login").click()
    
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    page.wait_for_timeout(2000)
    page.get_by_role("button", name="Add to cart").first.click()
    #page.locator("#add-to-cart-sauce-labs-backpack").click()
    page.locator("#add-to-cart-sauce-labs-bolt-t-shirt").click()
    page.locator("[id='add-to-cart-test.allthethings()-t-shirt-(red)']").click()
    page.wait_for_timeout(2000)
    page.locator("[data-test='shopping-cart-link']").click()
    #expect(page.locator("[data-test='shopping-cart-badge']")).to_have_text("3")
    page.wait_for_timeout(2000)
    page.locator("#remove-sauce-labs-bolt-t-shirt").click()
    page.wait_for_timeout(3000)
    page.locator("[id='remove-test.allthethings()-t-shirt-(red)']").click()
    page.wait_for_timeout(2000)
    page.get_by_role("button",name="Checkout").click()
    page.wait_for_timeout(2000)
    page.get_by_placeholder("First Name").fill("Abc")
    page.get_by_placeholder("Last Name").fill("D")
    page.get_by_placeholder("Zip/Postal Code").fill("123321")
    page.wait_for_timeout(2000)
    page.get_by_role("button",name="Continue").click()
    page.wait_for_timeout(2000)
    page.get_by_role("button", name="Finish").click()
    page.wait_for_timeout(2000)

    #Screenshot
    page.get_by_text("Thank you for your order!").wait_for()
    #expect(page.get_by_text("Thank you for your order!")).to_be_visible()
    #Screenshot
    #page.screenshot(path="order_placed.png")
    page.wait_for_timeout(3000)
    #page.pause()

    #context.close()
    #print("Video:",page.video.path())
    browser.close()            