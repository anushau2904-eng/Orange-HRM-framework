from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    print(page.get_by_placeholder("Username").count())
    print(page.get_by_placeholder("Password").count())

    browser.close()