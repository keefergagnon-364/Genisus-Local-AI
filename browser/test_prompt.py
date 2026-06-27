from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.connect_over_cdp("http://localhost:9222")

    context = browser.contexts[0]

    page = context.pages[-1]

    page.goto("https://aistudio.google.com")

    page.wait_for_load_state("networkidle")

    textarea = page.locator("textarea")

    print("Found:", textarea.count(), "textarea(s)")

    textarea.first.fill("Hello from Genisus!")

    input("Look at AI Studio, then press Enter...")