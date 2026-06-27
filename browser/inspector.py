from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.connect_over_cdp("http://localhost:9222")

    context = browser.contexts[0]

    page = context.pages[-1]

    print("Current Page:")
    print(page.url)
    print(page.title())

    input("Press Enter...")