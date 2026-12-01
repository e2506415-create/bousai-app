from playwright.sync_api import sync_playwright

URL = "https://bousai-app-fn8mwhphtjcxcamrurmydy.streamlit.app/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(URL, timeout=60000)
    page.wait_for_timeout(5000)

    wake_button = page.locator('button:has-text("Yes, get this app back up!")')
    if wake_button.is_visible():
        wake_button.click()
        page.wait_for_timeout(15000)

    browser.close()
