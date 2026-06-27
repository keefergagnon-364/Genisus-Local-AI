from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.connect_over_cdp("http://localhost:9222")

    context = browser.contexts[0]

    page = context.pages[-1]

    # Grab the newest model response
    responses = page.locator("ms-prompt-chunk.text-chunk")

    print("Responses found:", responses.count())

    print("=" * 50)

    print(responses.last.inner_text())

    input("Press Enter...")