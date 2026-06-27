from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.connect_over_cdp("http://localhost:9222")

    context = browser.contexts[0]

    page = context.pages[-1]

    prompt = page.locator("textarea")

    prompt.fill("Reply with exactly the words: Hello Genisus")

    page.keyboard.press("Control+Enter")

    print("Prompt submitted.")

    input("Watch AI Studio and press Enter when the response finishes...")